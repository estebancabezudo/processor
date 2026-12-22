/* Architecture and design
 * The first peripheral byte is the number of following samples (0..255).
 * Keep both passes observable through byte-addressed volatile RAM.
 */
#include <stdint.h>

extern uint8_t input_sample(void);
extern void output_sum(uint16_t value);

void sample_sum(void)
{
    volatile uint8_t samples[255];
    uint8_t count = input_sample();
    for (uint8_t i = 0; i < count; ++i)
        samples[i] = input_sample();

    uint16_t total = 0;
    for (uint8_t i = 0; i < count; ++i)
        total += samples[i];
    output_sum(total);
}
