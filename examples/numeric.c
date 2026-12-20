/* Architecture and design
 * Exercise signed multiword arithmetic and runtime floating-point operations
 * under bounded inputs. The result is converted only within uint32_t range.
 */
#include <stdint.h>

static uint32_t calculate(uint32_t a, uint32_t b)
{
    int64_t x = (int64_t)(a & 65535u) - 32768;
    int64_t y = (int64_t)(b & 65535u) + 1;
    int64_t product = x * y;
    int64_t q = (product + 17) / y;
    int64_t r = (product + 17) % y;
    float f = (float)(a & 255u) / (float)((b & 15u) + 1u);
    double d = ((double)f + 1.5) * 2.0;
    return (uint32_t)(q + r) ^ (uint32_t)d;
}

#ifndef EXPLICIT_PORT_IO
void power_device(volatile uint32_t *port)
{
    uint32_t a = port[0];
    uint32_t b = port[1];
    port[2] = calculate(a, b);
}
#else
extern uint32_t input_word(uint32_t port);
extern void output_word(uint32_t port, uint32_t value);
void power_ports(void)
{
    uint32_t a = input_word(0);
    uint32_t b = input_word(1);
    output_word(2, calculate(a, b));
}
#endif
