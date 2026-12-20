/* Architecture and design
 * Exercise C11 expression operators with runtime inputs and a word I/O result.
 * Unsigned values wrap, divisors stay nonzero and shift counts stay below 32.
 */
#include <stdint.h>

struct Pair { uint32_t first, second; };

static uint32_t calculate(uint32_t a, uint32_t b)
{
    volatile struct Pair pair = (struct Pair){a, b};
    volatile struct Pair *p = &pair;
    uint32_t values[2] = {pair.first, p->second};
    uint32_t *cursor = values;
    uint32_t x = *cursor++;
    uint32_t y = *cursor--;
    uint32_t shift = b & 31u;
    uint32_t divisor = b | 1u;
    uint32_t mix = (a / divisor) ^ (a % divisor);
    mix ^= (a + b) * (a - b);
    mix += (a << shift) | (a >> shift);
    mix += (~a & b) ^ (-b | +a);
    mix ^= (a < b) + 2u * (a > b) + 4u * (a <= b) + 8u * (a >= b);
    mix += (a == b) | ((a != b) << 1);
    if ((a && ++x) || (!b && --y))
        mix ^= x;
    mix += a ? y : b;
    x += b;
    x -= a;
    x *= divisor;
    x /= divisor;
    x %= (a | 1u);
    x <<= shift;
    x >>= shift;
    x &= a;
    x |= b;
    x ^= y;
    mix += (x++, x ^ y);
    mix ^= (uint32_t)(uint16_t)b;
    return mix + sizeof(values) + _Alignof(uint32_t) + _Generic(*cursor, uint32_t: x);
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
