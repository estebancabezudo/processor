/* Architecture and design
 * Each strategy updates the same array and publishes a checksum read from RAM.
 * Target markers let Clang allocate real operands for experimental instructions.
 */
#include <stdint.h>

#define TARGET(text, ...) __asm__ volatile("# candidate " text :: __VA_ARGS__ : "memory")
#ifdef RETAIN_WORDS
#define FINISH(slot) __asm__ volatile("# candidate mflush " #slot ::: "memory")
#else
#define FINISH(slot) ((void)0)
#endif

#ifdef EIGHT_LANES
#define EACH(F) F(0) F(1) F(2) F(3) F(4) F(5) F(6) F(7)
#define INIT(i) words[i] = seed + i;
#ifdef BOUND
#define OPEN(i) TARGET("mbind " #i ", %0", "r"(&words[i]));
#define UPDATE(i) TARGET("madd " #i ", %0", "r"(seed));
#define CLOSE(i) FINISH(i);
#elif defined(DIRECT)
#define OPEN(i)
#define UPDATE(i) TARGET("addm %0, %1, 0", "r"(seed), "r"(&words[i]));
#define CLOSE(i)
#else
#define OPEN(i) uint32_t sum##i = words[i];
#define UPDATE(i) sum##i += seed;
#define CLOSE(i) words[i] = sum##i;
#endif

static uint32_t experiment(uint32_t seed, uint32_t rounds)
{
    volatile uint32_t words[8];
    EACH(INIT)
    EACH(OPEN)
    for (uint32_t j = 0; j < rounds; ++j) {
        EACH(UPDATE)
        seed ^= seed << 1;
    }
    EACH(CLOSE)
    uint32_t checksum = 0;
    for (uint32_t i = 0; i < 8; ++i)
        checksum += words[i] * (i + 1);
    return checksum;
}
#else
static uint32_t experiment(uint32_t seed, uint32_t streaming)
{
    volatile uint32_t words[100];
    uint32_t cells = streaming ? 100 : 1;
    uint32_t rounds = streaming ? 1 : 100;
    for (uint32_t i = 0; i < cells; ++i) {
        volatile uint32_t *ptr = &words[i];
        *ptr = i;
#ifdef BOUND
        TARGET("mbind 0, %0", "r"(ptr));
#elif !defined(DIRECT)
        uint32_t sum = *ptr;
#endif
        for (uint32_t j = 0; j < rounds; ++j) {
#ifdef BOUND
            TARGET("madd 0, %0", "r"(seed));
#elif defined(DIRECT)
            TARGET("addm %0, %1, 0", "r"(seed), "r"(ptr));
#else
            sum += seed;
#endif
            seed ^= seed << 1;
        }
#ifdef BOUND
        FINISH(0);
#elif !defined(DIRECT)
        *ptr = sum;
#endif
    }
    uint32_t result = 0;
    for (uint32_t i = 0; i < cells; ++i)
        result += words[i] * (i + 1);
    return result;
}

#endif

#ifndef EXPLICIT_PORT_IO
void power_device(volatile uint32_t *port)
{
    uint32_t seed = port[0];
    uint32_t streaming = port[1];
    port[2] = experiment(seed, streaming);
}

#else
extern uint32_t input_word(uint32_t port);
extern void output_word(uint32_t port, uint32_t value);
void power_ports(void)
{
    uint32_t seed = input_word(0);
    uint32_t streaming = input_word(1);
    output_word(2, experiment(seed, streaming));
}
#endif
