/* Architecture and design
 * Buffer the peripheral stream in byte-addressed application storage, then
 * send its exact unsigned sum. Volatile accesses make RAM traffic observable.
 */
#include <stdint.h>

extern uint8_t input_sample(void);
extern void output_sum(uint16_t value);

void sample_sum(void)
{
    volatile uint8_t samples[100];
#pragma clang loop unroll(full)
    for (unsigned i = 0; i < 100; ++i)
        samples[i] = input_sample();

    uint16_t total = 0;
#pragma clang loop unroll(full)
    for (unsigned i = 0; i < 100; ++i)
        total += samples[i];
    output_sum(total);
}
