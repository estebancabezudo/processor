/* Architecture and design
 * Sum a reproducible sequence modulo 2^32. Optional volatile storage makes
 * intermediate counter updates observable to the compiler in the RAM trial.
 */
#include <stdint.h>

#ifdef PIN_TO_RAM
#define COUNTER_STORAGE volatile
#else
#define COUNTER_STORAGE
#endif

static uint32_t accumulate(uint32_t seed, uint32_t count)
{
    COUNTER_STORAGE uint32_t sum = 0;
    while (count--) {
        sum += seed;
        seed ^= seed << 1;
    }
    return sum;
}

#ifndef EXPLICIT_PORT_IO
void power_device(volatile uint32_t *port)
{
    uint32_t seed = port[0];
    uint32_t count = port[1];
    port[2] = accumulate(seed, count);
}

#else
extern uint32_t input_word(uint32_t port);
extern void output_word(uint32_t port, uint32_t value);
void power_ports(void)
{
    uint32_t seed = input_word(0);
    uint32_t count = input_word(1);
    output_word(2, accumulate(seed, count));
}
#endif
