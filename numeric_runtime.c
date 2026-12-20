/* Architecture and design
 * Integer-only target runtime for the ILP32 soft-float calling convention.
 * Arguments and return values use their binary interchange representations.
 * Rounding is nearest, ties to even. No floating-point environment is modeled.
 * Compile only the entry points referenced by the source program.
 */
#include <stdint.h>

#ifdef USE_divdi3
uint64_t __divdi3(uint64_t a, uint64_t b)
{
    uint64_t dividend = a >> 63 ? -a : a;
    uint64_t divisor = b >> 63 ? -b : b;
    uint64_t quotient = 0, remainder = 0;
    for (unsigned i = 0; i < 64; ++i) {
        remainder = (remainder << 1) | (dividend >> 63);
        dividend <<= 1;
        quotient <<= 1;
        if (remainder >= divisor) {
            remainder -= divisor;
            quotient |= 1;
        }
    }
    return (a ^ b) >> 63 ? -quotient : quotient;
}
#endif

/* Three low bits retain guard, round and sticky information. */
static uint64_t shift_jam(uint64_t value, unsigned count)
{
    if (!count) return value;
    if (count >= 64) return value != 0;
    return (value >> count) | ((value << (64 - count)) != 0);
}

static uint64_t round_even(uint64_t value)
{
    unsigned tail = value & 7u;
    value >>= 3;
    return value + (tail > 4 || (tail == 4 && (value & 1)));
}

#ifdef USE_floatunsisf
uint32_t __floatunsisf(uint32_t value)
{
    if (!value) return 0;
    unsigned exponent = 31;
    while (!(value & 0x80000000u)) {
        value <<= 1;
        --exponent;
    }
    uint32_t rounded = round_even((value >> 5) | ((value & 31) != 0));
    return ((exponent + 126) << 23) + rounded;
}
#endif

static int normalize32(uint32_t *fraction, unsigned exp)
{
    if (exp) {
        *fraction |= 1u << 23;
        return (int)exp;
    }
    int normalized = 1;
    while (!(*fraction & (1u << 23))) {
        *fraction <<= 1;
        --normalized;
    }
    return normalized;
}

#ifdef USE_divsf3
uint32_t __divsf3(uint32_t a, uint32_t b)
{
    uint32_t sign = (a ^ b) & 0x80000000u;
    a &= 0x7fffffffu;
    b &= 0x7fffffffu;
    const uint32_t infinity = 0x7f800000u;
    if (a > infinity || b > infinity || (!a && !b) || (a == infinity && b == infinity))
        return 0x7fc00000u;
    if (a == infinity || !b) return sign | infinity;
    if (!a || b == infinity) return sign;
    uint32_t n = a & 0x7fffffu, d = b & 0x7fffffu;
    int exp = normalize32(&n, a >> 23) - normalize32(&d, b >> 23) + 127;
    if (n < d) {
        n <<= 1;
        --exp;
    }
    uint32_t quotient = 0;
    for (unsigned i = 0; i < 27; ++i) {
        quotient <<= 1;
        if (n >= d) {
            n -= d;
            quotient |= 1;
        }
        n <<= 1;
    }
    quotient |= n != 0;
    if (exp < 1) {
        quotient = shift_jam(quotient, 1 - exp);
        exp = 1;
    }
    if (exp >= 255) return sign | infinity;
    return sign | (((uint32_t)(exp - 1) << 23) + (uint32_t)round_even(quotient));
}
#endif

#ifdef USE_extendsfdf2
uint64_t __extendsfdf2(uint32_t bits)
{
    uint64_t sign = (uint64_t)(bits >> 31) << 63;
    unsigned exp = (bits >> 23) & 255;
    uint32_t fraction = bits & 0x7fffffu;
    if (exp == 255)
        return sign | ((uint64_t)2047 << 52) | ((uint64_t)fraction << 29)
                    | ((uint64_t)(fraction != 0) << 51);
    if (!(bits & 0x7fffffffu)) return sign;
    int biased = normalize32(&fraction, exp) + (1023 - 127);
    return sign | ((uint64_t)biased << 52) | ((uint64_t)(fraction & 0x7fffffu) << 29);
}
#endif

#ifdef USE_adddf3
uint64_t __adddf3(uint64_t a, uint64_t b)
{
    const uint64_t sign_mask = (uint64_t)1 << 63;
    const uint64_t implicit = (uint64_t)1 << 52;
    const uint64_t infinity = (uint64_t)2047 << 52;
    if ((a & ~sign_mask) < (b & ~sign_mask)) {
        uint64_t temp = a; a = b; b = temp;
    }
    uint64_t sign = a & sign_mask;
    uint64_t x = a & ~sign_mask, y = b & ~sign_mask;
    if (x >= infinity) {
        if (x > infinity || (y == infinity && ((a ^ b) & sign_mask)))
            return infinity | (implicit >> 1);
        return a;
    }
    if (!y) return x ? a : a & b;
    unsigned ex = x >> 52, ey = y >> 52;
    x = (x & (implicit - 1)) | (ex ? implicit : 0);
    y = (y & (implicit - 1)) | (ey ? implicit : 0);
    if (!ex) ex = 1;
    if (!ey) ey = 1;
    x <<= 3;
    y = shift_jam(y << 3, ex - ey);
    if ((a ^ b) & sign_mask) {
        x -= y;
        if (!x) return 0;
        while (ex > 1 && x < (implicit << 3)) {
            x <<= 1;
            --ex;
        }
    } else {
        x += y;
        if (x >= (implicit << 4)) {
            x = shift_jam(x, 1);
            ++ex;
        }
    }
    if (ex >= 2047) return sign | infinity;
    return sign | (((uint64_t)(ex - 1) << 52) + round_even(x));
}
#endif

#ifdef USE_fixunsdfsi
uint32_t __fixunsdfsi(uint64_t bits)
{
    unsigned exp = (bits >> 52) & 2047;
    if (bits >> 63 || exp < 1023) return 0;
    if (exp >= 1055) return UINT32_MAX;
    uint64_t mantissa = ((uint64_t)1 << 52) | (bits & (((uint64_t)1 << 52) - 1));
    return mantissa >> (1075 - exp);
}
#endif
