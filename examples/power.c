/* Architecture and design
 * Compute powers modulo 2^32 using unsigned arithmetic and two word inputs.
 */
#include <stdint.h>

uint32_t power(uint32_t base, uint32_t exponent)
{
    uint32_t result = 1;
    while (exponent != 0) {
        if ((exponent & 1u) != 0)
            result *= base;
        base *= base;
        exponent >>= 1;
    }
    return result;
}

#ifndef EXPLICIT_PORT_IO
/* The simulated peripheral exposes BASE, EXPONENT and RESULT at word offsets
 * 0, 1 and 2. The caller supplies the address of BASE.
 */
void power_device(volatile uint32_t *port)
{
    uint32_t base = port[0];
    uint32_t exponent = port[1];
    port[2] = power(base, exponent);
}

#else
/* The target runtime lowers these two intrinsics to native I/O instructions. */
extern uint32_t input_word(uint32_t port);
extern void output_word(uint32_t port, uint32_t value);

void power_ports(void)
{
    uint32_t base = input_word(0);
    uint32_t exponent = input_word(1);
    output_word(2, power(base, exponent));
}
#endif
