# Current processor results

## Minimum transistor search

Eligibility requires executing a complete compiled C program through its terminal instruction and checking peripheral transactions. The two workload contracts below have independent rankings. Counts estimate transistors inside the processor, using the [same structural mapping](../README.md#fabrication-ranking). External instruction and data memories are listed separately.

### Complete buffered stream and peripheral I/O

32 compact implementations passed the nine lengths of the [stream C program](../benchmarks/stream_loop.c) in both RTL and mapped logic simulation. The oracle checks byte count, sample order, every volatile array access, final array contents, exactly one 16-bit sum, and halt. Minimum compact estimate: **1,979 transistors**. The smallest previously synthesized stream control estimates 13,926.

| Core budget | Qualified compact implementations at or below budget |
|---:|---:|
| 500 | 0 |
| 1,000 | 0 |
| 2,000 | 2 |

All variants use an eight-bit accumulator and index, an output-low latch, carry and control state. Program words are 8 or 16 bits. Data RAM has 512 addressable bytes. The compiler uses a 255-byte volatile array and three scalar bytes for the supplied source. Ticks and transfers refer to the 100-sample case returning 1,527. [Instruction effects, register roles and counting rules](../README.md#compact-processor-search).

| Place | Processor · adder / ROM bus / mapping | Transistors | PC bits | ROM bytes | Ticks | RAM reads / writes |
|---:|---|---:|---:|---:|---:|---|
| 1 | [8b-2r-18i-Alba](#alba-1-16) · 8 / 16 / nor | 1,979 | 6 | 72 | 1,719 | 504 / 303 |
| 2 | [8b-2r-17i-Alba](#alba-0-16) · 8 / 16 / nor | 1,992 | 6 | 84 | 2,319 | 504 / 303 |
| 3 | [8b-2r-18i-Alba](#alba-1-16) · 1 / 16 / nor | 2,019 | 6 | 72 | 3,119 | 1,904 / 303 |
| 4 | [8b-2r-18i-Alba](#alba-1-16) · 4 / 16 / nor | 2,034 | 6 | 72 | 1,919 | 704 / 303 |
| 5 | [8b-2r-17i-Alba](#alba-0-16) · 4 / 16 / nor | 2,046 | 6 | 84 | 2,719 | 704 / 303 |
| 6 | [8b-2r-18i-Alba](#alba-1-16) · 2 / 16 / nor | 2,058 | 6 | 72 | 2,319 | 1,104 / 303 |
| 7 | [8b-2r-17i-Alba](#alba-0-16) · 2 / 16 / nor | 2,068 | 6 | 84 | 3,519 | 1,104 / 303 |
| 8 | [8b-2r-17i-Alba](#alba-0-16) · 1 / 16 / nor | 2,077 | 6 | 84 | 5,119 | 1,904 / 303 |
| 9 | [8b-2r-18i-Alba](#alba-1-8) · 8 / 8 / nor | 2,222 | 6 | 58 | 2,632 | 504 / 303 |
| 10 | [8b-2r-18i-Alba](#alba-1-8) · 1 / 8 / nor | 2,257 | 6 | 58 | 4,032 | 1,904 / 303 |
| 11 | [8b-2r-17i-Alba](#alba-0-8) · 8 / 8 / nor | 2,272 | 7 | 66 | 3,432 | 504 / 303 |
| 12 | [8b-2r-18i-Alba](#alba-1-8) · 4 / 8 / nor | 2,284 | 6 | 58 | 2,832 | 704 / 303 |
| 13 | [8b-2r-18i-Alba](#alba-1-8) · 2 / 8 / nor | 2,295 | 6 | 58 | 3,232 | 1,104 / 303 |
| 14 | [8b-2r-17i-Alba](#alba-0-8) · 1 / 8 / nor | 2,308 | 7 | 66 | 6,232 | 1,904 / 303 |
| 15 | [8b-2r-17i-Alba](#alba-0-8) · 4 / 8 / nor | 2,340 | 7 | 66 | 3,832 | 704 / 303 |
| 16 | [8b-2r-17i-Alba](#alba-0-8) · 2 / 8 / nor | 2,359 | 7 | 66 | 4,632 | 1,104 / 303 |
| 17 | [8b-2r-17i-Alba](#alba-0-16) · 8 / 16 / generic | 2,739 | 6 | 84 | 2,319 | 504 / 303 |
| 18 | [8b-2r-17i-Alba](#alba-0-16) · 1 / 16 / generic | 2,753 | 6 | 84 | 5,119 | 1,904 / 303 |
| 19 | [8b-2r-18i-Alba](#alba-1-16) · 8 / 16 / generic | 2,760 | 6 | 72 | 1,719 | 504 / 303 |
| 20 | [8b-2r-18i-Alba](#alba-1-16) · 1 / 16 / generic | 2,774 | 6 | 72 | 3,119 | 1,904 / 303 |
| 21 | [8b-2r-17i-Alba](#alba-0-16) · 2 / 16 / generic | 2,824 | 6 | 84 | 3,519 | 1,104 / 303 |
| 22 | [8b-2r-18i-Alba](#alba-1-16) · 2 / 16 / generic | 2,845 | 6 | 72 | 2,319 | 1,104 / 303 |
| 23 | [8b-2r-17i-Alba](#alba-0-16) · 4 / 16 / generic | 2,882 | 6 | 84 | 2,719 | 704 / 303 |
| 24 | [8b-2r-18i-Alba](#alba-1-16) · 4 / 16 / generic | 2,903 | 6 | 72 | 1,919 | 704 / 303 |
| 25 | [8b-2r-18i-Alba](#alba-1-8) · 1 / 8 / generic | 2,995 | 6 | 58 | 4,032 | 1,904 / 303 |
| 26 | [8b-2r-18i-Alba](#alba-1-8) · 8 / 8 / generic | 3,002 | 6 | 58 | 2,632 | 504 / 303 |
| 27 | [8b-2r-18i-Alba](#alba-1-8) · 2 / 8 / generic | 3,066 | 6 | 58 | 3,232 | 1,104 / 303 |
| 28 | [8b-2r-17i-Alba](#alba-0-8) · 1 / 8 / generic | 3,067 | 7 | 66 | 6,232 | 1,904 / 303 |
| 29 | [8b-2r-17i-Alba](#alba-0-8) · 8 / 8 / generic | 3,074 | 7 | 66 | 3,432 | 504 / 303 |
| 30 | [8b-2r-18i-Alba](#alba-1-8) · 4 / 8 / generic | 3,124 | 6 | 58 | 2,832 | 704 / 303 |
| 31 | [8b-2r-17i-Alba](#alba-0-8) · 2 / 8 / generic | 3,138 | 7 | 66 | 4,632 | 1,104 / 303 |
| 32 | [8b-2r-17i-Alba](#alba-0-8) · 4 / 8 / generic | 3,196 | 7 | 66 | 3,832 | 704 / 303 |

<a id="alba-0-8"></a>
<details><summary>Alba compiled C · 8-bit ROM · index increment False</summary>

Entry address zero. Encoded words use hexadecimal; branch targets use physical program-word addresses.

```text
00  01     IN
01  06 00  STORE 0
03  04 00  LDI 0
05  09     SET_X
06  05 00  LOAD 0
08  0f 16  JZ 22
0a  01     IN
0b  08     STORE_X
0c  0a     GET_X
0d  0b     CLC
0e  0d 01  ADCI 1
10  09     SET_X
11  0a     GET_X
12  0e 00  XOR 0
14  10 0a  JNZ 10
16  04 00  LDI 0
18  06 01  STORE 1
1a  04 00  LDI 0
1c  06 02  STORE 2
1e  04 00  LDI 0
20  09     SET_X
21  05 00  LOAD 0
23  0f 3b  JZ 59
25  07     LOAD_X
26  0b     CLC
27  0c 01  ADC 1
29  06 01  STORE 1
2b  04 00  LDI 0
2d  0c 02  ADC 2
2f  06 02  STORE 2
31  0a     GET_X
32  0b     CLC
33  0d 01  ADCI 1
35  09     SET_X
36  0a     GET_X
37  0e 00  XOR 0
39  10 25  JNZ 37
3b  05 01  LOAD 1
3d  02     SAVE_LOW
3e  05 02  LOAD 2
40  03     OUT
41  00     STOP
```

</details>

<a id="alba-0-16"></a>
<details><summary>Alba compiled C · 16-bit ROM · index increment False</summary>

Entry address zero. Encoded words use hexadecimal; branch targets use physical program-word addresses.

```text
00  0001  IN
01  0006  STORE 0
02  0004  LDI 0
03  0009  SET_X
04  0005  LOAD 0
05  0f0f  JZ 15
06  0001  IN
07  0008  STORE_X
08  000a  GET_X
09  000b  CLC
0a  010d  ADCI 1
0b  0009  SET_X
0c  000a  GET_X
0d  000e  XOR 0
0e  0610  JNZ 6
0f  0004  LDI 0
10  0106  STORE 1
11  0004  LDI 0
12  0206  STORE 2
13  0004  LDI 0
14  0009  SET_X
15  0005  LOAD 0
16  250f  JZ 37
17  0007  LOAD_X
18  000b  CLC
19  010c  ADC 1
1a  0106  STORE 1
1b  0004  LDI 0
1c  020c  ADC 2
1d  0206  STORE 2
1e  000a  GET_X
1f  000b  CLC
20  010d  ADCI 1
21  0009  SET_X
22  000a  GET_X
23  000e  XOR 0
24  1710  JNZ 23
25  0105  LOAD 1
26  0002  SAVE_LOW
27  0205  LOAD 2
28  0003  OUT
29  0000  STOP
```

</details>

<a id="alba-1-8"></a>
<details><summary>Alba compiled C · 8-bit ROM · index increment True</summary>

Entry address zero. Encoded words use hexadecimal; branch targets use physical program-word addresses.

```text
00  01     IN
01  06 00  STORE 0
03  04 00  LDI 0
05  09     SET_X
06  05 00  LOAD 0
08  0f 12  JZ 18
0a  01     IN
0b  08     STORE_X
0c  11     INC_X
0d  0a     GET_X
0e  0e 00  XOR 0
10  10 0a  JNZ 10
12  04 00  LDI 0
14  06 01  STORE 1
16  04 00  LDI 0
18  06 02  STORE 2
1a  04 00  LDI 0
1c  09     SET_X
1d  05 00  LOAD 0
1f  0f 33  JZ 51
21  07     LOAD_X
22  0b     CLC
23  0c 01  ADC 1
25  06 01  STORE 1
27  04 00  LDI 0
29  0c 02  ADC 2
2b  06 02  STORE 2
2d  11     INC_X
2e  0a     GET_X
2f  0e 00  XOR 0
31  10 21  JNZ 33
33  05 01  LOAD 1
35  02     SAVE_LOW
36  05 02  LOAD 2
38  03     OUT
39  00     STOP
```

</details>

<a id="alba-1-16"></a>
<details><summary>Alba compiled C · 16-bit ROM · index increment True</summary>

Entry address zero. Encoded words use hexadecimal; branch targets use physical program-word addresses.

```text
00  0001  IN
01  0006  STORE 0
02  0004  LDI 0
03  0009  SET_X
04  0005  LOAD 0
05  0c0f  JZ 12
06  0001  IN
07  0008  STORE_X
08  0011  INC_X
09  000a  GET_X
0a  000e  XOR 0
0b  0610  JNZ 6
0c  0004  LDI 0
0d  0106  STORE 1
0e  0004  LDI 0
0f  0206  STORE 2
10  0004  LDI 0
11  0009  SET_X
12  0005  LOAD 0
13  1f0f  JZ 31
14  0007  LOAD_X
15  000b  CLC
16  010c  ADC 1
17  0106  STORE 1
18  0004  LDI 0
19  020c  ADC 2
1a  0206  STORE 2
1b  0011  INC_X
1c  000a  GET_X
1d  000e  XOR 0
1e  1410  JNZ 20
1f  0105  LOAD 1
20  0002  SAVE_LOW
21  0205  LOAD 2
22  0003  OUT
23  0000  STOP
```

</details>

### Full Control32 C suite ordered by transistors

576 synthesized implementations of 48 qualified processors passed every required C workload, peripheral trace, RAM write sequence and instruction retirement check. The smallest estimate is **106,959 core transistors**. Control32 uses external four-field instruction records and a separate data bus. The compact stream compiler covers a narrower C subset.

| Place | Processor / RAM / operand strategy / I/O | Adder bits / address adder / divider | Transistors | Total suite ticks |
|---:|---|---|---:|---:|
| 1 | [32b-28r-24i-Valeria](#cpu-25) / 1024 / register / mmio | 32 / shared / iterative32 | 106,959 | 67,719 |
| 2 | [32b-30r-24i-Valeria](#cpu-26) / 1024 / register / mmio | 32 / shared / iterative32 | 107,221 | 67,719 |
| 3 | [32b-28r-26i-Vera](#cpu-31) / 1024 / register / ports | 32 / shared / iterative32 | 107,379 | 68,157 |
| 4 | [32b-30r-26i-Vera](#cpu-32) / 1024 / register / ports | 32 / shared / iterative32 | 107,641 | 68,157 |
| 5 | [32b-28r-24i-Valeria](#cpu-25) / 1024 / register / mmio | 8 / shared / iterative32 | 108,058 | 120,024 |
| 6 | [32b-28r-24i-Valeria](#cpu-25) / 1024 / register / mmio | 32 / dedicated / iterative32 | 108,102 | 67,719 |
| 7 | [32b-28r-24i-Valeria](#cpu-25) / 1024 / register / mmio | 1 / shared / iterative32 | 108,155 | 608,204 |
| 8 | [32b-28r-25i-Virginia](#cpu-1) / 1024 / register / mmio | 32 / shared / iterative32 | 108,175 | 49,615 |
| 9 | [32b-30r-24i-Valeria](#cpu-26) / 1024 / register / mmio | 8 / shared / iterative32 | 108,320 | 120,024 |
| 10 | [32b-30r-24i-Valeria](#cpu-26) / 1024 / register / mmio | 32 / dedicated / iterative32 | 108,364 | 67,719 |
| 11 | [32b-30r-24i-Valeria](#cpu-26) / 1024 / register / mmio | 1 / shared / iterative32 | 108,417 | 608,204 |
| 12 | [32b-30r-25i-Virginia](#cpu-2) / 1024 / register / mmio | 32 / shared / iterative32 | 108,437 | 49,615 |
| 13 | [32b-28r-26i-Vera](#cpu-31) / 1024 / register / ports | 8 / shared / iterative32 | 108,478 | 121,119 |
| 14 | [32b-28r-26i-Vera](#cpu-31) / 1024 / register / ports | 32 / dedicated / iterative32 | 108,522 | 68,157 |
| 15 | [32b-28r-26i-Vera](#cpu-31) / 1024 / register / ports | 1 / shared / iterative32 | 108,575 | 615,431 |
| 16 | [32b-28r-27i-Zoe](#cpu-7) / 1024 / register / ports | 32 / shared / iterative32 | 108,595 | 50,053 |
| 17 | [32b-30r-26i-Vera](#cpu-32) / 1024 / register / ports | 8 / shared / iterative32 | 108,740 | 121,119 |
| 18 | [32b-30r-26i-Vera](#cpu-32) / 1024 / register / ports | 32 / dedicated / iterative32 | 108,784 | 68,157 |
| 19 | [32b-30r-26i-Vera](#cpu-32) / 1024 / register / ports | 1 / shared / iterative32 | 108,837 | 615,431 |
| 20 | [32b-30r-27i-Zoe](#cpu-8) / 1024 / register / ports | 32 / shared / iterative32 | 108,857 | 50,053 |
| 21 | [32b-28r-24i-Valeria](#cpu-25) / 1024 / register / mmio | 8 / dedicated / iterative32 | 109,198 | 112,623 |
| 22 | [32b-28r-25i-Virginia](#cpu-1) / 1024 / register / mmio | 8 / shared / iterative32 | 109,274 | 85,813 |
| 23 | [32b-28r-24i-Valeria](#cpu-25) / 1024 / register / mmio | 1 / dedicated / iterative32 | 109,295 | 531,727 |
| 24 | [32b-28r-25i-Virginia](#cpu-1) / 1024 / register / mmio | 32 / dedicated / iterative32 | 109,318 | 49,615 |
| 25 | [32b-28r-25i-Virginia](#cpu-1) / 1024 / register / mmio | 1 / shared / iterative32 | 109,371 | 423,661 |
| 26 | [32b-30r-24i-Valeria](#cpu-26) / 1024 / register / mmio | 8 / dedicated / iterative32 | 109,460 | 112,623 |
| 27 | [32b-30r-25i-Virginia](#cpu-2) / 1024 / register / mmio | 8 / shared / iterative32 | 109,536 | 85,813 |
| 28 | [32b-30r-24i-Valeria](#cpu-26) / 1024 / register / mmio | 1 / dedicated / iterative32 | 109,557 | 531,727 |
| 29 | [32b-30r-25i-Virginia](#cpu-2) / 1024 / register / mmio | 32 / dedicated / iterative32 | 109,580 | 49,615 |
| 30 | [32b-28r-26i-Vera](#cpu-31) / 1024 / register / ports | 8 / dedicated / iterative32 | 109,618 | 114,375 |
| 31 | [32b-30r-25i-Virginia](#cpu-2) / 1024 / register / mmio | 1 / shared / iterative32 | 109,633 | 423,661 |
| 32 | [32b-28r-27i-Zoe](#cpu-7) / 1024 / register / ports | 8 / shared / iterative32 | 109,694 | 86,908 |
| 33 | [32b-28r-26i-Vera](#cpu-31) / 1024 / register / ports | 1 / dedicated / iterative32 | 109,715 | 545,743 |
| 34 | [32b-28r-27i-Zoe](#cpu-7) / 1024 / register / ports | 32 / dedicated / iterative32 | 109,738 | 50,053 |
| 35 | [32b-28r-27i-Zoe](#cpu-7) / 1024 / register / ports | 1 / shared / iterative32 | 109,791 | 430,888 |
| 36 | [32b-30r-26i-Vera](#cpu-32) / 1024 / register / ports | 8 / dedicated / iterative32 | 109,880 | 114,375 |
| 37 | [32b-30r-27i-Zoe](#cpu-8) / 1024 / register / ports | 8 / shared / iterative32 | 109,956 | 86,908 |
| 38 | [32b-30r-26i-Vera](#cpu-32) / 1024 / register / ports | 1 / dedicated / iterative32 | 109,977 | 545,743 |
| 39 | [32b-30r-27i-Zoe](#cpu-8) / 1024 / register / ports | 32 / dedicated / iterative32 | 110,000 | 50,053 |
| 40 | [32b-30r-27i-Zoe](#cpu-8) / 1024 / register / ports | 1 / shared / iterative32 | 110,053 | 430,888 |
| 41 | [32b-28r-25i-Virginia](#cpu-1) / 1024 / register / mmio | 8 / dedicated / iterative32 | 110,414 | 78,412 |
| 42 | [32b-28r-25i-Virginia](#cpu-1) / 1024 / register / mmio | 1 / dedicated / iterative32 | 110,511 | 347,184 |
| 43 | [32b-30r-25i-Virginia](#cpu-2) / 1024 / register / mmio | 8 / dedicated / iterative32 | 110,676 | 78,412 |
| 44 | [32b-30r-25i-Virginia](#cpu-2) / 1024 / register / mmio | 1 / dedicated / iterative32 | 110,773 | 347,184 |
| 45 | [32b-28r-27i-Zoe](#cpu-7) / 1024 / register / ports | 8 / dedicated / iterative32 | 110,834 | 80,164 |
| 46 | [32b-28r-27i-Zoe](#cpu-7) / 1024 / register / ports | 1 / dedicated / iterative32 | 110,931 | 361,200 |
| 47 | [32b-30r-27i-Zoe](#cpu-8) / 1024 / register / ports | 8 / dedicated / iterative32 | 111,096 | 80,164 |
| 48 | [32b-30r-27i-Zoe](#cpu-8) / 1024 / register / ports | 1 / dedicated / iterative32 | 111,193 | 361,200 |
| 49 | [32b-28r-25i-Valeria-Elena](#cpu-37) / 1024 / direct / mmio | 32 / shared / iterative32 | 111,211 | 68,486 |
| 50 | [32b-30r-25i-Valeria-Elena](#cpu-38) / 1024 / direct / mmio | 32 / shared / iterative32 | 111,473 | 68,486 |
| 51 | [32b-28r-27i-Vera-Elena](#cpu-40) / 1024 / direct / ports | 32 / shared / iterative32 | 111,631 | 68,924 |
| 52 | [32b-30r-27i-Vera-Elena](#cpu-41) / 1024 / direct / ports | 32 / shared / iterative32 | 111,893 | 68,924 |
| 53 | [32b-28r-25i-Valeria-Elena](#cpu-37) / 1024 / direct / mmio | 8 / shared / iterative32 | 112,310 | 117,851 |
| 54 | [32b-28r-25i-Valeria-Elena](#cpu-37) / 1024 / direct / mmio | 32 / dedicated / iterative32 | 112,354 | 68,486 |
| 55 | [32b-28r-25i-Valeria-Elena](#cpu-37) / 1024 / direct / mmio | 1 / shared / iterative32 | 112,407 | 578,591 |
| 56 | [32b-28r-26i-Virginia-Elena](#cpu-13) / 1024 / direct / mmio | 32 / shared / iterative32 | 112,423 | 50,382 |
| 57 | [32b-30r-25i-Valeria-Elena](#cpu-38) / 1024 / direct / mmio | 8 / shared / iterative32 | 112,572 | 117,851 |
| 58 | [32b-30r-25i-Valeria-Elena](#cpu-38) / 1024 / direct / mmio | 32 / dedicated / iterative32 | 112,616 | 68,486 |
| 59 | [32b-30r-25i-Valeria-Elena](#cpu-38) / 1024 / direct / mmio | 1 / shared / iterative32 | 112,669 | 578,591 |
| 60 | [32b-30r-26i-Virginia-Elena](#cpu-14) / 1024 / direct / mmio | 32 / shared / iterative32 | 112,685 | 50,382 |
| 61 | [32b-28r-27i-Vera-Elena](#cpu-40) / 1024 / direct / ports | 8 / shared / iterative32 | 112,730 | 118,946 |
| 62 | [32b-28r-27i-Vera-Elena](#cpu-40) / 1024 / direct / ports | 32 / dedicated / iterative32 | 112,774 | 68,924 |
| 63 | [32b-28r-27i-Vera-Elena](#cpu-40) / 1024 / direct / ports | 1 / shared / iterative32 | 112,827 | 585,818 |
| 64 | [32b-28r-28i-Zoe-Elena](#cpu-16) / 1024 / direct / ports | 32 / shared / iterative32 | 112,843 | 50,820 |
| 65 | [32b-30r-27i-Vera-Elena](#cpu-41) / 1024 / direct / ports | 8 / shared / iterative32 | 112,992 | 118,946 |
| 66 | [32b-30r-27i-Vera-Elena](#cpu-41) / 1024 / direct / ports | 32 / dedicated / iterative32 | 113,036 | 68,924 |
| 67 | [32b-30r-27i-Vera-Elena](#cpu-41) / 1024 / direct / ports | 1 / shared / iterative32 | 113,089 | 585,818 |
| 68 | [32b-30r-28i-Zoe-Elena](#cpu-17) / 1024 / direct / ports | 32 / shared / iterative32 | 113,105 | 50,820 |
| 69 | [32b-28r-25i-Valeria-Elena](#cpu-37) / 1024 / direct / mmio | 8 / dedicated / iterative32 | 113,450 | 108,245 |
| 70 | [32b-28r-25i-Valeria-Elena](#cpu-37) / 1024 / direct / mmio | 1 / dedicated / iterative32 | 113,547 | 479,329 |
| 71 | [32b-28r-26i-Virginia-Elena](#cpu-13) / 1024 / direct / mmio | 32 / dedicated / iterative32 | 113,566 | 50,382 |
| 72 | [32b-30r-25i-Valeria-Elena](#cpu-38) / 1024 / direct / mmio | 8 / dedicated / iterative32 | 113,712 | 108,245 |
| 73 | [32b-30r-25i-Valeria-Elena](#cpu-38) / 1024 / direct / mmio | 1 / dedicated / iterative32 | 113,809 | 479,329 |
| 74 | [32b-30r-26i-Virginia-Elena](#cpu-14) / 1024 / direct / mmio | 32 / dedicated / iterative32 | 113,828 | 50,382 |
| 75 | [32b-28r-27i-Vera-Elena](#cpu-40) / 1024 / direct / ports | 8 / dedicated / iterative32 | 113,870 | 109,997 |
| 76 | [32b-28r-27i-Vera-Elena](#cpu-40) / 1024 / direct / ports | 1 / dedicated / iterative32 | 113,967 | 493,345 |
| 77 | [32b-28r-28i-Zoe-Elena](#cpu-16) / 1024 / direct / ports | 32 / dedicated / iterative32 | 113,986 | 50,820 |
| 78 | [32b-30r-27i-Vera-Elena](#cpu-41) / 1024 / direct / ports | 8 / dedicated / iterative32 | 114,132 | 109,997 |
| 79 | [32b-30r-27i-Vera-Elena](#cpu-41) / 1024 / direct / ports | 1 / dedicated / iterative32 | 114,229 | 493,345 |
| 80 | [32b-30r-28i-Zoe-Elena](#cpu-17) / 1024 / direct / ports | 32 / dedicated / iterative32 | 114,248 | 50,820 |
| 81 | [32b-28r-29i-Valeria-Lucia](#cpu-43) / 1024 / address / mmio | 8 / shared / iterative32 | 116,082 | 114,639 |
| 82 | [32b-28r-29i-Valeria-Lucia](#cpu-43) / 1024 / address / mmio | 1 / shared / iterative32 | 116,179 | 540,715 |
| 83 | [32b-30r-29i-Valeria-Lucia](#cpu-44) / 1024 / address / mmio | 8 / shared / iterative32 | 116,311 | 114,639 |
| 84 | [32b-30r-29i-Valeria-Lucia](#cpu-44) / 1024 / address / mmio | 1 / shared / iterative32 | 116,408 | 540,715 |
| 85 | [32b-28r-31i-Vera-Lucia](#cpu-46) / 1024 / address / ports | 8 / shared / iterative32 | 116,480 | 115,734 |
| 86 | [32b-28r-31i-Vera-Lucia](#cpu-46) / 1024 / address / ports | 1 / shared / iterative32 | 116,577 | 547,942 |
| 87 | [32b-30r-31i-Vera-Lucia](#cpu-47) / 1024 / address / ports | 8 / shared / iterative32 | 116,745 | 115,734 |
| 88 | [32b-28r-29i-Valeria-Lucia](#cpu-43) / 1024 / address / mmio | 32 / shared / iterative32 | 116,764 | 68,988 |
| 89 | [32b-30r-31i-Vera-Lucia](#cpu-47) / 1024 / address / ports | 1 / shared / iterative32 | 116,842 | 547,942 |
| 90 | [32b-30r-29i-Valeria-Lucia](#cpu-44) / 1024 / address / mmio | 32 / shared / iterative32 | 117,026 | 68,988 |
| 91 | [32b-28r-31i-Vera-Lucia](#cpu-46) / 1024 / address / ports | 32 / shared / iterative32 | 117,222 | 69,426 |
| 92 | [32b-28r-29i-Valeria-Lucia](#cpu-43) / 1024 / address / mmio | 8 / dedicated / iterative32 | 117,225 | 109,248 |
| 93 | [32b-28r-30i-Virginia-Lucia](#cpu-19) / 1024 / address / mmio | 8 / shared / iterative32 | 117,246 | 80,428 |
| 94 | [32b-28r-29i-Valeria-Lucia](#cpu-43) / 1024 / address / mmio | 1 / dedicated / iterative32 | 117,322 | 485,008 |
| 95 | [32b-28r-30i-Virginia-Lucia](#cpu-19) / 1024 / address / mmio | 1 / shared / iterative32 | 117,343 | 356,172 |
| 96 | [32b-30r-31i-Vera-Lucia](#cpu-47) / 1024 / address / ports | 32 / shared / iterative32 | 117,439 | 69,426 |
| 97 | [32b-30r-29i-Valeria-Lucia](#cpu-44) / 1024 / address / mmio | 8 / dedicated / iterative32 | 117,451 | 109,248 |
| 98 | [32b-30r-30i-Virginia-Lucia](#cpu-20) / 1024 / address / mmio | 8 / shared / iterative32 | 117,508 | 80,428 |
| 99 | [32b-30r-29i-Valeria-Lucia](#cpu-44) / 1024 / address / mmio | 1 / dedicated / iterative32 | 117,548 | 485,008 |
| 100 | [32b-30r-30i-Virginia-Lucia](#cpu-20) / 1024 / address / mmio | 1 / shared / iterative32 | 117,605 | 356,172 |
| 101 | [32b-28r-31i-Vera-Lucia](#cpu-46) / 1024 / address / ports | 8 / dedicated / iterative32 | 117,620 | 111,000 |
| 102 | [32b-28r-32i-Zoe-Lucia](#cpu-22) / 1024 / address / ports | 8 / shared / iterative32 | 117,683 | 81,523 |
| 103 | [32b-28r-31i-Vera-Lucia](#cpu-46) / 1024 / address / ports | 1 / dedicated / iterative32 | 117,717 | 499,024 |
| 104 | [32b-28r-32i-Zoe-Lucia](#cpu-22) / 1024 / address / ports | 1 / shared / iterative32 | 117,780 | 363,399 |
| 105 | [32b-30r-31i-Vera-Lucia](#cpu-47) / 1024 / address / ports | 8 / dedicated / iterative32 | 117,885 | 111,000 |
| 106 | [32b-28r-29i-Valeria-Lucia](#cpu-43) / 1024 / address / mmio | 32 / dedicated / iterative32 | 117,907 | 68,988 |
| 107 | [32b-30r-32i-Zoe-Lucia](#cpu-23) / 1024 / address / ports | 8 / shared / iterative32 | 117,942 | 81,523 |
| 108 | [32b-30r-31i-Vera-Lucia](#cpu-47) / 1024 / address / ports | 1 / dedicated / iterative32 | 117,982 | 499,024 |
| 109 | [32b-30r-32i-Zoe-Lucia](#cpu-23) / 1024 / address / ports | 1 / shared / iterative32 | 118,039 | 363,399 |
| 110 | [32b-30r-29i-Valeria-Lucia](#cpu-44) / 1024 / address / mmio | 32 / dedicated / iterative32 | 118,169 | 68,988 |
| 111 | [32b-28r-31i-Vera-Lucia](#cpu-46) / 1024 / address / ports | 32 / dedicated / iterative32 | 118,341 | 69,426 |
| 112 | [32b-28r-30i-Virginia-Lucia](#cpu-19) / 1024 / address / mmio | 8 / dedicated / iterative32 | 118,386 | 75,037 |
| 113 | [32b-28r-30i-Virginia-Lucia](#cpu-19) / 1024 / address / mmio | 1 / dedicated / iterative32 | 118,483 | 300,465 |
| 114 | [32b-30r-31i-Vera-Lucia](#cpu-47) / 1024 / address / ports | 32 / dedicated / iterative32 | 118,582 | 69,426 |
| 115 | [32b-30r-30i-Virginia-Lucia](#cpu-20) / 1024 / address / mmio | 8 / dedicated / iterative32 | 118,648 | 75,037 |
| 116 | [32b-30r-30i-Virginia-Lucia](#cpu-20) / 1024 / address / mmio | 1 / dedicated / iterative32 | 118,745 | 300,465 |
| 117 | [32b-28r-32i-Zoe-Lucia](#cpu-22) / 1024 / address / ports | 8 / dedicated / iterative32 | 118,823 | 76,789 |
| 118 | [32b-28r-32i-Zoe-Lucia](#cpu-22) / 1024 / address / ports | 1 / dedicated / iterative32 | 118,920 | 314,481 |
| 119 | [32b-30r-32i-Zoe-Lucia](#cpu-23) / 1024 / address / ports | 8 / dedicated / iterative32 | 119,082 | 76,789 |
| 120 | [32b-30r-32i-Zoe-Lucia](#cpu-23) / 1024 / address / ports | 1 / dedicated / iterative32 | 119,179 | 314,481 |
| 121 | [32b-28r-26i-Virginia-Elena](#cpu-13) / 1024 / direct / mmio | 8 / shared / iterative32 | 121,964 | 83,640 |
| 122 | [32b-28r-26i-Virginia-Elena](#cpu-13) / 1024 / direct / mmio | 1 / shared / iterative32 | 122,061 | 394,048 |
| 123 | [32b-30r-26i-Virginia-Elena](#cpu-14) / 1024 / direct / mmio | 8 / shared / iterative32 | 122,226 | 83,640 |
| 124 | [32b-30r-26i-Virginia-Elena](#cpu-14) / 1024 / direct / mmio | 1 / shared / iterative32 | 122,323 | 394,048 |
| 125 | [32b-28r-28i-Zoe-Elena](#cpu-16) / 1024 / direct / ports | 8 / shared / iterative32 | 122,384 | 84,735 |
| 126 | [32b-28r-28i-Zoe-Elena](#cpu-16) / 1024 / direct / ports | 1 / shared / iterative32 | 122,481 | 401,275 |
| 127 | [32b-30r-28i-Zoe-Elena](#cpu-17) / 1024 / direct / ports | 8 / shared / iterative32 | 122,646 | 84,735 |
| 128 | [32b-30r-28i-Zoe-Elena](#cpu-17) / 1024 / direct / ports | 1 / shared / iterative32 | 122,743 | 401,275 |
| 129 | [32b-28r-26i-Virginia-Elena](#cpu-13) / 1024 / direct / mmio | 8 / dedicated / iterative32 | 123,104 | 74,034 |
| 130 | [32b-28r-26i-Virginia-Elena](#cpu-13) / 1024 / direct / mmio | 1 / dedicated / iterative32 | 123,201 | 294,786 |
| 131 | [32b-30r-26i-Virginia-Elena](#cpu-14) / 1024 / direct / mmio | 8 / dedicated / iterative32 | 123,366 | 74,034 |
| 132 | [32b-30r-26i-Virginia-Elena](#cpu-14) / 1024 / direct / mmio | 1 / dedicated / iterative32 | 123,463 | 294,786 |
| 133 | [32b-28r-28i-Zoe-Elena](#cpu-16) / 1024 / direct / ports | 8 / dedicated / iterative32 | 123,524 | 75,786 |
| 134 | [32b-28r-28i-Zoe-Elena](#cpu-16) / 1024 / direct / ports | 1 / dedicated / iterative32 | 123,621 | 308,802 |
| 135 | [32b-30r-28i-Zoe-Elena](#cpu-17) / 1024 / direct / ports | 8 / dedicated / iterative32 | 123,786 | 75,786 |
| 136 | [32b-30r-28i-Zoe-Elena](#cpu-17) / 1024 / direct / ports | 1 / dedicated / iterative32 | 123,883 | 308,802 |
| 137 | [32b-28r-29i-Valeria-Clara](#cpu-28) / 1024 / retained / mmio | 32 / shared / iterative32 | 126,284 | 67,747 |
| 138 | [32b-28r-29i-Valeria-Clara](#cpu-28) / 1024 / retained / mmio | 8 / shared / iterative32 | 126,325 | 113,398 |
| 139 | [32b-28r-29i-Valeria-Clara](#cpu-28) / 1024 / retained / mmio | 1 / shared / iterative32 | 126,422 | 539,474 |
| 140 | [32b-30r-29i-Valeria-Clara](#cpu-29) / 1024 / retained / mmio | 8 / shared / iterative32 | 126,554 | 113,398 |
| 141 | [32b-30r-29i-Valeria-Clara](#cpu-29) / 1024 / retained / mmio | 1 / shared / iterative32 | 126,651 | 539,474 |
| 142 | [32b-28r-31i-Vera-Clara](#cpu-34) / 1024 / retained / ports | 32 / shared / iterative32 | 126,892 | 68,185 |
| 143 | [32b-28r-31i-Vera-Clara](#cpu-34) / 1024 / retained / ports | 8 / shared / iterative32 | 126,923 | 114,493 |
| 144 | [32b-28r-31i-Vera-Clara](#cpu-34) / 1024 / retained / ports | 1 / shared / iterative32 | 127,020 | 546,701 |
| 145 | [32b-30r-31i-Vera-Clara](#cpu-35) / 1024 / retained / ports | 8 / shared / iterative32 | 127,188 | 114,493 |
| 146 | [32b-30r-31i-Vera-Clara](#cpu-35) / 1024 / retained / ports | 1 / shared / iterative32 | 127,285 | 546,701 |
| 147 | [32b-30r-29i-Valeria-Clara](#cpu-29) / 1024 / retained / mmio | 32 / shared / iterative32 | 127,445 | 67,747 |
| 148 | [32b-28r-29i-Valeria-Clara](#cpu-28) / 1024 / retained / mmio | 8 / dedicated / iterative32 | 127,468 | 108,007 |
| 149 | [32b-28r-30i-Virginia-Clara](#cpu-4) / 1024 / retained / mmio | 8 / shared / iterative32 | 127,489 | 79,187 |
| 150 | [32b-28r-30i-Virginia-Clara](#cpu-4) / 1024 / retained / mmio | 1 / shared / iterative32 | 127,586 | 354,931 |
| 151 | [32b-28r-29i-Valeria-Clara](#cpu-28) / 1024 / retained / mmio | 32 / dedicated / iterative32 | 127,676 | 67,747 |
| 152 | [32b-30r-30i-Virginia-Clara](#cpu-5) / 1024 / retained / mmio | 8 / shared / iterative32 | 127,751 | 79,187 |
| 153 | [32b-30r-30i-Virginia-Clara](#cpu-5) / 1024 / retained / mmio | 1 / shared / iterative32 | 127,848 | 354,931 |
| 154 | [32b-30r-29i-Valeria-Clara](#cpu-29) / 1024 / retained / mmio | 32 / dedicated / iterative32 | 127,938 | 67,747 |
| 155 | [32b-28r-31i-Vera-Clara](#cpu-34) / 1024 / retained / ports | 8 / dedicated / iterative32 | 128,063 | 109,759 |
| 156 | [32b-28r-30i-Virginia-Lucia](#cpu-19) / 1024 / address / mmio | 32 / shared / iterative32 | 128,092 | 50,884 |
| 157 | [32b-28r-32i-Zoe-Clara](#cpu-10) / 1024 / retained / ports | 8 / shared / iterative32 | 128,135 | 80,282 |
| 158 | [32b-28r-32i-Zoe-Clara](#cpu-10) / 1024 / retained / ports | 1 / shared / iterative32 | 128,232 | 362,158 |
| 159 | [32b-28r-31i-Vera-Clara](#cpu-34) / 1024 / retained / ports | 32 / dedicated / iterative32 | 128,278 | 68,185 |
| 160 | [32b-30r-31i-Vera-Clara](#cpu-35) / 1024 / retained / ports | 8 / dedicated / iterative32 | 128,328 | 109,759 |
| 161 | [32b-30r-30i-Virginia-Lucia](#cpu-20) / 1024 / address / mmio | 32 / shared / iterative32 | 128,354 | 50,884 |
| 162 | [32b-30r-32i-Zoe-Clara](#cpu-11) / 1024 / retained / ports | 8 / shared / iterative32 | 128,394 | 80,282 |
| 163 | [32b-30r-32i-Zoe-Clara](#cpu-11) / 1024 / retained / ports | 1 / shared / iterative32 | 128,491 | 362,158 |
| 164 | [32b-28r-32i-Zoe-Lucia](#cpu-22) / 1024 / address / ports | 32 / shared / iterative32 | 128,523 | 51,322 |
| 165 | [32b-28r-30i-Virginia-Clara](#cpu-4) / 1024 / retained / mmio | 8 / dedicated / iterative32 | 128,629 | 73,796 |
| 166 | [32b-30r-32i-Zoe-Lucia](#cpu-23) / 1024 / address / ports | 32 / shared / iterative32 | 128,743 | 51,322 |
| 167 | [32b-30r-30i-Virginia-Clara](#cpu-5) / 1024 / retained / mmio | 8 / dedicated / iterative32 | 128,891 | 73,796 |
| 168 | [32b-30r-31i-Vera-Clara](#cpu-35) / 1024 / retained / ports | 32 / shared / iterative32 | 129,238 | 68,185 |
| 169 | [32b-28r-32i-Zoe-Clara](#cpu-10) / 1024 / retained / ports | 8 / dedicated / iterative32 | 129,275 | 75,548 |
| 170 | [32b-28r-29i-Valeria-Clara](#cpu-28) / 1024 / retained / mmio | 1 / dedicated / iterative32 | 130,176 | 483,767 |
| 171 | [32b-30r-29i-Valeria-Clara](#cpu-29) / 1024 / retained / mmio | 1 / dedicated / iterative32 | 130,542 | 483,767 |
| 172 | [32b-28r-30i-Virginia-Lucia](#cpu-19) / 1024 / address / mmio | 32 / dedicated / iterative32 | 130,571 | 50,884 |
| 173 | [32b-30r-31i-Vera-Clara](#cpu-35) / 1024 / retained / ports | 32 / dedicated / iterative32 | 130,666 | 68,185 |
| 174 | [32b-30r-30i-Virginia-Lucia](#cpu-20) / 1024 / address / mmio | 32 / dedicated / iterative32 | 130,833 | 50,884 |
| 175 | [32b-30r-29i-Valeria-Clara](#cpu-29) / 1024 / retained / mmio | 8 / dedicated / iterative32 | 130,870 | 108,007 |
| 176 | [32b-28r-32i-Zoe-Lucia](#cpu-22) / 1024 / address / ports | 32 / dedicated / iterative32 | 131,002 | 51,322 |
| 177 | [32b-30r-32i-Zoe-Lucia](#cpu-23) / 1024 / address / ports | 32 / dedicated / iterative32 | 131,222 | 51,322 |
| 178 | [32b-28r-31i-Vera-Clara](#cpu-34) / 1024 / retained / ports | 1 / dedicated / iterative32 | 131,727 | 497,783 |
| 179 | [32b-30r-31i-Vera-Clara](#cpu-35) / 1024 / retained / ports | 1 / dedicated / iterative32 | 132,096 | 497,783 |
| 180 | [32b-30r-30i-Virginia-Clara](#cpu-5) / 1024 / retained / mmio | 32 / shared / iterative32 | 136,616 | 49,643 |
| 181 | [32b-28r-30i-Virginia-Clara](#cpu-4) / 1024 / retained / mmio | 32 / shared / iterative32 | 137,415 | 49,643 |
| 182 | [32b-28r-32i-Zoe-Clara](#cpu-10) / 1024 / retained / ports | 32 / dedicated / iterative32 | 137,769 | 50,081 |
| 183 | [32b-28r-32i-Zoe-Clara](#cpu-10) / 1024 / retained / ports | 32 / shared / iterative32 | 139,166 | 50,081 |
| 184 | [32b-30r-32i-Zoe-Clara](#cpu-11) / 1024 / retained / ports | 32 / shared / iterative32 | 139,802 | 50,081 |
| 185 | [32b-28r-30i-Virginia-Clara](#cpu-4) / 1024 / retained / mmio | 1 / dedicated / iterative32 | 141,251 | 299,224 |
| 186 | [32b-30r-32i-Zoe-Clara](#cpu-11) / 1024 / retained / ports | 8 / dedicated / iterative32 | 141,500 | 75,548 |
| 187 | [32b-28r-30i-Virginia-Clara](#cpu-4) / 1024 / retained / mmio | 32 / dedicated / iterative32 | 141,514 | 49,643 |
| 188 | [32b-28r-24i-Valeria](#cpu-25) / 1024 / register / mmio | 32 / shared / combinational | 141,571 | 66,510 |
| 189 | [32b-30r-30i-Virginia-Clara](#cpu-5) / 1024 / retained / mmio | 1 / dedicated / iterative32 | 141,595 | 299,224 |
| 190 | [32b-30r-24i-Valeria](#cpu-26) / 1024 / register / mmio | 32 / shared / combinational | 141,833 | 66,510 |
| 191 | [32b-28r-26i-Vera](#cpu-31) / 1024 / register / ports | 32 / shared / combinational | 141,985 | 66,948 |
| 192 | [32b-30r-26i-Vera](#cpu-32) / 1024 / register / ports | 32 / shared / combinational | 142,247 | 66,948 |
| 193 | [32b-28r-32i-Zoe-Clara](#cpu-10) / 1024 / retained / ports | 1 / dedicated / iterative32 | 142,280 | 313,240 |
| 194 | [32b-28r-24i-Valeria](#cpu-25) / 1024 / register / mmio | 32 / dedicated / combinational | 142,714 | 66,510 |
| 195 | [32b-30r-32i-Zoe-Clara](#cpu-11) / 1024 / retained / ports | 1 / dedicated / iterative32 | 142,725 | 313,240 |
| 196 | [32b-28r-25i-Virginia](#cpu-1) / 1024 / register / mmio | 32 / shared / combinational | 142,774 | 48,406 |
| 197 | [32b-30r-30i-Virginia-Clara](#cpu-5) / 1024 / retained / mmio | 32 / dedicated / iterative32 | 142,822 | 49,643 |
| 198 | [32b-30r-24i-Valeria](#cpu-26) / 1024 / register / mmio | 32 / dedicated / combinational | 142,976 | 66,510 |
| 199 | [32b-30r-25i-Virginia](#cpu-2) / 1024 / register / mmio | 32 / shared / combinational | 143,036 | 48,406 |
| 200 | [32b-28r-26i-Vera](#cpu-31) / 1024 / register / ports | 32 / dedicated / combinational | 143,128 | 66,948 |
| 201 | [32b-28r-27i-Zoe](#cpu-7) / 1024 / register / ports | 32 / shared / combinational | 143,197 | 48,844 |
| 202 | [32b-28r-24i-Valeria](#cpu-25) / 1024 / register / mmio | 8 / shared / combinational | 143,291 | 118,815 |
| 203 | [32b-28r-24i-Valeria](#cpu-25) / 1024 / register / mmio | 1 / shared / combinational | 143,388 | 606,995 |
| 204 | [32b-30r-26i-Vera](#cpu-32) / 1024 / register / ports | 32 / dedicated / combinational | 143,390 | 66,948 |
| 205 | [32b-30r-27i-Zoe](#cpu-8) / 1024 / register / ports | 32 / shared / combinational | 143,459 | 48,844 |
| 206 | [32b-30r-24i-Valeria](#cpu-26) / 1024 / register / mmio | 8 / shared / combinational | 143,553 | 118,815 |
| 207 | [32b-30r-24i-Valeria](#cpu-26) / 1024 / register / mmio | 1 / shared / combinational | 143,650 | 606,995 |
| 208 | [32b-28r-26i-Vera](#cpu-31) / 1024 / register / ports | 8 / shared / combinational | 143,708 | 119,910 |
| 209 | [32b-28r-26i-Vera](#cpu-31) / 1024 / register / ports | 1 / shared / combinational | 143,805 | 614,222 |
| 210 | [32b-28r-25i-Virginia](#cpu-1) / 1024 / register / mmio | 32 / dedicated / combinational | 143,917 | 48,406 |
| 211 | [32b-30r-26i-Vera](#cpu-32) / 1024 / register / ports | 8 / shared / combinational | 143,970 | 119,910 |
| 212 | [32b-30r-26i-Vera](#cpu-32) / 1024 / register / ports | 1 / shared / combinational | 144,067 | 614,222 |
| 213 | [32b-30r-25i-Virginia](#cpu-2) / 1024 / register / mmio | 32 / dedicated / combinational | 144,179 | 48,406 |
| 214 | [32b-30r-32i-Zoe-Clara](#cpu-11) / 1024 / retained / ports | 32 / dedicated / iterative32 | 144,183 | 50,081 |
| 215 | [32b-28r-27i-Zoe](#cpu-7) / 1024 / register / ports | 32 / dedicated / combinational | 144,340 | 48,844 |
| 216 | [32b-28r-24i-Valeria](#cpu-25) / 1024 / register / mmio | 8 / dedicated / combinational | 144,431 | 111,414 |
| 217 | [32b-28r-25i-Virginia](#cpu-1) / 1024 / register / mmio | 8 / shared / combinational | 144,488 | 84,604 |
| 218 | [32b-28r-24i-Valeria](#cpu-25) / 1024 / register / mmio | 1 / dedicated / combinational | 144,528 | 530,518 |
| 219 | [32b-28r-25i-Virginia](#cpu-1) / 1024 / register / mmio | 1 / shared / combinational | 144,585 | 422,452 |
| 220 | [32b-30r-27i-Zoe](#cpu-8) / 1024 / register / ports | 32 / dedicated / combinational | 144,602 | 48,844 |
| 221 | [32b-30r-24i-Valeria](#cpu-26) / 1024 / register / mmio | 8 / dedicated / combinational | 144,693 | 111,414 |
| 222 | [32b-30r-25i-Virginia](#cpu-2) / 1024 / register / mmio | 8 / shared / combinational | 144,750 | 84,604 |
| 223 | [32b-30r-24i-Valeria](#cpu-26) / 1024 / register / mmio | 1 / dedicated / combinational | 144,790 | 530,518 |
| 224 | [32b-30r-25i-Virginia](#cpu-2) / 1024 / register / mmio | 1 / shared / combinational | 144,847 | 422,452 |
| 225 | [32b-28r-26i-Vera](#cpu-31) / 1024 / register / ports | 8 / dedicated / combinational | 144,848 | 113,166 |
| 226 | [32b-28r-27i-Zoe](#cpu-7) / 1024 / register / ports | 8 / shared / combinational | 144,920 | 85,699 |
| 227 | [32b-28r-26i-Vera](#cpu-31) / 1024 / register / ports | 1 / dedicated / combinational | 144,945 | 544,534 |
| 228 | [32b-28r-27i-Zoe](#cpu-7) / 1024 / register / ports | 1 / shared / combinational | 145,017 | 429,679 |
| 229 | [32b-30r-26i-Vera](#cpu-32) / 1024 / register / ports | 8 / dedicated / combinational | 145,110 | 113,166 |
| 230 | [32b-30r-27i-Zoe](#cpu-8) / 1024 / register / ports | 8 / shared / combinational | 145,182 | 85,699 |
| 231 | [32b-30r-26i-Vera](#cpu-32) / 1024 / register / ports | 1 / dedicated / combinational | 145,207 | 544,534 |
| 232 | [32b-30r-27i-Zoe](#cpu-8) / 1024 / register / ports | 1 / shared / combinational | 145,279 | 429,679 |
| 233 | [32b-28r-25i-Virginia](#cpu-1) / 1024 / register / mmio | 8 / dedicated / combinational | 145,628 | 77,203 |
| 234 | [32b-28r-25i-Virginia](#cpu-1) / 1024 / register / mmio | 1 / dedicated / combinational | 145,725 | 345,975 |
| 235 | [32b-30r-25i-Virginia](#cpu-2) / 1024 / register / mmio | 8 / dedicated / combinational | 145,890 | 77,203 |
| 236 | [32b-28r-25i-Valeria-Elena](#cpu-37) / 1024 / direct / mmio | 32 / shared / combinational | 145,952 | 67,277 |
| 237 | [32b-30r-25i-Virginia](#cpu-2) / 1024 / register / mmio | 1 / dedicated / combinational | 145,987 | 345,975 |
| 238 | [32b-28r-27i-Zoe](#cpu-7) / 1024 / register / ports | 8 / dedicated / combinational | 146,060 | 78,955 |
| 239 | [32b-28r-27i-Zoe](#cpu-7) / 1024 / register / ports | 1 / dedicated / combinational | 146,157 | 359,991 |
| 240 | [32b-30r-25i-Valeria-Elena](#cpu-38) / 1024 / direct / mmio | 32 / shared / combinational | 146,214 | 67,277 |
| 241 | [32b-30r-27i-Zoe](#cpu-8) / 1024 / register / ports | 8 / dedicated / combinational | 146,322 | 78,955 |
| 242 | [32b-28r-27i-Vera-Elena](#cpu-40) / 1024 / direct / ports | 32 / shared / combinational | 146,363 | 67,715 |
| 243 | [32b-30r-27i-Zoe](#cpu-8) / 1024 / register / ports | 1 / dedicated / combinational | 146,419 | 359,991 |
| 244 | [32b-30r-27i-Vera-Elena](#cpu-41) / 1024 / direct / ports | 32 / shared / combinational | 146,625 | 67,715 |
| 245 | [32b-28r-25i-Valeria-Elena](#cpu-37) / 1024 / direct / mmio | 32 / dedicated / combinational | 147,095 | 67,277 |
| 246 | [32b-30r-25i-Valeria-Elena](#cpu-38) / 1024 / direct / mmio | 32 / dedicated / combinational | 147,357 | 67,277 |
| 247 | [32b-28r-27i-Vera-Elena](#cpu-40) / 1024 / direct / ports | 32 / dedicated / combinational | 147,506 | 67,715 |
| 248 | [32b-28r-25i-Valeria-Elena](#cpu-37) / 1024 / direct / mmio | 8 / shared / combinational | 147,540 | 116,642 |
| 249 | [32b-28r-25i-Valeria-Elena](#cpu-37) / 1024 / direct / mmio | 1 / shared / combinational | 147,637 | 577,382 |
| 250 | [32b-30r-27i-Vera-Elena](#cpu-41) / 1024 / direct / ports | 32 / dedicated / combinational | 147,768 | 67,715 |
| 251 | [32b-30r-25i-Valeria-Elena](#cpu-38) / 1024 / direct / mmio | 8 / shared / combinational | 147,802 | 116,642 |
| 252 | [32b-30r-25i-Valeria-Elena](#cpu-38) / 1024 / direct / mmio | 1 / shared / combinational | 147,899 | 577,382 |
| 253 | [32b-28r-27i-Vera-Elena](#cpu-40) / 1024 / direct / ports | 8 / shared / combinational | 147,960 | 117,737 |
| 254 | [32b-28r-27i-Vera-Elena](#cpu-40) / 1024 / direct / ports | 1 / shared / combinational | 148,057 | 584,609 |
| 255 | [32b-30r-27i-Vera-Elena](#cpu-41) / 1024 / direct / ports | 8 / shared / combinational | 148,222 | 117,737 |
| 256 | [32b-30r-27i-Vera-Elena](#cpu-41) / 1024 / direct / ports | 1 / shared / combinational | 148,319 | 584,609 |
| 257 | [32b-28r-25i-Valeria-Elena](#cpu-37) / 1024 / direct / mmio | 8 / dedicated / combinational | 148,680 | 107,036 |
| 258 | [32b-28r-26i-Virginia-Elena](#cpu-13) / 1024 / direct / mmio | 8 / shared / combinational | 148,743 | 82,431 |
| 259 | [32b-28r-25i-Valeria-Elena](#cpu-37) / 1024 / direct / mmio | 1 / dedicated / combinational | 148,777 | 478,120 |
| 260 | [32b-28r-26i-Virginia-Elena](#cpu-13) / 1024 / direct / mmio | 1 / shared / combinational | 148,840 | 392,839 |
| 261 | [32b-30r-25i-Valeria-Elena](#cpu-38) / 1024 / direct / mmio | 8 / dedicated / combinational | 148,942 | 107,036 |
| 262 | [32b-30r-26i-Virginia-Elena](#cpu-14) / 1024 / direct / mmio | 8 / shared / combinational | 149,005 | 82,431 |
| 263 | [32b-30r-25i-Valeria-Elena](#cpu-38) / 1024 / direct / mmio | 1 / dedicated / combinational | 149,039 | 478,120 |
| 264 | [32b-28r-27i-Vera-Elena](#cpu-40) / 1024 / direct / ports | 8 / dedicated / combinational | 149,100 | 108,788 |
| 265 | [32b-30r-26i-Virginia-Elena](#cpu-14) / 1024 / direct / mmio | 1 / shared / combinational | 149,102 | 392,839 |
| 266 | [32b-28r-28i-Zoe-Elena](#cpu-16) / 1024 / direct / ports | 8 / shared / combinational | 149,172 | 83,526 |
| 267 | [32b-28r-27i-Vera-Elena](#cpu-40) / 1024 / direct / ports | 1 / dedicated / combinational | 149,197 | 492,136 |
| 268 | [32b-28r-28i-Zoe-Elena](#cpu-16) / 1024 / direct / ports | 1 / shared / combinational | 149,269 | 400,066 |
| 269 | [32b-30r-27i-Vera-Elena](#cpu-41) / 1024 / direct / ports | 8 / dedicated / combinational | 149,362 | 108,788 |
| 270 | [32b-30r-28i-Zoe-Elena](#cpu-17) / 1024 / direct / ports | 8 / shared / combinational | 149,434 | 83,526 |
| 271 | [32b-30r-27i-Vera-Elena](#cpu-41) / 1024 / direct / ports | 1 / dedicated / combinational | 149,459 | 492,136 |
| 272 | [32b-30r-28i-Zoe-Elena](#cpu-17) / 1024 / direct / ports | 1 / shared / combinational | 149,531 | 400,066 |
| 273 | [32b-28r-26i-Virginia-Elena](#cpu-13) / 1024 / direct / mmio | 8 / dedicated / combinational | 149,883 | 72,825 |
| 274 | [32b-28r-26i-Virginia-Elena](#cpu-13) / 1024 / direct / mmio | 1 / dedicated / combinational | 149,980 | 293,577 |
| 275 | [32b-30r-26i-Virginia-Elena](#cpu-14) / 1024 / direct / mmio | 8 / dedicated / combinational | 150,145 | 72,825 |
| 276 | [32b-30r-26i-Virginia-Elena](#cpu-14) / 1024 / direct / mmio | 1 / dedicated / combinational | 150,242 | 293,577 |
| 277 | [32b-28r-28i-Zoe-Elena](#cpu-16) / 1024 / direct / ports | 8 / dedicated / combinational | 150,312 | 74,577 |
| 278 | [32b-28r-28i-Zoe-Elena](#cpu-16) / 1024 / direct / ports | 1 / dedicated / combinational | 150,409 | 307,593 |
| 279 | [32b-30r-28i-Zoe-Elena](#cpu-17) / 1024 / direct / ports | 8 / dedicated / combinational | 150,574 | 74,577 |
| 280 | [32b-30r-28i-Zoe-Elena](#cpu-17) / 1024 / direct / ports | 1 / dedicated / combinational | 150,671 | 307,593 |
| 281 | [32b-28r-29i-Valeria-Lucia](#cpu-43) / 1024 / address / mmio | 8 / shared / combinational | 151,317 | 113,430 |
| 282 | [32b-28r-29i-Valeria-Lucia](#cpu-43) / 1024 / address / mmio | 1 / shared / combinational | 151,414 | 539,506 |
| 283 | [32b-30r-29i-Valeria-Lucia](#cpu-44) / 1024 / address / mmio | 8 / shared / combinational | 151,561 | 113,430 |
| 284 | [32b-30r-29i-Valeria-Lucia](#cpu-44) / 1024 / address / mmio | 32 / shared / combinational | 151,627 | 67,779 |
| 285 | [32b-30r-29i-Valeria-Lucia](#cpu-44) / 1024 / address / mmio | 1 / shared / combinational | 151,658 | 539,506 |
| 286 | [32b-28r-31i-Vera-Lucia](#cpu-46) / 1024 / address / ports | 8 / shared / combinational | 151,751 | 114,525 |
| 287 | [32b-28r-31i-Vera-Lucia](#cpu-46) / 1024 / address / ports | 1 / shared / combinational | 151,848 | 546,733 |
| 288 | [32b-30r-31i-Vera-Lucia](#cpu-47) / 1024 / address / ports | 8 / shared / combinational | 152,007 | 114,525 |
| 289 | [32b-30r-31i-Vera-Lucia](#cpu-47) / 1024 / address / ports | 32 / shared / combinational | 152,049 | 68,217 |
| 290 | [32b-30r-31i-Vera-Lucia](#cpu-47) / 1024 / address / ports | 1 / shared / combinational | 152,104 | 546,733 |
| 291 | [32b-28r-30i-Virginia-Lucia](#cpu-19) / 1024 / address / mmio | 8 / shared / combinational | 152,505 | 79,219 |
| 292 | [32b-28r-30i-Virginia-Lucia](#cpu-19) / 1024 / address / mmio | 1 / shared / combinational | 152,602 | 354,963 |
| 293 | [32b-30r-30i-Virginia-Lucia](#cpu-20) / 1024 / address / mmio | 8 / shared / combinational | 152,767 | 79,219 |
| 294 | [32b-30r-30i-Virginia-Lucia](#cpu-20) / 1024 / address / mmio | 1 / shared / combinational | 152,864 | 354,963 |
| 295 | [32b-28r-32i-Zoe-Lucia](#cpu-22) / 1024 / address / ports | 8 / shared / combinational | 152,933 | 80,314 |
| 296 | [32b-28r-32i-Zoe-Lucia](#cpu-22) / 1024 / address / ports | 1 / shared / combinational | 153,030 | 362,190 |
| 297 | [32b-30r-32i-Zoe-Lucia](#cpu-23) / 1024 / address / ports | 8 / shared / combinational | 153,168 | 80,314 |
| 298 | [32b-30r-32i-Zoe-Lucia](#cpu-23) / 1024 / address / ports | 1 / shared / combinational | 153,265 | 362,190 |
| 299 | [32b-30r-29i-Valeria-Lucia](#cpu-44) / 1024 / address / mmio | 32 / dedicated / combinational | 153,866 | 67,779 |
| 300 | [32b-28r-29i-Valeria-Lucia](#cpu-43) / 1024 / address / mmio | 8 / dedicated / combinational | 154,250 | 108,039 |
| 301 | [32b-28r-29i-Valeria-Lucia](#cpu-43) / 1024 / address / mmio | 32 / dedicated / combinational | 154,254 | 67,779 |
| 302 | [32b-28r-29i-Valeria-Lucia](#cpu-43) / 1024 / address / mmio | 1 / dedicated / combinational | 154,347 | 483,799 |
| 303 | [32b-30r-29i-Valeria-Lucia](#cpu-44) / 1024 / address / mmio | 8 / dedicated / combinational | 154,497 | 108,039 |
| 304 | [32b-30r-29i-Valeria-Lucia](#cpu-44) / 1024 / address / mmio | 1 / dedicated / combinational | 154,594 | 483,799 |
| 305 | [32b-28r-31i-Vera-Lucia](#cpu-46) / 1024 / address / ports | 8 / dedicated / combinational | 154,687 | 109,791 |
| 306 | [32b-28r-31i-Vera-Lucia](#cpu-46) / 1024 / address / ports | 1 / dedicated / combinational | 154,784 | 497,815 |
| 307 | [32b-30r-31i-Vera-Lucia](#cpu-47) / 1024 / address / ports | 8 / dedicated / combinational | 154,943 | 109,791 |
| 308 | [32b-30r-31i-Vera-Lucia](#cpu-47) / 1024 / address / ports | 1 / dedicated / combinational | 155,040 | 497,815 |
| 309 | [32b-28r-26i-Virginia-Elena](#cpu-13) / 1024 / direct / mmio | 32 / shared / combinational | 155,396 | 49,173 |
| 310 | [32b-28r-29i-Valeria-Lucia](#cpu-43) / 1024 / address / mmio | 32 / shared / combinational | 155,591 | 67,779 |
| 311 | [32b-30r-26i-Virginia-Elena](#cpu-14) / 1024 / direct / mmio | 32 / shared / combinational | 155,658 | 49,173 |
| 312 | [32b-30r-31i-Vera-Lucia](#cpu-47) / 1024 / address / ports | 32 / dedicated / combinational | 155,700 | 68,217 |
| 313 | [32b-28r-28i-Zoe-Elena](#cpu-16) / 1024 / direct / ports | 32 / shared / combinational | 155,816 | 49,611 |
| 314 | [32b-32r-24i-Valeria](#cpu-27) / 1024 / register / mmio | 32 / shared / iterative32 | 155,900 | 67,719 |
| 315 | [32b-30r-28i-Zoe-Elena](#cpu-17) / 1024 / direct / ports | 32 / shared / combinational | 156,078 | 49,611 |
| 316 | [32b-32r-26i-Vera](#cpu-33) / 1024 / register / ports | 32 / shared / iterative32 | 156,320 | 68,157 |
| 317 | [32b-28r-26i-Virginia-Elena](#cpu-13) / 1024 / direct / mmio | 32 / dedicated / combinational | 156,539 | 49,173 |
| 318 | [32b-28r-31i-Vera-Lucia](#cpu-46) / 1024 / address / ports | 32 / shared / combinational | 156,591 | 68,217 |
| 319 | [32b-30r-26i-Virginia-Elena](#cpu-14) / 1024 / direct / mmio | 32 / dedicated / combinational | 156,801 | 49,173 |
| 320 | [32b-28r-28i-Zoe-Elena](#cpu-16) / 1024 / direct / ports | 32 / dedicated / combinational | 156,959 | 49,611 |
| 321 | [32b-32r-24i-Valeria](#cpu-27) / 1024 / register / mmio | 8 / shared / iterative32 | 156,999 | 120,024 |
| 322 | [32b-32r-24i-Valeria](#cpu-27) / 1024 / register / mmio | 32 / dedicated / iterative32 | 157,043 | 67,719 |
| 323 | [32b-32r-24i-Valeria](#cpu-27) / 1024 / register / mmio | 1 / shared / iterative32 | 157,096 | 608,204 |
| 324 | [32b-32r-25i-Virginia](#cpu-3) / 1024 / register / mmio | 32 / shared / iterative32 | 157,116 | 49,615 |
| 325 | [32b-30r-28i-Zoe-Elena](#cpu-17) / 1024 / direct / ports | 32 / dedicated / combinational | 157,221 | 49,611 |
| 326 | [32b-32r-26i-Vera](#cpu-33) / 1024 / register / ports | 8 / shared / iterative32 | 157,419 | 121,119 |
| 327 | [32b-32r-26i-Vera](#cpu-33) / 1024 / register / ports | 32 / dedicated / iterative32 | 157,463 | 68,157 |
| 328 | [32b-32r-26i-Vera](#cpu-33) / 1024 / register / ports | 1 / shared / iterative32 | 157,516 | 615,431 |
| 329 | [32b-32r-27i-Zoe](#cpu-9) / 1024 / register / ports | 32 / shared / iterative32 | 157,536 | 50,053 |
| 330 | [32b-28r-31i-Vera-Lucia](#cpu-46) / 1024 / address / ports | 32 / dedicated / combinational | 157,734 | 68,217 |
| 331 | [32b-32r-24i-Valeria](#cpu-27) / 1024 / register / mmio | 8 / dedicated / iterative32 | 158,139 | 112,623 |
| 332 | [32b-32r-25i-Virginia](#cpu-3) / 1024 / register / mmio | 8 / shared / iterative32 | 158,215 | 85,813 |
| 333 | [32b-32r-24i-Valeria](#cpu-27) / 1024 / register / mmio | 1 / dedicated / iterative32 | 158,236 | 531,727 |
| 334 | [32b-32r-25i-Virginia](#cpu-3) / 1024 / register / mmio | 32 / dedicated / iterative32 | 158,259 | 49,615 |
| 335 | [32b-32r-25i-Virginia](#cpu-3) / 1024 / register / mmio | 1 / shared / iterative32 | 158,312 | 423,661 |
| 336 | [32b-32r-26i-Vera](#cpu-33) / 1024 / register / ports | 8 / dedicated / iterative32 | 158,559 | 114,375 |
| 337 | [32b-32r-27i-Zoe](#cpu-9) / 1024 / register / ports | 8 / shared / iterative32 | 158,635 | 86,908 |
| 338 | [32b-32r-26i-Vera](#cpu-33) / 1024 / register / ports | 1 / dedicated / iterative32 | 158,656 | 545,743 |
| 339 | [32b-32r-27i-Zoe](#cpu-9) / 1024 / register / ports | 32 / dedicated / iterative32 | 158,679 | 50,053 |
| 340 | [32b-32r-27i-Zoe](#cpu-9) / 1024 / register / ports | 1 / shared / iterative32 | 158,732 | 430,888 |
| 341 | [32b-32r-25i-Virginia](#cpu-3) / 1024 / register / mmio | 8 / dedicated / iterative32 | 159,355 | 78,412 |
| 342 | [32b-32r-25i-Virginia](#cpu-3) / 1024 / register / mmio | 1 / dedicated / iterative32 | 159,452 | 347,184 |
| 343 | [32b-32r-27i-Zoe](#cpu-9) / 1024 / register / ports | 8 / dedicated / iterative32 | 159,775 | 80,164 |
| 344 | [32b-32r-27i-Zoe](#cpu-9) / 1024 / register / ports | 1 / dedicated / iterative32 | 159,872 | 361,200 |
| 345 | [32b-32r-25i-Valeria-Elena](#cpu-39) / 1024 / direct / mmio | 32 / shared / iterative32 | 160,152 | 68,486 |
| 346 | [32b-32r-27i-Vera-Elena](#cpu-42) / 1024 / direct / ports | 32 / shared / iterative32 | 160,572 | 68,924 |
| 347 | [32b-32r-25i-Valeria-Elena](#cpu-39) / 1024 / direct / mmio | 8 / shared / iterative32 | 161,251 | 117,851 |
| 348 | [32b-32r-25i-Valeria-Elena](#cpu-39) / 1024 / direct / mmio | 32 / dedicated / iterative32 | 161,295 | 68,486 |
| 349 | [32b-32r-25i-Valeria-Elena](#cpu-39) / 1024 / direct / mmio | 1 / shared / iterative32 | 161,348 | 578,591 |
| 350 | [32b-32r-26i-Virginia-Elena](#cpu-15) / 1024 / direct / mmio | 32 / shared / iterative32 | 161,364 | 50,382 |
| 351 | [32b-28r-29i-Valeria-Clara](#cpu-28) / 1024 / retained / mmio | 8 / shared / combinational | 161,564 | 112,189 |
| 352 | [32b-28r-29i-Valeria-Clara](#cpu-28) / 1024 / retained / mmio | 32 / shared / combinational | 161,605 | 66,538 |
| 353 | [32b-28r-29i-Valeria-Clara](#cpu-28) / 1024 / retained / mmio | 1 / shared / combinational | 161,661 | 538,265 |
| 354 | [32b-32r-27i-Vera-Elena](#cpu-42) / 1024 / direct / ports | 8 / shared / iterative32 | 161,671 | 118,946 |
| 355 | [32b-32r-27i-Vera-Elena](#cpu-42) / 1024 / direct / ports | 32 / dedicated / iterative32 | 161,715 | 68,924 |
| 356 | [32b-32r-27i-Vera-Elena](#cpu-42) / 1024 / direct / ports | 1 / shared / iterative32 | 161,768 | 585,818 |
| 357 | [32b-32r-28i-Zoe-Elena](#cpu-18) / 1024 / direct / ports | 32 / shared / iterative32 | 161,784 | 50,820 |
| 358 | [32b-30r-29i-Valeria-Clara](#cpu-29) / 1024 / retained / mmio | 8 / shared / combinational | 161,808 | 112,189 |
| 359 | [32b-30r-29i-Valeria-Clara](#cpu-29) / 1024 / retained / mmio | 32 / shared / combinational | 161,867 | 66,538 |
| 360 | [32b-30r-29i-Valeria-Clara](#cpu-29) / 1024 / retained / mmio | 1 / shared / combinational | 161,905 | 538,265 |
| 361 | [32b-28r-31i-Vera-Clara](#cpu-34) / 1024 / retained / ports | 8 / shared / combinational | 162,198 | 113,284 |
| 362 | [32b-28r-31i-Vera-Clara](#cpu-34) / 1024 / retained / ports | 32 / shared / combinational | 162,221 | 66,976 |
| 363 | [32b-28r-31i-Vera-Clara](#cpu-34) / 1024 / retained / ports | 1 / shared / combinational | 162,295 | 545,492 |
| 364 | [32b-32r-25i-Valeria-Elena](#cpu-39) / 1024 / direct / mmio | 8 / dedicated / iterative32 | 162,391 | 108,245 |
| 365 | [32b-30r-31i-Vera-Clara](#cpu-35) / 1024 / retained / ports | 8 / shared / combinational | 162,457 | 113,284 |
| 366 | [32b-32r-25i-Valeria-Elena](#cpu-39) / 1024 / direct / mmio | 1 / dedicated / iterative32 | 162,488 | 479,329 |
| 367 | [32b-30r-31i-Vera-Clara](#cpu-35) / 1024 / retained / ports | 32 / shared / combinational | 162,501 | 66,976 |
| 368 | [32b-32r-26i-Virginia-Elena](#cpu-15) / 1024 / direct / mmio | 32 / dedicated / iterative32 | 162,507 | 50,382 |
| 369 | [32b-30r-31i-Vera-Clara](#cpu-35) / 1024 / retained / ports | 1 / shared / combinational | 162,554 | 545,492 |
| 370 | [32b-28r-29i-Valeria-Clara](#cpu-28) / 1024 / retained / mmio | 8 / dedicated / combinational | 162,701 | 106,798 |
| 371 | [32b-28r-29i-Valeria-Clara](#cpu-28) / 1024 / retained / mmio | 32 / dedicated / combinational | 162,748 | 66,538 |
| 372 | [32b-28r-30i-Virginia-Clara](#cpu-4) / 1024 / retained / mmio | 8 / shared / combinational | 162,752 | 77,978 |
| 373 | [32b-28r-29i-Valeria-Clara](#cpu-28) / 1024 / retained / mmio | 1 / dedicated / combinational | 162,798 | 482,558 |
| 374 | [32b-32r-27i-Vera-Elena](#cpu-42) / 1024 / direct / ports | 8 / dedicated / iterative32 | 162,811 | 109,997 |
| 375 | [32b-28r-30i-Virginia-Clara](#cpu-4) / 1024 / retained / mmio | 1 / shared / combinational | 162,849 | 353,722 |
| 376 | [32b-32r-27i-Vera-Elena](#cpu-42) / 1024 / direct / ports | 1 / dedicated / iterative32 | 162,908 | 493,345 |
| 377 | [32b-32r-28i-Zoe-Elena](#cpu-18) / 1024 / direct / ports | 32 / dedicated / iterative32 | 162,927 | 50,820 |
| 378 | [32b-30r-29i-Valeria-Clara](#cpu-29) / 1024 / retained / mmio | 8 / dedicated / combinational | 162,948 | 106,798 |
| 379 | [32b-30r-29i-Valeria-Clara](#cpu-29) / 1024 / retained / mmio | 32 / dedicated / combinational | 163,010 | 66,538 |
| 380 | [32b-30r-30i-Virginia-Clara](#cpu-5) / 1024 / retained / mmio | 8 / shared / combinational | 163,014 | 77,978 |
| 381 | [32b-30r-29i-Valeria-Clara](#cpu-29) / 1024 / retained / mmio | 1 / dedicated / combinational | 163,045 | 482,558 |
| 382 | [32b-30r-30i-Virginia-Clara](#cpu-5) / 1024 / retained / mmio | 1 / shared / combinational | 163,111 | 353,722 |
| 383 | [32b-28r-31i-Vera-Clara](#cpu-34) / 1024 / retained / ports | 8 / dedicated / combinational | 163,338 | 108,550 |
| 384 | [32b-28r-31i-Vera-Clara](#cpu-34) / 1024 / retained / ports | 32 / dedicated / combinational | 163,364 | 66,976 |
| 385 | [32b-28r-32i-Zoe-Clara](#cpu-10) / 1024 / retained / ports | 8 / shared / combinational | 163,389 | 79,073 |
| 386 | [32b-28r-31i-Vera-Clara](#cpu-34) / 1024 / retained / ports | 1 / dedicated / combinational | 163,435 | 496,574 |
| 387 | [32b-28r-32i-Zoe-Clara](#cpu-10) / 1024 / retained / ports | 1 / shared / combinational | 163,486 | 360,949 |
| 388 | [32b-30r-31i-Vera-Clara](#cpu-35) / 1024 / retained / ports | 8 / dedicated / combinational | 163,597 | 108,550 |
| 389 | [32b-30r-32i-Zoe-Clara](#cpu-11) / 1024 / retained / ports | 8 / shared / combinational | 163,609 | 79,073 |
| 390 | [32b-30r-31i-Vera-Clara](#cpu-35) / 1024 / retained / ports | 32 / dedicated / combinational | 163,644 | 66,976 |
| 391 | [32b-30r-31i-Vera-Clara](#cpu-35) / 1024 / retained / ports | 1 / dedicated / combinational | 163,694 | 496,574 |
| 392 | [32b-30r-32i-Zoe-Clara](#cpu-11) / 1024 / retained / ports | 1 / shared / combinational | 163,706 | 360,949 |
| 393 | [32b-28r-30i-Virginia-Clara](#cpu-4) / 1024 / retained / mmio | 8 / dedicated / combinational | 163,892 | 72,587 |
| 394 | [32b-28r-30i-Virginia-Clara](#cpu-4) / 1024 / retained / mmio | 1 / dedicated / combinational | 163,989 | 298,015 |
| 395 | [32b-30r-30i-Virginia-Clara](#cpu-5) / 1024 / retained / mmio | 8 / dedicated / combinational | 164,154 | 72,587 |
| 396 | [32b-30r-30i-Virginia-Clara](#cpu-5) / 1024 / retained / mmio | 1 / dedicated / combinational | 164,251 | 298,015 |
| 397 | [32b-30r-30i-Virginia-Lucia](#cpu-20) / 1024 / address / mmio | 32 / shared / combinational | 164,282 | 49,675 |
| 398 | [32b-28r-32i-Zoe-Clara](#cpu-10) / 1024 / retained / ports | 8 / dedicated / combinational | 164,529 | 74,339 |
| 399 | [32b-28r-32i-Zoe-Clara](#cpu-10) / 1024 / retained / ports | 1 / dedicated / combinational | 164,626 | 312,031 |
| 400 | [32b-30r-32i-Zoe-Lucia](#cpu-23) / 1024 / address / ports | 32 / shared / combinational | 164,704 | 50,113 |
| 401 | [32b-30r-32i-Zoe-Clara](#cpu-11) / 1024 / retained / ports | 8 / dedicated / combinational | 164,749 | 74,339 |
| 402 | [32b-30r-32i-Zoe-Clara](#cpu-11) / 1024 / retained / ports | 1 / dedicated / combinational | 164,846 | 312,031 |
| 403 | [32b-32r-29i-Valeria-Lucia](#cpu-45) / 1024 / address / mmio | 8 / shared / iterative32 | 164,990 | 114,639 |
| 404 | [32b-32r-29i-Valeria-Lucia](#cpu-45) / 1024 / address / mmio | 1 / shared / iterative32 | 165,087 | 540,715 |
| 405 | [32b-30r-30i-Virginia-Lucia](#cpu-20) / 1024 / address / mmio | 32 / dedicated / combinational | 165,263 | 49,675 |
| 406 | [32b-32r-31i-Vera-Lucia](#cpu-48) / 1024 / address / ports | 8 / shared / iterative32 | 165,424 | 115,734 |
| 407 | [32b-32r-31i-Vera-Lucia](#cpu-48) / 1024 / address / ports | 1 / shared / iterative32 | 165,521 | 547,942 |
| 408 | [32b-28r-30i-Virginia-Lucia](#cpu-19) / 1024 / address / mmio | 8 / dedicated / combinational | 165,548 | 73,828 |
| 409 | [32b-28r-30i-Virginia-Lucia](#cpu-19) / 1024 / address / mmio | 1 / dedicated / combinational | 165,645 | 299,256 |
| 410 | [32b-32r-29i-Valeria-Lucia](#cpu-45) / 1024 / address / mmio | 32 / shared / iterative32 | 165,705 | 68,988 |
| 411 | [32b-30r-30i-Virginia-Lucia](#cpu-20) / 1024 / address / mmio | 8 / dedicated / combinational | 165,810 | 73,828 |
| 412 | [32b-30r-30i-Virginia-Lucia](#cpu-20) / 1024 / address / mmio | 1 / dedicated / combinational | 165,907 | 299,256 |
| 413 | [32b-28r-32i-Zoe-Lucia](#cpu-22) / 1024 / address / ports | 32 / dedicated / combinational | 165,959 | 50,113 |
| 414 | [32b-28r-32i-Zoe-Lucia](#cpu-22) / 1024 / address / ports | 8 / dedicated / combinational | 165,976 | 75,580 |
| 415 | [32b-28r-32i-Zoe-Lucia](#cpu-22) / 1024 / address / ports | 1 / dedicated / combinational | 166,073 | 313,272 |
| 416 | [32b-32r-29i-Valeria-Lucia](#cpu-45) / 1024 / address / mmio | 8 / dedicated / iterative32 | 166,130 | 109,248 |
| 417 | [32b-28r-30i-Virginia-Lucia](#cpu-19) / 1024 / address / mmio | 32 / dedicated / combinational | 166,170 | 49,675 |
| 418 | [32b-32r-30i-Virginia-Lucia](#cpu-21) / 1024 / address / mmio | 8 / shared / iterative32 | 166,187 | 80,428 |
| 419 | [32b-30r-32i-Zoe-Lucia](#cpu-23) / 1024 / address / ports | 8 / dedicated / combinational | 166,211 | 75,580 |
| 420 | [32b-32r-29i-Valeria-Lucia](#cpu-45) / 1024 / address / mmio | 1 / dedicated / iterative32 | 166,227 | 485,008 |
| 421 | [32b-32r-30i-Virginia-Lucia](#cpu-21) / 1024 / address / mmio | 1 / shared / iterative32 | 166,284 | 356,172 |
| 422 | [32b-30r-32i-Zoe-Lucia](#cpu-23) / 1024 / address / ports | 1 / dedicated / combinational | 166,308 | 313,272 |
| 423 | [32b-30r-32i-Zoe-Lucia](#cpu-23) / 1024 / address / ports | 32 / dedicated / combinational | 166,560 | 50,113 |
| 424 | [32b-32r-31i-Vera-Lucia](#cpu-48) / 1024 / address / ports | 8 / dedicated / iterative32 | 166,564 | 111,000 |
| 425 | [32b-32r-32i-Zoe-Lucia](#cpu-24) / 1024 / address / ports | 8 / shared / iterative32 | 166,621 | 81,523 |
| 426 | [32b-32r-31i-Vera-Lucia](#cpu-48) / 1024 / address / ports | 1 / dedicated / iterative32 | 166,661 | 499,024 |
| 427 | [32b-28r-30i-Virginia-Lucia](#cpu-19) / 1024 / address / mmio | 32 / shared / combinational | 166,689 | 49,675 |
| 428 | [32b-32r-32i-Zoe-Lucia](#cpu-24) / 1024 / address / ports | 1 / shared / iterative32 | 166,718 | 363,399 |
| 429 | [32b-32r-29i-Valeria-Lucia](#cpu-45) / 1024 / address / mmio | 32 / dedicated / iterative32 | 166,848 | 68,988 |
| 430 | [32b-32r-31i-Vera-Lucia](#cpu-48) / 1024 / address / ports | 32 / dedicated / iterative32 | 167,261 | 69,426 |
| 431 | [32b-32r-30i-Virginia-Lucia](#cpu-21) / 1024 / address / mmio | 8 / dedicated / iterative32 | 167,327 | 75,037 |
| 432 | [32b-32r-30i-Virginia-Lucia](#cpu-21) / 1024 / address / mmio | 1 / dedicated / iterative32 | 167,424 | 300,465 |
| 433 | [32b-32r-31i-Vera-Lucia](#cpu-48) / 1024 / address / ports | 32 / shared / iterative32 | 167,686 | 69,426 |
| 434 | [32b-28r-32i-Zoe-Lucia](#cpu-22) / 1024 / address / ports | 32 / shared / combinational | 167,689 | 50,113 |
| 435 | [32b-32r-32i-Zoe-Lucia](#cpu-24) / 1024 / address / ports | 8 / dedicated / iterative32 | 167,779 | 76,789 |
| 436 | [32b-32r-32i-Zoe-Lucia](#cpu-24) / 1024 / address / ports | 1 / dedicated / iterative32 | 167,876 | 314,481 |
| 437 | [32b-32r-26i-Virginia-Elena](#cpu-15) / 1024 / direct / mmio | 8 / shared / iterative32 | 170,905 | 83,640 |
| 438 | [32b-32r-26i-Virginia-Elena](#cpu-15) / 1024 / direct / mmio | 1 / shared / iterative32 | 171,002 | 394,048 |
| 439 | [32b-32r-28i-Zoe-Elena](#cpu-18) / 1024 / direct / ports | 8 / shared / iterative32 | 171,325 | 84,735 |
| 440 | [32b-32r-28i-Zoe-Elena](#cpu-18) / 1024 / direct / ports | 1 / shared / iterative32 | 171,422 | 401,275 |
| 441 | [32b-32r-26i-Virginia-Elena](#cpu-15) / 1024 / direct / mmio | 8 / dedicated / iterative32 | 172,045 | 74,034 |
| 442 | [32b-32r-26i-Virginia-Elena](#cpu-15) / 1024 / direct / mmio | 1 / dedicated / iterative32 | 172,142 | 294,786 |
| 443 | [32b-32r-28i-Zoe-Elena](#cpu-18) / 1024 / direct / ports | 8 / dedicated / iterative32 | 172,465 | 75,786 |
| 444 | [32b-32r-28i-Zoe-Elena](#cpu-18) / 1024 / direct / ports | 1 / dedicated / iterative32 | 172,562 | 308,802 |
| 445 | [32b-28r-30i-Virginia-Clara](#cpu-4) / 1024 / retained / mmio | 32 / dedicated / combinational | 174,067 | 48,434 |
| 446 | [32b-28r-30i-Virginia-Clara](#cpu-4) / 1024 / retained / mmio | 32 / shared / combinational | 174,260 | 48,434 |
| 447 | [32b-30r-30i-Virginia-Clara](#cpu-5) / 1024 / retained / mmio | 32 / dedicated / combinational | 174,329 | 48,434 |
| 448 | [32b-30r-30i-Virginia-Clara](#cpu-5) / 1024 / retained / mmio | 32 / shared / combinational | 174,522 | 48,434 |
| 449 | [32b-28r-32i-Zoe-Clara](#cpu-10) / 1024 / retained / ports | 32 / dedicated / combinational | 174,680 | 48,872 |
| 450 | [32b-28r-32i-Zoe-Clara](#cpu-10) / 1024 / retained / ports | 32 / shared / combinational | 174,870 | 48,872 |
| 451 | [32b-30r-32i-Zoe-Clara](#cpu-11) / 1024 / retained / ports | 32 / dedicated / combinational | 174,960 | 48,872 |
| 452 | [32b-30r-32i-Zoe-Clara](#cpu-11) / 1024 / retained / ports | 32 / shared / combinational | 175,153 | 48,872 |
| 453 | [32b-32r-29i-Valeria-Clara](#cpu-30) / 1024 / retained / mmio | 8 / shared / iterative32 | 175,233 | 113,398 |
| 454 | [32b-32r-29i-Valeria-Clara](#cpu-30) / 1024 / retained / mmio | 1 / shared / iterative32 | 175,330 | 539,474 |
| 455 | [32b-32r-31i-Vera-Clara](#cpu-36) / 1024 / retained / ports | 8 / shared / iterative32 | 175,867 | 114,493 |
| 456 | [32b-32r-31i-Vera-Clara](#cpu-36) / 1024 / retained / ports | 1 / shared / iterative32 | 175,964 | 546,701 |
| 457 | [32b-32r-31i-Vera-Clara](#cpu-36) / 1024 / retained / ports | 32 / shared / iterative32 | 176,248 | 68,185 |
| 458 | [32b-32r-29i-Valeria-Clara](#cpu-30) / 1024 / retained / mmio | 32 / shared / iterative32 | 176,280 | 67,747 |
| 459 | [32b-32r-29i-Valeria-Clara](#cpu-30) / 1024 / retained / mmio | 8 / dedicated / iterative32 | 176,373 | 108,007 |
| 460 | [32b-32r-30i-Virginia-Clara](#cpu-6) / 1024 / retained / mmio | 8 / shared / iterative32 | 176,430 | 79,187 |
| 461 | [32b-32r-30i-Virginia-Clara](#cpu-6) / 1024 / retained / mmio | 1 / shared / iterative32 | 176,527 | 354,931 |
| 462 | [32b-32r-30i-Virginia-Lucia](#cpu-21) / 1024 / address / mmio | 32 / shared / iterative32 | 176,991 | 50,884 |
| 463 | [32b-32r-31i-Vera-Clara](#cpu-36) / 1024 / retained / ports | 8 / dedicated / iterative32 | 177,007 | 109,759 |
| 464 | [32b-32r-32i-Zoe-Clara](#cpu-12) / 1024 / retained / ports | 8 / shared / iterative32 | 177,073 | 80,282 |
| 465 | [32b-32r-32i-Zoe-Clara](#cpu-12) / 1024 / retained / ports | 1 / shared / iterative32 | 177,170 | 362,158 |
| 466 | [32b-32r-31i-Vera-Clara](#cpu-36) / 1024 / retained / ports | 32 / dedicated / iterative32 | 177,235 | 68,185 |
| 467 | [32b-32r-29i-Valeria-Clara](#cpu-30) / 1024 / retained / mmio | 32 / dedicated / iterative32 | 177,423 | 67,747 |
| 468 | [32b-32r-30i-Virginia-Clara](#cpu-6) / 1024 / retained / mmio | 8 / dedicated / iterative32 | 177,570 | 73,796 |
| 469 | [32b-32r-29i-Valeria-Clara](#cpu-30) / 1024 / retained / mmio | 1 / dedicated / iterative32 | 177,756 | 483,767 |
| 470 | [32b-32r-32i-Zoe-Clara](#cpu-12) / 1024 / retained / ports | 8 / dedicated / iterative32 | 178,222 | 75,548 |
| 471 | [32b-32r-31i-Vera-Clara](#cpu-36) / 1024 / retained / ports | 1 / dedicated / iterative32 | 179,008 | 497,783 |
| 472 | [32b-32r-32i-Zoe-Lucia](#cpu-24) / 1024 / address / ports | 32 / shared / iterative32 | 179,444 | 51,322 |
| 473 | [32b-32r-30i-Virginia-Lucia](#cpu-21) / 1024 / address / mmio | 32 / dedicated / iterative32 | 179,470 | 50,884 |
| 474 | [32b-32r-32i-Zoe-Lucia](#cpu-24) / 1024 / address / ports | 32 / dedicated / iterative32 | 179,901 | 51,322 |
| 475 | [32b-32r-30i-Virginia-Clara](#cpu-6) / 1024 / retained / mmio | 32 / shared / iterative32 | 187,564 | 49,643 |
| 476 | [32b-32r-32i-Zoe-Clara](#cpu-12) / 1024 / retained / ports | 32 / shared / iterative32 | 187,595 | 50,081 |
| 477 | [32b-32r-30i-Virginia-Clara](#cpu-6) / 1024 / retained / mmio | 1 / dedicated / iterative32 | 189,264 | 299,224 |
| 478 | [32b-32r-32i-Zoe-Clara](#cpu-12) / 1024 / retained / ports | 32 / dedicated / iterative32 | 189,729 | 50,081 |
| 479 | [32b-32r-30i-Virginia-Clara](#cpu-6) / 1024 / retained / mmio | 32 / dedicated / iterative32 | 189,901 | 49,643 |
| 480 | [32b-32r-32i-Zoe-Clara](#cpu-12) / 1024 / retained / ports | 1 / dedicated / iterative32 | 190,360 | 313,240 |
| 481 | [32b-32r-24i-Valeria](#cpu-27) / 1024 / register / mmio | 32 / shared / combinational | 190,512 | 66,510 |
| 482 | [32b-32r-26i-Vera](#cpu-33) / 1024 / register / ports | 32 / shared / combinational | 190,926 | 66,948 |
| 483 | [32b-32r-24i-Valeria](#cpu-27) / 1024 / register / mmio | 32 / dedicated / combinational | 191,655 | 66,510 |
| 484 | [32b-32r-25i-Virginia](#cpu-3) / 1024 / register / mmio | 32 / shared / combinational | 191,715 | 48,406 |
| 485 | [32b-32r-26i-Vera](#cpu-33) / 1024 / register / ports | 32 / dedicated / combinational | 192,069 | 66,948 |
| 486 | [32b-32r-27i-Zoe](#cpu-9) / 1024 / register / ports | 32 / shared / combinational | 192,138 | 48,844 |
| 487 | [32b-32r-24i-Valeria](#cpu-27) / 1024 / register / mmio | 8 / shared / combinational | 192,232 | 118,815 |
| 488 | [32b-32r-24i-Valeria](#cpu-27) / 1024 / register / mmio | 1 / shared / combinational | 192,329 | 606,995 |
| 489 | [32b-32r-26i-Vera](#cpu-33) / 1024 / register / ports | 8 / shared / combinational | 192,649 | 119,910 |
| 490 | [32b-32r-26i-Vera](#cpu-33) / 1024 / register / ports | 1 / shared / combinational | 192,746 | 614,222 |
| 491 | [32b-32r-25i-Virginia](#cpu-3) / 1024 / register / mmio | 32 / dedicated / combinational | 192,858 | 48,406 |
| 492 | [32b-32r-27i-Zoe](#cpu-9) / 1024 / register / ports | 32 / dedicated / combinational | 193,281 | 48,844 |
| 493 | [32b-32r-24i-Valeria](#cpu-27) / 1024 / register / mmio | 8 / dedicated / combinational | 193,372 | 111,414 |
| 494 | [32b-32r-25i-Virginia](#cpu-3) / 1024 / register / mmio | 8 / shared / combinational | 193,429 | 84,604 |
| 495 | [32b-32r-24i-Valeria](#cpu-27) / 1024 / register / mmio | 1 / dedicated / combinational | 193,469 | 530,518 |
| 496 | [32b-32r-25i-Virginia](#cpu-3) / 1024 / register / mmio | 1 / shared / combinational | 193,526 | 422,452 |
| 497 | [32b-32r-26i-Vera](#cpu-33) / 1024 / register / ports | 8 / dedicated / combinational | 193,789 | 113,166 |
| 498 | [32b-32r-27i-Zoe](#cpu-9) / 1024 / register / ports | 8 / shared / combinational | 193,861 | 85,699 |
| 499 | [32b-32r-26i-Vera](#cpu-33) / 1024 / register / ports | 1 / dedicated / combinational | 193,886 | 544,534 |
| 500 | [32b-32r-27i-Zoe](#cpu-9) / 1024 / register / ports | 1 / shared / combinational | 193,958 | 429,679 |
| 501 | [32b-32r-25i-Virginia](#cpu-3) / 1024 / register / mmio | 8 / dedicated / combinational | 194,569 | 77,203 |
| 502 | [32b-32r-25i-Virginia](#cpu-3) / 1024 / register / mmio | 1 / dedicated / combinational | 194,666 | 345,975 |
| 503 | [32b-32r-25i-Valeria-Elena](#cpu-39) / 1024 / direct / mmio | 32 / shared / combinational | 194,893 | 67,277 |
| 504 | [32b-32r-27i-Zoe](#cpu-9) / 1024 / register / ports | 8 / dedicated / combinational | 195,001 | 78,955 |
| 505 | [32b-32r-27i-Zoe](#cpu-9) / 1024 / register / ports | 1 / dedicated / combinational | 195,098 | 359,991 |
| 506 | [32b-32r-27i-Vera-Elena](#cpu-42) / 1024 / direct / ports | 32 / shared / combinational | 195,304 | 67,715 |
| 507 | [32b-32r-25i-Valeria-Elena](#cpu-39) / 1024 / direct / mmio | 32 / dedicated / combinational | 196,036 | 67,277 |
| 508 | [32b-32r-27i-Vera-Elena](#cpu-42) / 1024 / direct / ports | 32 / dedicated / combinational | 196,447 | 67,715 |
| 509 | [32b-32r-25i-Valeria-Elena](#cpu-39) / 1024 / direct / mmio | 8 / shared / combinational | 196,481 | 116,642 |
| 510 | [32b-32r-25i-Valeria-Elena](#cpu-39) / 1024 / direct / mmio | 1 / shared / combinational | 196,578 | 577,382 |
| 511 | [32b-32r-27i-Vera-Elena](#cpu-42) / 1024 / direct / ports | 8 / shared / combinational | 196,901 | 117,737 |
| 512 | [32b-32r-27i-Vera-Elena](#cpu-42) / 1024 / direct / ports | 1 / shared / combinational | 196,998 | 584,609 |
| 513 | [32b-32r-25i-Valeria-Elena](#cpu-39) / 1024 / direct / mmio | 8 / dedicated / combinational | 197,621 | 107,036 |
| 514 | [32b-32r-26i-Virginia-Elena](#cpu-15) / 1024 / direct / mmio | 8 / shared / combinational | 197,684 | 82,431 |
| 515 | [32b-32r-25i-Valeria-Elena](#cpu-39) / 1024 / direct / mmio | 1 / dedicated / combinational | 197,718 | 478,120 |
| 516 | [32b-32r-26i-Virginia-Elena](#cpu-15) / 1024 / direct / mmio | 1 / shared / combinational | 197,781 | 392,839 |
| 517 | [32b-32r-27i-Vera-Elena](#cpu-42) / 1024 / direct / ports | 8 / dedicated / combinational | 198,041 | 108,788 |
| 518 | [32b-32r-28i-Zoe-Elena](#cpu-18) / 1024 / direct / ports | 8 / shared / combinational | 198,113 | 83,526 |
| 519 | [32b-32r-27i-Vera-Elena](#cpu-42) / 1024 / direct / ports | 1 / dedicated / combinational | 198,138 | 492,136 |
| 520 | [32b-32r-28i-Zoe-Elena](#cpu-18) / 1024 / direct / ports | 1 / shared / combinational | 198,210 | 400,066 |
| 521 | [32b-32r-26i-Virginia-Elena](#cpu-15) / 1024 / direct / mmio | 8 / dedicated / combinational | 198,824 | 72,825 |
| 522 | [32b-32r-26i-Virginia-Elena](#cpu-15) / 1024 / direct / mmio | 1 / dedicated / combinational | 198,921 | 293,577 |
| 523 | [32b-32r-28i-Zoe-Elena](#cpu-18) / 1024 / direct / ports | 8 / dedicated / combinational | 199,253 | 74,577 |
| 524 | [32b-32r-28i-Zoe-Elena](#cpu-18) / 1024 / direct / ports | 1 / dedicated / combinational | 199,350 | 307,593 |
| 525 | [32b-32r-29i-Valeria-Lucia](#cpu-45) / 1024 / address / mmio | 8 / shared / combinational | 200,240 | 113,430 |
| 526 | [32b-32r-29i-Valeria-Lucia](#cpu-45) / 1024 / address / mmio | 1 / shared / combinational | 200,337 | 539,506 |
| 527 | [32b-32r-31i-Vera-Lucia](#cpu-48) / 1024 / address / ports | 8 / shared / combinational | 200,641 | 114,525 |
| 528 | [32b-32r-31i-Vera-Lucia](#cpu-48) / 1024 / address / ports | 1 / shared / combinational | 200,738 | 546,733 |
| 529 | [32b-32r-29i-Valeria-Lucia](#cpu-45) / 1024 / address / mmio | 32 / shared / combinational | 200,995 | 67,779 |
| 530 | [32b-32r-30i-Virginia-Lucia](#cpu-21) / 1024 / address / mmio | 8 / shared / combinational | 201,446 | 79,219 |
| 531 | [32b-32r-29i-Valeria-Lucia](#cpu-45) / 1024 / address / mmio | 32 / dedicated / combinational | 201,449 | 67,779 |
| 532 | [32b-32r-30i-Virginia-Lucia](#cpu-21) / 1024 / address / mmio | 1 / shared / combinational | 201,543 | 354,963 |
| 533 | [32b-32r-32i-Zoe-Lucia](#cpu-24) / 1024 / address / ports | 8 / shared / combinational | 201,847 | 80,314 |
| 534 | [32b-32r-31i-Vera-Lucia](#cpu-48) / 1024 / address / ports | 32 / dedicated / combinational | 201,867 | 68,217 |
| 535 | [32b-32r-32i-Zoe-Lucia](#cpu-24) / 1024 / address / ports | 1 / shared / combinational | 201,944 | 362,190 |
| 536 | [32b-32r-31i-Vera-Lucia](#cpu-48) / 1024 / address / ports | 32 / shared / combinational | 202,517 | 68,217 |
| 537 | [32b-32r-29i-Valeria-Lucia](#cpu-45) / 1024 / address / mmio | 1 / dedicated / combinational | 203,273 | 483,799 |
| 538 | [32b-32r-31i-Vera-Lucia](#cpu-48) / 1024 / address / ports | 1 / dedicated / combinational | 203,674 | 497,815 |
| 539 | [32b-32r-26i-Virginia-Elena](#cpu-15) / 1024 / direct / mmio | 32 / shared / combinational | 204,337 | 49,173 |
| 540 | [32b-32r-28i-Zoe-Elena](#cpu-18) / 1024 / direct / ports | 32 / shared / combinational | 204,757 | 49,611 |
| 541 | [32b-32r-31i-Vera-Lucia](#cpu-48) / 1024 / address / ports | 8 / dedicated / combinational | 205,339 | 109,791 |
| 542 | [32b-32r-26i-Virginia-Elena](#cpu-15) / 1024 / direct / mmio | 32 / dedicated / combinational | 205,480 | 49,173 |
| 543 | [32b-32r-29i-Valeria-Lucia](#cpu-45) / 1024 / address / mmio | 8 / dedicated / combinational | 205,773 | 108,039 |
| 544 | [32b-32r-28i-Zoe-Elena](#cpu-18) / 1024 / direct / ports | 32 / dedicated / combinational | 205,900 | 49,611 |
| 545 | [32b-32r-29i-Valeria-Clara](#cpu-30) / 1024 / retained / mmio | 8 / shared / combinational | 210,487 | 112,189 |
| 546 | [32b-32r-29i-Valeria-Clara](#cpu-30) / 1024 / retained / mmio | 1 / shared / combinational | 210,584 | 538,265 |
| 547 | [32b-32r-31i-Vera-Clara](#cpu-36) / 1024 / retained / ports | 8 / shared / combinational | 211,097 | 113,284 |
| 548 | [32b-32r-31i-Vera-Clara](#cpu-36) / 1024 / retained / ports | 32 / shared / combinational | 211,180 | 66,976 |
| 549 | [32b-32r-31i-Vera-Clara](#cpu-36) / 1024 / retained / ports | 1 / shared / combinational | 211,194 | 545,492 |
| 550 | [32b-32r-29i-Valeria-Clara](#cpu-30) / 1024 / retained / mmio | 8 / dedicated / combinational | 211,627 | 106,798 |
| 551 | [32b-32r-29i-Valeria-Clara](#cpu-30) / 1024 / retained / mmio | 32 / dedicated / combinational | 211,689 | 66,538 |
| 552 | [32b-32r-30i-Virginia-Clara](#cpu-6) / 1024 / retained / mmio | 8 / shared / combinational | 211,693 | 77,978 |
| 553 | [32b-32r-29i-Valeria-Clara](#cpu-30) / 1024 / retained / mmio | 1 / dedicated / combinational | 211,724 | 482,558 |
| 554 | [32b-32r-30i-Virginia-Clara](#cpu-6) / 1024 / retained / mmio | 1 / shared / combinational | 211,790 | 353,722 |
| 555 | [32b-32r-29i-Valeria-Clara](#cpu-30) / 1024 / retained / mmio | 32 / shared / combinational | 211,877 | 66,538 |
| 556 | [32b-32r-31i-Vera-Clara](#cpu-36) / 1024 / retained / ports | 8 / dedicated / combinational | 212,237 | 108,550 |
| 557 | [32b-32r-32i-Zoe-Clara](#cpu-12) / 1024 / retained / ports | 8 / shared / combinational | 212,288 | 79,073 |
| 558 | [32b-32r-31i-Vera-Clara](#cpu-36) / 1024 / retained / ports | 1 / dedicated / combinational | 212,334 | 496,574 |
| 559 | [32b-32r-32i-Zoe-Clara](#cpu-12) / 1024 / retained / ports | 1 / shared / combinational | 212,385 | 360,949 |
| 560 | [32b-32r-30i-Virginia-Lucia](#cpu-21) / 1024 / address / mmio | 32 / dedicated / combinational | 212,744 | 49,675 |
| 561 | [32b-32r-30i-Virginia-Clara](#cpu-6) / 1024 / retained / mmio | 8 / dedicated / combinational | 212,848 | 72,587 |
| 562 | [32b-32r-30i-Virginia-Clara](#cpu-6) / 1024 / retained / mmio | 1 / dedicated / combinational | 212,945 | 298,015 |
| 563 | [32b-32r-31i-Vera-Clara](#cpu-36) / 1024 / retained / ports | 32 / dedicated / combinational | 213,074 | 66,976 |
| 564 | [32b-32r-32i-Zoe-Lucia](#cpu-24) / 1024 / address / ports | 32 / dedicated / combinational | 213,189 | 50,113 |
| 565 | [32b-32r-32i-Zoe-Clara](#cpu-12) / 1024 / retained / ports | 8 / dedicated / combinational | 213,428 | 74,339 |
| 566 | [32b-32r-32i-Zoe-Lucia](#cpu-24) / 1024 / address / ports | 8 / dedicated / combinational | 213,523 | 75,580 |
| 567 | [32b-32r-32i-Zoe-Clara](#cpu-12) / 1024 / retained / ports | 1 / dedicated / combinational | 213,525 | 312,031 |
| 568 | [32b-32r-30i-Virginia-Lucia](#cpu-21) / 1024 / address / mmio | 8 / dedicated / combinational | 213,817 | 73,828 |
| 569 | [32b-32r-30i-Virginia-Lucia](#cpu-21) / 1024 / address / mmio | 32 / shared / combinational | 214,587 | 49,675 |
| 570 | [32b-32r-32i-Zoe-Lucia](#cpu-24) / 1024 / address / ports | 32 / shared / combinational | 214,604 | 50,113 |
| 571 | [32b-32r-32i-Zoe-Lucia](#cpu-24) / 1024 / address / ports | 1 / dedicated / combinational | 216,520 | 313,272 |
| 572 | [32b-32r-30i-Virginia-Lucia](#cpu-21) / 1024 / address / mmio | 1 / dedicated / combinational | 216,854 | 299,256 |
| 573 | [32b-32r-32i-Zoe-Clara](#cpu-12) / 1024 / retained / ports | 32 / dedicated / combinational | 219,359 | 48,872 |
| 574 | [32b-32r-30i-Virginia-Clara](#cpu-6) / 1024 / retained / mmio | 32 / dedicated / combinational | 222,984 | 48,434 |
| 575 | [32b-32r-32i-Zoe-Clara](#cpu-12) / 1024 / retained / ports | 32 / shared / combinational | 223,711 | 48,872 |
| 576 | [32b-32r-30i-Virginia-Clara](#cpu-6) / 1024 / retained / mmio | 32 / shared / combinational | 225,948 | 48,434 |

## Fabrication candidate ranking

488 configurations ran the same [C stream workload](../benchmarks/stream_loop.c) and passed all nine input lengths. This ranking compares the 100-sample case (sum 1,527). General-purpose C qualification has a [separate ranking](#ranking).

| Objective | Minimum | Configurations tied |
|---|---:|---:|
| Execution ticks | 5,256 | 4 |
| Linked program bytes | 83 | 2 |
| Data RAM transfers | 200 | 248 |

**Logical frontier (2 configurations).** A design is dominated if another is at least as good on all three objectives and better on at least one. Identical scores retain every configuration.

- [16b-5r-20i-Iris · 256 B · byte · dedicated](#fabrication-3)
- [16b-5r-20i-Iris · 1024 B · byte · dedicated](#fabrication-5)

### Fabrication estimates

Fastest timing scenario: **6.082 ms**. Fewest estimated logic components: **22,240**. Lowest estimated logic parts subtotal: **USD 1,428.10**. These extrema cover the synthesized frontier members and engineering controls only. Extra time is relative to the fastest of these scenarios. See the [component mapping, price assumptions and exclusions](../README.md#fabrication-ranking).

| Processor and program | Role | Technology | Transistors | Resistors | Total parts | Logic USD | Scenario ms | Extra time |
|---|---|---|---:|---:|---:|---:|---:|---:|
| [4b-11r-20i-Iris · 256 B · byte · dedicated](#fabrication-1) | Control | bipolar | 13,926 | 22,240 | 36,166 | 1,428.10 | 80.849 | 1229.34% |
| [8b-6r-20i-Iris · 256 B · native · dedicated](#fabrication-2) | Control | bipolar | 14,459 | 23,087 | 37,546 | 1,482.71 | 52.106 | 756.73% |
| [16b-5r-20i-Iris · 256 B · native · dedicated](#fabrication-4) | Control | bipolar | 19,648 | 31,356 | 51,004 | 2,014.60 | 46.291 | 661.12% |
| [16b-5r-20i-Iris · 256 B · byte · dedicated](#fabrication-3) | Frontier | bipolar | 20,346 | 32,447 | 52,793 | 2,085.88 | 49.415 | 712.50% |
| [16b-5r-20i-Iris · 1024 B · byte · dedicated](#fabrication-5) | Frontier | bipolar | 20,468 | 32,645 | 53,113 | 2,098.43 | 49.415 | 712.50% |
| [4b-11r-20i-Iris · 256 B · byte · dedicated](#fabrication-1) | Control | mosfet | 13,926 | 8,314 | 22,240 | 2,670.44 | 10.647 | 75.06% |
| [8b-6r-20i-Iris · 256 B · native · dedicated](#fabrication-2) | Control | mosfet | 14,459 | 8,628 | 23,087 | 2,772.59 | 6.808 | 11.95% |
| [16b-5r-20i-Iris · 256 B · native · dedicated](#fabrication-4) | Control | mosfet | 19,648 | 11,708 | 31,356 | 3,767.40 | 6.082 | 0.00% |
| [16b-5r-20i-Iris · 256 B · byte · dedicated](#fabrication-3) | Frontier | mosfet | 20,346 | 12,101 | 32,447 | 3,900.94 | 6.445 | 5.96% |
| [16b-5r-20i-Iris · 1024 B · byte · dedicated](#fabrication-5) | Frontier | mosfet | 20,468 | 12,177 | 32,645 | 3,924.38 | 6.445 | 5.96% |

<details><summary>All logical candidates and their independent ranks</summary>

Equal values share a place in each column. Transfers include data reads and writes. Program fetches count toward ticks.

| Processor | Ticks (place) | Program bytes (place) | Transfers (place) | Frontier |
|---|---:|---:|---:|---|
| [16b-5r-20i-Iris · 256 B · byte · dedicated](#fabrication-3) | 5,256 (1) | 83 (1) | 200 (1) | Yes |
| [16b-5r-20i-Iris · 1024 B · byte · dedicated](#fabrication-5) | 5,256 (1) | 83 (1) | 200 (1) | Yes |
| [16b-5r-20i-Iris · 256 B · native · dedicated](#fabrication-4) | 5,256 (1) | 125 (233) | 300 (249) |  |
| 16b-5r-20i-Iris · 1024 B · native · dedicated | 5,256 (1) | 125 (233) | 300 (249) |  |
| 16b-6r-20i-Iris · 256 B · native · multiword | 5,356 (5) | 127 (235) | 300 (249) |  |
| 16b-6r-20i-Iris · 1024 B · native · multiword | 5,356 (5) | 127 (235) | 300 (249) |  |
| 16b-6r-20i-Iris · 256 B · byte · multiword | 5,456 (7) | 85 (3) | 200 (1) |  |
| 16b-6r-20i-Iris · 1024 B · byte · multiword | 5,456 (7) | 85 (3) | 200 (1) |  |
| 8b-6r-20i-Iris · 256 B · byte · dedicated | 5,765 (9) | 94 (197) | 200 (1) |  |
| [8b-6r-20i-Iris · 256 B · native · dedicated](#fabrication-2) | 5,765 (9) | 94 (197) | 200 (1) |  |
| 8b-6r-20i-Iris · 1024 B · byte · dedicated | 5,773 (11) | 100 (227) | 200 (1) |  |
| 8b-6r-20i-Iris · 1024 B · native · dedicated | 5,773 (11) | 100 (227) | 200 (1) |  |
| 24b-5r-20i-Iris · 256 B · native · dedicated | 5,822 (13) | 186 (254) | 300 (249) |  |
| 24b-5r-20i-Iris · 1024 B · native · dedicated | 5,822 (13) | 186 (254) | 300 (249) |  |
| 48b-5r-20i-Iris · 256 B · native · dedicated | 5,823 (15) | 340 (277) | 300 (249) |  |
| 48b-5r-20i-Iris · 1024 B · native · dedicated | 5,823 (15) | 340 (277) | 300 (249) |  |
| 56b-5r-20i-Iris · 256 B · native · dedicated | 5,829 (17) | 390 (287) | 300 (249) |  |
| 56b-5r-20i-Iris · 1024 B · native · dedicated | 5,829 (17) | 390 (287) | 300 (249) |  |
| 64b-5r-20i-Iris · 256 B · native · dedicated | 5,831 (19) | 440 (297) | 300 (249) |  |
| 64b-5r-20i-Iris · 1024 B · native · dedicated | 5,831 (19) | 440 (297) | 300 (249) |  |
| 32b-5r-20i-Iris · 256 B · native · dedicated | 5,832 (21) | 235 (265) | 300 (249) |  |
| 32b-5r-20i-Iris · 1024 B · native · dedicated | 5,832 (21) | 235 (265) | 300 (249) |  |
| 40b-5r-20i-Iris · 256 B · native · dedicated | 5,838 (23) | 285 (269) | 300 (249) |  |
| 40b-5r-20i-Iris · 1024 B · native · dedicated | 5,838 (23) | 285 (269) | 300 (249) |  |
| 48b-6r-20i-Iris · 256 B · native · multiword | 5,855 (25) | 342 (279) | 300 (249) |  |
| 48b-6r-20i-Iris · 1024 B · native · multiword | 5,855 (25) | 342 (279) | 300 (249) |  |
| 64b-6r-20i-Iris · 256 B · native · multiword | 5,855 (25) | 442 (299) | 300 (249) |  |
| 64b-6r-20i-Iris · 1024 B · native · multiword | 5,855 (25) | 442 (299) | 300 (249) |  |
| 17b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 17b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 18b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 18b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 19b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 19b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 20b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 20b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 21b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 21b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 22b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 22b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 23b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 23b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 24b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 24b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 25b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 25b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 26b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 26b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 27b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 27b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 28b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 28b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 29b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 29b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 30b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 30b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 31b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 31b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 32b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 32b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 33b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 33b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 34b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 34b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 35b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 35b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 36b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 36b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 37b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 37b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 38b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 38b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 39b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 39b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 40b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 40b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 41b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 41b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 42b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 42b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 43b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 43b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 44b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 44b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 45b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 45b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 46b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 46b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 47b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 47b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 48b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 48b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 49b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 49b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 50b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 50b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 51b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 51b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 52b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 52b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 53b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 53b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 54b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 54b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 55b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 55b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 56b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 56b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 57b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 57b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 58b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 58b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 59b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 59b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 60b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 60b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 61b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 61b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 62b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 62b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 63b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 63b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 64b-5r-20i-Iris · 256 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 64b-5r-20i-Iris · 1024 B · byte · dedicated | 5,856 (29) | 88 (5) | 200 (1) |  |
| 56b-6r-20i-Iris · 256 B · native · multiword | 5,857 (125) | 392 (289) | 300 (249) |  |
| 56b-6r-20i-Iris · 1024 B · native · multiword | 5,857 (125) | 392 (289) | 300 (249) |  |
| 40b-6r-20i-Iris · 256 B · native · multiword | 5,878 (127) | 287 (271) | 300 (249) |  |
| 40b-6r-20i-Iris · 1024 B · native · multiword | 5,878 (127) | 287 (271) | 300 (249) |  |
| 32b-6r-20i-Iris · 256 B · native · multiword | 5,882 (129) | 237 (267) | 300 (249) |  |
| 32b-6r-20i-Iris · 1024 B · native · multiword | 5,882 (129) | 237 (267) | 300 (249) |  |
| 24b-6r-20i-Iris · 256 B · native · multiword | 5,888 (131) | 188 (257) | 300 (249) |  |
| 24b-6r-20i-Iris · 1024 B · native · multiword | 5,888 (131) | 188 (257) | 300 (249) |  |
| 8b-7r-20i-Iris · 256 B · byte · multiword | 5,965 (133) | 96 (199) | 200 (1) |  |
| 8b-7r-20i-Iris · 256 B · native · multiword | 5,965 (133) | 96 (199) | 200 (1) |  |
| 60b-5r-20i-Iris · 256 B · native · dedicated | 5,996 (135) | 805 (343) | 321 (277) |  |
| 60b-5r-20i-Iris · 1024 B · native · dedicated | 5,996 (135) | 805 (343) | 321 (277) |  |
| 52b-5r-20i-Iris · 256 B · native · dedicated | 6,016 (137) | 705 (328) | 324 (281) |  |
| 52b-5r-20i-Iris · 1024 B · native · dedicated | 6,016 (137) | 705 (328) | 324 (281) |  |
| 60b-6r-20i-Iris · 256 B · native · multiword | 6,022 (139) | 809 (345) | 321 (277) |  |
| 60b-6r-20i-Iris · 1024 B · native · multiword | 6,022 (139) | 809 (345) | 321 (277) |  |
| 44b-5r-20i-Iris · 256 B · native · dedicated | 6,038 (141) | 605 (313) | 327 (285) |  |
| 44b-5r-20i-Iris · 1024 B · native · dedicated | 6,038 (141) | 605 (313) | 327 (285) |  |
| 52b-6r-20i-Iris · 256 B · native · multiword | 6,046 (143) | 709 (330) | 324 (281) |  |
| 52b-6r-20i-Iris · 1024 B · native · multiword | 6,046 (143) | 709 (330) | 324 (281) |  |
| 62b-5r-20i-Iris · 256 B · native · dedicated | 6,046 (143) | 1,635 (417) | 327 (285) |  |
| 62b-5r-20i-Iris · 1024 B · native · dedicated | 6,046 (143) | 1,635 (417) | 327 (285) |  |
| 17b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 17b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 18b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 18b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 19b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 19b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 20b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 20b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 21b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 21b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 22b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 22b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 23b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 23b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 24b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 24b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 25b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 25b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 26b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 26b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 27b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 27b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 28b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 28b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 29b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 29b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 30b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 30b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 31b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 31b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 32b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 32b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 33b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 33b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 34b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 34b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 35b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 35b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 36b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 36b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 37b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 37b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 38b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 38b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 39b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 39b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 40b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 40b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 41b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 41b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 42b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 42b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 43b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 43b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 44b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 44b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 45b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 45b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 46b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 46b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 47b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 47b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 48b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 48b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 49b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 49b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 50b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 50b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 51b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 51b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 52b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 52b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 53b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 53b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 54b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 54b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 55b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 55b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 56b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 56b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 57b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 57b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 58b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 58b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 59b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 59b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 60b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 60b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 61b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 61b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 62b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 62b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 63b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 63b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 64b-6r-20i-Iris · 256 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 64b-6r-20i-Iris · 1024 B · byte · multiword | 6,056 (147) | 90 (101) | 200 (1) |  |
| 58b-5r-20i-Iris · 256 B · native · dedicated | 6,068 (243) | 1,535 (409) | 330 (293) |  |
| 58b-5r-20i-Iris · 1024 B · native · dedicated | 6,068 (243) | 1,535 (409) | 330 (293) |  |
| 62b-6r-20i-Iris · 256 B · native · multiword | 6,070 (245) | 1,643 (419) | 327 (285) |  |
| 62b-6r-20i-Iris · 1024 B · native · multiword | 6,070 (245) | 1,643 (419) | 327 (285) |  |
| 44b-6r-20i-Iris · 256 B · native · multiword | 6,074 (247) | 609 (315) | 327 (285) |  |
| 44b-6r-20i-Iris · 1024 B · native · multiword | 6,074 (247) | 609 (315) | 327 (285) |  |
| 36b-5r-20i-Iris · 256 B · native · dedicated | 6,089 (249) | 506 (305) | 333 (297) |  |
| 36b-5r-20i-Iris · 1024 B · native · dedicated | 6,089 (249) | 506 (305) | 333 (297) |  |
| 54b-5r-20i-Iris · 256 B · native · dedicated | 6,090 (251) | 1,435 (401) | 333 (297) |  |
| 54b-5r-20i-Iris · 1024 B · native · dedicated | 6,090 (251) | 1,435 (401) | 333 (297) |  |
| 58b-6r-20i-Iris · 256 B · native · multiword | 6,094 (253) | 1,543 (411) | 330 (293) |  |
| 58b-6r-20i-Iris · 1024 B · native · multiword | 6,094 (253) | 1,543 (411) | 330 (293) |  |
| 63b-5r-20i-Iris · 256 B · native · dedicated | 6,094 (253) | 3,295 (485) | 333 (297) |  |
| 63b-5r-20i-Iris · 1024 B · native · dedicated | 6,094 (253) | 3,295 (485) | 333 (297) |  |
| 50b-5r-20i-Iris · 256 B · native · dedicated | 6,115 (257) | 1,335 (393) | 336 (309) |  |
| 50b-5r-20i-Iris · 1024 B · native · dedicated | 6,115 (257) | 1,335 (393) | 336 (309) |  |
| 59b-5r-20i-Iris · 256 B · native · dedicated | 6,116 (259) | 3,095 (477) | 336 (309) |  |
| 59b-5r-20i-Iris · 1024 B · native · dedicated | 6,116 (259) | 3,095 (477) | 336 (309) |  |
| 61b-5r-20i-Iris · 256 B · native · dedicated | 6,116 (259) | 3,195 (481) | 336 (309) |  |
| 61b-5r-20i-Iris · 1024 B · native · dedicated | 6,116 (259) | 3,195 (481) | 336 (309) |  |
| 54b-6r-20i-Iris · 256 B · native · multiword | 6,118 (263) | 1,443 (403) | 333 (297) |  |
| 54b-6r-20i-Iris · 1024 B · native · multiword | 6,118 (263) | 1,443 (403) | 333 (297) |  |
| 63b-6r-20i-Iris · 256 B · native · multiword | 6,118 (263) | 3,311 (487) | 333 (297) |  |
| 63b-6r-20i-Iris · 1024 B · native · multiword | 6,118 (263) | 3,311 (487) | 333 (297) |  |
| 46b-5r-20i-Iris · 256 B · native · dedicated | 6,132 (267) | 1,235 (385) | 339 (321) |  |
| 46b-5r-20i-Iris · 1024 B · native · dedicated | 6,132 (267) | 1,235 (385) | 339 (321) |  |
| 36b-6r-20i-Iris · 256 B · native · multiword | 6,133 (269) | 510 (307) | 333 (297) |  |
| 36b-6r-20i-Iris · 1024 B · native · multiword | 6,133 (269) | 510 (307) | 333 (297) |  |
| 55b-5r-20i-Iris · 256 B · native · dedicated | 6,138 (271) | 2,895 (469) | 339 (321) |  |
| 55b-5r-20i-Iris · 1024 B · native · dedicated | 6,138 (271) | 2,895 (469) | 339 (321) |  |
| 57b-5r-20i-Iris · 256 B · native · dedicated | 6,138 (271) | 2,995 (473) | 339 (321) |  |
| 57b-5r-20i-Iris · 1024 B · native · dedicated | 6,138 (271) | 2,995 (473) | 339 (321) |  |
| 59b-6r-20i-Iris · 256 B · native · multiword | 6,142 (275) | 3,111 (479) | 336 (309) |  |
| 59b-6r-20i-Iris · 1024 B · native · multiword | 6,142 (275) | 3,111 (479) | 336 (309) |  |
| 61b-6r-20i-Iris · 256 B · native · multiword | 6,142 (275) | 3,211 (483) | 336 (309) |  |
| 61b-6r-20i-Iris · 1024 B · native · multiword | 6,142 (275) | 3,211 (483) | 336 (309) |  |
| 50b-6r-20i-Iris · 256 B · native · multiword | 6,147 (279) | 1,343 (395) | 336 (309) |  |
| 50b-6r-20i-Iris · 1024 B · native · multiword | 6,147 (279) | 1,343 (395) | 336 (309) |  |
| 28b-5r-20i-Iris · 256 B · native · dedicated | 6,151 (281) | 406 (293) | 342 (333) |  |
| 28b-5r-20i-Iris · 1024 B · native · dedicated | 6,151 (281) | 406 (293) | 342 (333) |  |
| 51b-5r-20i-Iris · 256 B · native · dedicated | 6,160 (283) | 2,695 (461) | 342 (333) |  |
| 51b-5r-20i-Iris · 1024 B · native · dedicated | 6,160 (283) | 2,695 (461) | 342 (333) |  |
| 53b-5r-20i-Iris · 256 B · native · dedicated | 6,160 (283) | 2,795 (465) | 342 (333) |  |
| 53b-5r-20i-Iris · 1024 B · native · dedicated | 6,160 (283) | 2,795 (465) | 342 (333) |  |
| 49b-5r-20i-Iris · 256 B · native · dedicated | 6,161 (287) | 2,595 (457) | 342 (333) |  |
| 49b-5r-20i-Iris · 1024 B · native · dedicated | 6,161 (287) | 2,595 (457) | 342 (333) |  |
| 9b-6r-20i-Iris · 256 B · byte · dedicated | 6,165 (289) | 97 (201) | 200 (1) |  |
| 10b-6r-20i-Iris · 256 B · byte · dedicated | 6,165 (289) | 97 (201) | 200 (1) |  |
| 10b-6r-20i-Iris · 1024 B · byte · dedicated | 6,165 (289) | 97 (201) | 200 (1) |  |
| 11b-6r-20i-Iris · 256 B · byte · dedicated | 6,165 (289) | 97 (201) | 200 (1) |  |
| 11b-6r-20i-Iris · 1024 B · byte · dedicated | 6,165 (289) | 97 (201) | 200 (1) |  |
| 12b-6r-20i-Iris · 256 B · byte · dedicated | 6,165 (289) | 97 (201) | 200 (1) |  |
| 12b-6r-20i-Iris · 1024 B · byte · dedicated | 6,165 (289) | 97 (201) | 200 (1) |  |
| 13b-6r-20i-Iris · 256 B · byte · dedicated | 6,165 (289) | 97 (201) | 200 (1) |  |
| 13b-6r-20i-Iris · 1024 B · byte · dedicated | 6,165 (289) | 97 (201) | 200 (1) |  |
| 14b-6r-20i-Iris · 256 B · byte · dedicated | 6,165 (289) | 97 (201) | 200 (1) |  |
| 14b-6r-20i-Iris · 1024 B · byte · dedicated | 6,165 (289) | 97 (201) | 200 (1) |  |
| 15b-6r-20i-Iris · 256 B · byte · dedicated | 6,165 (289) | 97 (201) | 200 (1) |  |
| 15b-6r-20i-Iris · 1024 B · byte · dedicated | 6,165 (289) | 97 (201) | 200 (1) |  |
| 46b-6r-20i-Iris · 256 B · native · multiword | 6,166 (302) | 1,243 (387) | 339 (321) |  |
| 46b-6r-20i-Iris · 1024 B · native · multiword | 6,166 (302) | 1,243 (387) | 339 (321) |  |
| 55b-6r-20i-Iris · 256 B · native · multiword | 6,166 (302) | 2,911 (471) | 339 (321) |  |
| 55b-6r-20i-Iris · 1024 B · native · multiword | 6,166 (302) | 2,911 (471) | 339 (321) |  |
| 57b-6r-20i-Iris · 256 B · native · multiword | 6,166 (302) | 3,011 (475) | 339 (321) |  |
| 57b-6r-20i-Iris · 1024 B · native · multiword | 6,166 (302) | 3,011 (475) | 339 (321) |  |
| 9b-6r-20i-Iris · 1024 B · byte · dedicated | 6,173 (308) | 103 (229) | 200 (1) |  |
| 42b-5r-20i-Iris · 256 B · native · dedicated | 6,176 (309) | 1,135 (377) | 345 (349) |  |
| 42b-5r-20i-Iris · 1024 B · native · dedicated | 6,176 (309) | 1,135 (377) | 345 (349) |  |
| 45b-5r-20i-Iris · 256 B · native · dedicated | 6,180 (311) | 2,395 (449) | 345 (349) |  |
| 45b-5r-20i-Iris · 1024 B · native · dedicated | 6,180 (311) | 2,395 (449) | 345 (349) |  |
| 47b-5r-20i-Iris · 256 B · native · dedicated | 6,180 (311) | 2,495 (453) | 345 (349) |  |
| 47b-5r-20i-Iris · 1024 B · native · dedicated | 6,180 (311) | 2,495 (453) | 345 (349) |  |
| 51b-6r-20i-Iris · 256 B · native · multiword | 6,190 (315) | 2,711 (463) | 342 (333) |  |
| 51b-6r-20i-Iris · 1024 B · native · multiword | 6,190 (315) | 2,711 (463) | 342 (333) |  |
| 53b-6r-20i-Iris · 256 B · native · multiword | 6,190 (315) | 2,811 (467) | 342 (333) |  |
| 53b-6r-20i-Iris · 1024 B · native · multiword | 6,190 (315) | 2,811 (467) | 342 (333) |  |
| 49b-6r-20i-Iris · 256 B · native · multiword | 6,193 (319) | 2,611 (459) | 342 (333) |  |
| 49b-6r-20i-Iris · 1024 B · native · multiword | 6,193 (319) | 2,611 (459) | 342 (333) |  |
| 38b-5r-20i-Iris · 256 B · native · dedicated | 6,202 (321) | 1,036 (369) | 348 (361) |  |
| 38b-5r-20i-Iris · 1024 B · native · dedicated | 6,202 (321) | 1,036 (369) | 348 (361) |  |
| 43b-5r-20i-Iris · 256 B · native · dedicated | 6,202 (321) | 2,295 (445) | 348 (361) |  |
| 43b-5r-20i-Iris · 1024 B · native · dedicated | 6,202 (321) | 2,295 (445) | 348 (361) |  |
| 28b-6r-20i-Iris · 256 B · native · multiword | 6,207 (325) | 410 (295) | 342 (333) |  |
| 28b-6r-20i-Iris · 1024 B · native · multiword | 6,207 (325) | 410 (295) | 342 (333) |  |
| 42b-6r-20i-Iris · 256 B · native · multiword | 6,214 (327) | 1,143 (379) | 345 (349) |  |
| 42b-6r-20i-Iris · 1024 B · native · multiword | 6,214 (327) | 1,143 (379) | 345 (349) |  |
| 45b-6r-20i-Iris · 256 B · native · multiword | 6,214 (327) | 2,411 (451) | 345 (349) |  |
| 45b-6r-20i-Iris · 1024 B · native · multiword | 6,214 (327) | 2,411 (451) | 345 (349) |  |
| 47b-6r-20i-Iris · 256 B · native · multiword | 6,214 (327) | 2,511 (455) | 345 (349) |  |
| 47b-6r-20i-Iris · 1024 B · native · multiword | 6,214 (327) | 2,511 (455) | 345 (349) |  |
| 41b-5r-20i-Iris · 256 B · native · dedicated | 6,224 (333) | 2,195 (441) | 351 (369) |  |
| 41b-5r-20i-Iris · 1024 B · native · dedicated | 6,224 (333) | 2,195 (441) | 351 (369) |  |
| 43b-6r-20i-Iris · 256 B · native · multiword | 6,238 (335) | 2,311 (447) | 348 (361) |  |
| 43b-6r-20i-Iris · 1024 B · native · multiword | 6,238 (335) | 2,311 (447) | 348 (361) |  |
| 38b-6r-20i-Iris · 256 B · native · multiword | 6,244 (337) | 1,044 (371) | 348 (361) |  |
| 38b-6r-20i-Iris · 1024 B · native · multiword | 6,244 (337) | 1,044 (371) | 348 (361) |  |
| 34b-5r-20i-Iris · 256 B · native · dedicated | 6,246 (339) | 936 (359) | 354 (373) |  |
| 34b-5r-20i-Iris · 1024 B · native · dedicated | 6,246 (339) | 936 (359) | 354 (373) |  |
| 39b-5r-20i-Iris · 256 B · native · dedicated | 6,249 (341) | 2,096 (437) | 354 (373) |  |
| 39b-5r-20i-Iris · 1024 B · native · dedicated | 6,249 (341) | 2,096 (437) | 354 (373) |  |
| 41b-6r-20i-Iris · 256 B · native · multiword | 6,262 (343) | 2,211 (443) | 351 (369) |  |
| 41b-6r-20i-Iris · 1024 B · native · multiword | 6,262 (343) | 2,211 (443) | 351 (369) |  |
| 37b-5r-20i-Iris · 256 B · native · dedicated | 6,271 (345) | 1,996 (433) | 357 (381) |  |
| 37b-5r-20i-Iris · 1024 B · native · dedicated | 6,271 (345) | 1,996 (433) | 357 (381) |  |
| 20b-5r-20i-Iris · 256 B · native · dedicated | 6,279 (347) | 306 (273) | 360 (385) |  |
| 20b-5r-20i-Iris · 1024 B · native · dedicated | 6,279 (347) | 306 (273) | 360 (385) |  |
| 30b-5r-20i-Iris · 256 B · native · dedicated | 6,289 (349) | 836 (351) | 360 (385) |  |
| 30b-5r-20i-Iris · 1024 B · native · dedicated | 6,289 (349) | 836 (351) | 360 (385) |  |
| 39b-6r-20i-Iris · 256 B · native · multiword | 6,289 (349) | 2,112 (439) | 354 (373) |  |
| 39b-6r-20i-Iris · 1024 B · native · multiword | 6,289 (349) | 2,112 (439) | 354 (373) |  |
| 34b-6r-20i-Iris · 256 B · native · multiword | 6,292 (353) | 944 (361) | 354 (373) |  |
| 34b-6r-20i-Iris · 1024 B · native · multiword | 6,292 (353) | 944 (361) | 354 (373) |  |
| 35b-5r-20i-Iris · 256 B · native · dedicated | 6,293 (355) | 1,896 (429) | 360 (385) |  |
| 35b-5r-20i-Iris · 1024 B · native · dedicated | 6,293 (355) | 1,896 (429) | 360 (385) |  |
| 37b-6r-20i-Iris · 256 B · native · multiword | 6,313 (357) | 2,012 (435) | 357 (381) |  |
| 37b-6r-20i-Iris · 1024 B · native · multiword | 6,313 (357) | 2,012 (435) | 357 (381) |  |
| 33b-5r-20i-Iris · 256 B · native · dedicated | 6,317 (359) | 1,796 (425) | 363 (397) |  |
| 33b-5r-20i-Iris · 1024 B · native · dedicated | 6,317 (359) | 1,796 (425) | 363 (397) |  |
| 31b-5r-20i-Iris · 256 B · native · dedicated | 6,336 (361) | 1,696 (421) | 366 (401) |  |
| 31b-5r-20i-Iris · 1024 B · native · dedicated | 6,336 (361) | 1,696 (421) | 366 (401) |  |
| 35b-6r-20i-Iris · 256 B · native · multiword | 6,337 (363) | 1,912 (431) | 360 (385) |  |
| 35b-6r-20i-Iris · 1024 B · native · multiword | 6,337 (363) | 1,912 (431) | 360 (385) |  |
| 30b-6r-20i-Iris · 256 B · native · multiword | 6,341 (365) | 844 (353) | 360 (385) |  |
| 30b-6r-20i-Iris · 1024 B · native · multiword | 6,341 (365) | 844 (353) | 360 (385) |  |
| 26b-5r-20i-Iris · 256 B · native · dedicated | 6,354 (367) | 736 (335) | 369 (405) |  |
| 26b-5r-20i-Iris · 1024 B · native · dedicated | 6,354 (367) | 736 (335) | 369 (405) |  |
| 20b-6r-20i-Iris · 256 B · native · multiword | 6,359 (369) | 310 (275) | 360 (385) |  |
| 20b-6r-20i-Iris · 1024 B · native · multiword | 6,359 (369) | 310 (275) | 360 (385) |  |
| 9b-7r-20i-Iris · 256 B · byte · multiword | 6,365 (371) | 99 (214) | 200 (1) |  |
| 10b-7r-20i-Iris · 256 B · byte · multiword | 6,365 (371) | 99 (214) | 200 (1) |  |
| 10b-7r-20i-Iris · 1024 B · byte · multiword | 6,365 (371) | 99 (214) | 200 (1) |  |
| 11b-7r-20i-Iris · 256 B · byte · multiword | 6,365 (371) | 99 (214) | 200 (1) |  |
| 11b-7r-20i-Iris · 1024 B · byte · multiword | 6,365 (371) | 99 (214) | 200 (1) |  |
| 12b-7r-20i-Iris · 256 B · byte · multiword | 6,365 (371) | 99 (214) | 200 (1) |  |
| 12b-7r-20i-Iris · 1024 B · byte · multiword | 6,365 (371) | 99 (214) | 200 (1) |  |
| 13b-7r-20i-Iris · 256 B · byte · multiword | 6,365 (371) | 99 (214) | 200 (1) |  |
| 13b-7r-20i-Iris · 1024 B · byte · multiword | 6,365 (371) | 99 (214) | 200 (1) |  |
| 14b-7r-20i-Iris · 256 B · byte · multiword | 6,365 (371) | 99 (214) | 200 (1) |  |
| 14b-7r-20i-Iris · 1024 B · byte · multiword | 6,365 (371) | 99 (214) | 200 (1) |  |
| 15b-7r-20i-Iris · 256 B · byte · multiword | 6,365 (371) | 99 (214) | 200 (1) |  |
| 15b-7r-20i-Iris · 1024 B · byte · multiword | 6,365 (371) | 99 (214) | 200 (1) |  |
| 33b-6r-20i-Iris · 256 B · native · multiword | 6,365 (371) | 1,812 (427) | 363 (397) |  |
| 33b-6r-20i-Iris · 1024 B · native · multiword | 6,365 (371) | 1,812 (427) | 363 (397) |  |
| 29b-5r-20i-Iris · 256 B · native · dedicated | 6,380 (386) | 1,596 (413) | 372 (409) |  |
| 29b-5r-20i-Iris · 1024 B · native · dedicated | 6,380 (386) | 1,596 (413) | 372 (409) |  |
| 31b-6r-20i-Iris · 256 B · native · multiword | 6,386 (388) | 1,712 (423) | 366 (401) |  |
| 31b-6r-20i-Iris · 1024 B · native · multiword | 6,386 (388) | 1,712 (423) | 366 (401) |  |
| 26b-6r-20i-Iris · 256 B · native · multiword | 6,414 (390) | 744 (339) | 369 (405) |  |
| 26b-6r-20i-Iris · 1024 B · native · multiword | 6,414 (390) | 744 (339) | 369 (405) |  |
| 27b-5r-20i-Iris · 256 B · native · dedicated | 6,424 (392) | 1,496 (405) | 378 (413) |  |
| 27b-5r-20i-Iris · 1024 B · native · dedicated | 6,424 (392) | 1,496 (405) | 378 (413) |  |
| 29b-6r-20i-Iris · 256 B · native · multiword | 6,434 (394) | 1,612 (415) | 372 (409) |  |
| 29b-6r-20i-Iris · 1024 B · native · multiword | 6,434 (394) | 1,612 (415) | 372 (409) |  |
| 22b-5r-20i-Iris · 256 B · native · dedicated | 6,443 (396) | 636 (320) | 381 (417) |  |
| 22b-5r-20i-Iris · 1024 B · native · dedicated | 6,443 (396) | 636 (320) | 381 (417) |  |
| 25b-5r-20i-Iris · 256 B · native · dedicated | 6,471 (398) | 1,396 (397) | 384 (421) |  |
| 25b-5r-20i-Iris · 1024 B · native · dedicated | 6,471 (398) | 1,396 (397) | 384 (421) |  |
| 27b-6r-20i-Iris · 256 B · native · multiword | 6,482 (400) | 1,512 (407) | 378 (413) |  |
| 27b-6r-20i-Iris · 1024 B · native · multiword | 6,482 (400) | 1,512 (407) | 378 (413) |  |
| 23b-5r-20i-Iris · 256 B · native · dedicated | 6,511 (402) | 1,296 (389) | 390 (425) |  |
| 23b-5r-20i-Iris · 1024 B · native · dedicated | 6,511 (402) | 1,296 (389) | 390 (425) |  |
| 22b-6r-20i-Iris · 256 B · native · multiword | 6,515 (404) | 644 (324) | 381 (417) |  |
| 22b-6r-20i-Iris · 1024 B · native · multiword | 6,515 (404) | 644 (324) | 381 (417) |  |
| 25b-6r-20i-Iris · 256 B · native · multiword | 6,535 (406) | 1,412 (399) | 384 (421) |  |
| 25b-6r-20i-Iris · 1024 B · native · multiword | 6,535 (406) | 1,412 (399) | 384 (421) |  |
| 8b-8r-20i-Iris · 1024 B · byte · multiword | 6,573 (408) | 106 (230) | 200 (1) |  |
| 8b-8r-20i-Iris · 1024 B · native · multiword | 6,573 (408) | 106 (230) | 200 (1) |  |
| 18b-5r-20i-Iris · 256 B · native · dedicated | 6,573 (408) | 536 (309) | 399 (429) |  |
| 18b-5r-20i-Iris · 1024 B · native · dedicated | 6,573 (408) | 536 (309) | 399 (429) |  |
| 23b-6r-20i-Iris · 256 B · native · multiword | 6,579 (412) | 1,312 (391) | 390 (425) |  |
| 23b-6r-20i-Iris · 1024 B · native · multiword | 6,579 (412) | 1,312 (391) | 390 (425) |  |
| 21b-5r-20i-Iris · 256 B · native · dedicated | 6,599 (414) | 1,196 (381) | 402 (441) |  |
| 21b-5r-20i-Iris · 1024 B · native · dedicated | 6,599 (414) | 1,196 (381) | 402 (441) |  |
| 18b-6r-20i-Iris · 256 B · native · multiword | 6,661 (416) | 544 (311) | 399 (429) |  |
| 18b-6r-20i-Iris · 1024 B · native · multiword | 6,661 (416) | 544 (311) | 399 (429) |  |
| 19b-5r-20i-Iris · 256 B · native · dedicated | 6,664 (418) | 1,096 (373) | 411 (445) |  |
| 19b-5r-20i-Iris · 1024 B · native · dedicated | 6,664 (418) | 1,096 (373) | 411 (445) |  |
| 21b-6r-20i-Iris · 256 B · native · multiword | 6,675 (420) | 1,212 (383) | 402 (441) |  |
| 21b-6r-20i-Iris · 1024 B · native · multiword | 6,675 (420) | 1,212 (383) | 402 (441) |  |
| 19b-6r-20i-Iris · 256 B · native · multiword | 6,748 (422) | 1,112 (375) | 411 (445) |  |
| 19b-6r-20i-Iris · 1024 B · native · multiword | 6,748 (422) | 1,112 (375) | 411 (445) |  |
| 17b-5r-20i-Iris · 256 B · native · dedicated | 6,774 (424) | 996 (365) | 426 (449) |  |
| 17b-5r-20i-Iris · 1024 B · native · dedicated | 6,774 (424) | 996 (365) | 426 (449) |  |
| 17b-6r-20i-Iris · 256 B · native · multiword | 6,868 (426) | 1,012 (367) | 426 (449) |  |
| 17b-6r-20i-Iris · 1024 B · native · multiword | 6,868 (426) | 1,012 (367) | 426 (449) |  |
| 12b-6r-20i-Iris · 256 B · native · dedicated | 6,891 (428) | 215 (261) | 399 (429) |  |
| 12b-6r-20i-Iris · 1024 B · native · dedicated | 6,891 (428) | 215 (261) | 399 (429) |  |
| 9b-8r-20i-Iris · 1024 B · byte · multiword | 6,973 (430) | 109 (232) | 200 (1) |  |
| 12b-7r-20i-Iris · 256 B · native · multiword | 7,023 (431) | 219 (263) | 399 (429) |  |
| 12b-7r-20i-Iris · 1024 B · native · multiword | 7,023 (431) | 219 (263) | 399 (429) |  |
| 14b-6r-20i-Iris · 256 B · native · dedicated | 7,098 (433) | 457 (301) | 429 (453) |  |
| 14b-6r-20i-Iris · 1024 B · native · dedicated | 7,098 (433) | 457 (301) | 429 (453) |  |
| 15b-6r-20i-Iris · 256 B · native · dedicated | 7,192 (435) | 933 (357) | 441 (457) |  |
| 15b-6r-20i-Iris · 1024 B · native · dedicated | 7,192 (435) | 933 (357) | 441 (457) |  |
| 14b-7r-20i-Iris · 256 B · native · multiword | 7,212 (437) | 465 (303) | 429 (453) |  |
| 14b-7r-20i-Iris · 1024 B · native · multiword | 7,212 (437) | 465 (303) | 429 (453) |  |
| 15b-7r-20i-Iris · 256 B · native · multiword | 7,298 (439) | 949 (363) | 441 (457) |  |
| 15b-7r-20i-Iris · 1024 B · native · multiword | 7,298 (439) | 949 (363) | 441 (457) |  |
| 13b-6r-20i-Iris · 256 B · native · dedicated | 7,345 (441) | 829 (347) | 462 (461) |  |
| 13b-6r-20i-Iris · 1024 B · native · dedicated | 7,345 (441) | 829 (347) | 462 (461) |  |
| 13b-7r-20i-Iris · 256 B · native · multiword | 7,467 (443) | 845 (355) | 462 (461) |  |
| 13b-7r-20i-Iris · 1024 B · native · multiword | 7,467 (443) | 845 (355) | 462 (461) |  |
| 10b-6r-20i-Iris · 256 B · native · dedicated | 7,488 (445) | 354 (281) | 480 (465) |  |
| 10b-6r-20i-Iris · 1024 B · native · dedicated | 7,488 (445) | 354 (281) | 480 (465) |  |
| 11b-6r-20i-Iris · 256 B · native · dedicated | 7,544 (447) | 725 (333) | 489 (469) |  |
| 11b-6r-20i-Iris · 1024 B · native · dedicated | 7,544 (447) | 725 (333) | 489 (469) |  |
| 10b-7r-20i-Iris · 256 B · native · multiword | 7,648 (449) | 362 (283) | 480 (465) |  |
| 10b-7r-20i-Iris · 1024 B · native · multiword | 7,648 (449) | 362 (283) | 480 (465) |  |
| 11b-7r-20i-Iris · 256 B · native · multiword | 7,688 (451) | 741 (337) | 489 (469) |  |
| 11b-7r-20i-Iris · 1024 B · native · multiword | 7,688 (451) | 741 (337) | 489 (469) |  |
| 9b-6r-20i-Iris · 256 B · native · dedicated | 7,861 (453) | 622 (317) | 531 (473) |  |
| 9b-6r-20i-Iris · 1024 B · native · dedicated | 7,869 (454) | 628 (318) | 531 (473) |  |
| 9b-7r-20i-Iris · 256 B · native · multiword | 8,037 (455) | 638 (322) | 531 (473) |  |
| 9b-8r-20i-Iris · 1024 B · native · multiword | 8,573 (456) | 676 (326) | 531 (473) |  |
| 7b-10r-20i-Iris · 256 B · byte · dedicated | 9,406 (457) | 163 (237) | 200 (1) |  |
| 7b-10r-20i-Iris · 1024 B · byte · dedicated | 9,406 (457) | 163 (237) | 200 (1) |  |
| 6b-10r-20i-Iris · 256 B · byte · dedicated | 9,416 (459) | 163 (237) | 200 (1) |  |
| 6b-10r-20i-Iris · 1024 B · byte · dedicated | 9,416 (459) | 163 (237) | 200 (1) |  |
| [4b-11r-20i-Iris · 256 B · byte · dedicated](#fabrication-1) | 9,575 (461) | 171 (245) | 200 (1) |  |
| 4b-11r-20i-Iris · 1024 B · byte · dedicated | 9,583 (462) | 177 (248) | 200 (1) |  |
| 5b-11r-20i-Iris · 256 B · byte · dedicated | 9,945 (463) | 174 (246) | 200 (1) |  |
| 5b-11r-20i-Iris · 1024 B · byte · dedicated | 9,945 (463) | 174 (246) | 200 (1) |  |
| 7b-12r-20i-Iris · 256 B · byte · multiword | 10,206 (465) | 169 (241) | 200 (1) |  |
| 7b-12r-20i-Iris · 1024 B · byte · multiword | 10,206 (465) | 169 (241) | 200 (1) |  |
| 6b-12r-20i-Iris · 256 B · byte · multiword | 10,216 (467) | 169 (241) | 200 (1) |  |
| 6b-12r-20i-Iris · 1024 B · byte · multiword | 10,216 (467) | 169 (241) | 200 (1) |  |
| 4b-13r-20i-Iris · 256 B · byte · multiword | 10,375 (469) | 177 (248) | 200 (1) |  |
| 4b-11r-20i-Iris · 256 B · native · dedicated | 10,383 (470) | 181 (252) | 400 (437) |  |
| 4b-11r-20i-Iris · 1024 B · native · dedicated | 10,383 (470) | 181 (252) | 400 (437) |  |
| 5b-13r-20i-Iris · 256 B · byte · multiword | 10,745 (472) | 180 (250) | 200 (1) |  |
| 5b-13r-20i-Iris · 1024 B · byte · multiword | 10,745 (472) | 180 (250) | 200 (1) |  |
| 4b-14r-20i-Iris · 1024 B · byte · multiword | 10,983 (474) | 187 (256) | 200 (1) |  |
| 6b-10r-20i-Iris · 256 B · native · dedicated | 11,110 (475) | 373 (285) | 533 (477) |  |
| 6b-10r-20i-Iris · 1024 B · native · dedicated | 11,110 (475) | 373 (285) | 533 (477) |  |
| 7b-10r-20i-Iris · 256 B · native · dedicated | 11,383 (477) | 781 (341) | 571 (481) |  |
| 7b-10r-20i-Iris · 1024 B · native · dedicated | 11,383 (477) | 781 (341) | 571 (481) |  |
| 6b-12r-20i-Iris · 256 B · native · multiword | 12,174 (479) | 397 (291) | 533 (477) |  |
| 6b-12r-20i-Iris · 1024 B · native · multiword | 12,174 (479) | 397 (291) | 533 (477) |  |
| 7b-12r-20i-Iris · 256 B · native · multiword | 12,295 (481) | 829 (347) | 571 (481) |  |
| 7b-12r-20i-Iris · 1024 B · native · multiword | 12,295 (481) | 829 (347) | 571 (481) |  |
| 5b-11r-20i-Iris · 256 B · native · dedicated | 12,653 (483) | 632 (319) | 640 (485) |  |
| 5b-11r-20i-Iris · 1024 B · native · dedicated | 12,661 (484) | 638 (322) | 640 (485) |  |
| 4b-14r-20i-Iris · 256 B · native · multiword | 13,183 (485) | 201 (259) | 400 (437) |  |
| 4b-14r-20i-Iris · 1024 B · native · multiword | 13,183 (485) | 201 (259) | 400 (437) |  |
| 5b-13r-20i-Iris · 256 B · native · multiword | 13,953 (487) | 682 (327) | 640 (485) |  |
| 5b-14r-20i-Iris · 1024 B · native · multiword | 14,921 (488) | 720 (332) | 640 (485) |  |

</details>

### Inspected processors

Each image starts at byte address zero. Entries show byte address, hexadecimal bytes and decoded operands. The common [instruction effects](../README.md#native-stream-probe) and [loop control and register allocation](../README.md#runtime-count-stream-loops) apply to every candidate. Local opcodes in decimal order: 0 LI, 1 MOV, 2 ASET, 3 AINC, 4 INC, 5 READ, 6 WRITE, 7 INSERT, 8 EXTRACT, 9 IN, 10 GET, 11 ADD, 12 ADC, 13 AND, 14 PUT, 15 OUT, 16 STOP, 17 INCC, 18 BNE, 19 JMP.

<a id="fabrication-1"></a>
#### 4b-11r-20i-Iris · 256 B · byte · dedicated

Native register width 4 bits; 11 writable registers including 0 pointer registers. Data RAM has 256 usable bytes and a 8-bit interface. Hardwired control reads the length and samples and writes a 16-bit sum. The [compiled C program](../benchmarks/stream_loop.c) has 171 linked bytes.

<a id="fabrication-1-code"></a>
<details><summary>Complete linked image</summary>

```text
   0  00 04 00               LI 4 0
   3  09                     IN
   4  0a 05 00 04            GET 5 0 4
   8  0a 06 04 04            GET 6 4 4
  12  02 00 00               ASET 0 0
  15  02 01 00               ASET 1 0
  18  00 00 00               LI 0 0
  21  00 01 00               LI 1 0
  24  12 00 05 22            BNE 0 5 34
  28  12 01 06 22            BNE 1 6 34
  32  13 45                  JMP 69
  34  09                     IN
  35  0a 02 00 04            GET 2 0 4
  39  0a 03 04 04            GET 3 4 4
  43  07 02 00 00 04         INSERT 2 0 0 4
  48  07 03 00 04 04         INSERT 3 0 4 4
  53  06                     WRITE
  54  03                     AINC
  55  04 00                  INC 0
  57  11 01                  INCC 1
  59  12 00 05 22            BNE 0 5 34
  63  12 01 06 22            BNE 1 6 34
  67  13 45                  JMP 69
  69  00 07 00               LI 7 0
  72  00 08 00               LI 8 0
  75  00 09 00               LI 9 0
  78  00 0a 00               LI 10 0
  81  02 00 00               ASET 0 0
  84  02 01 00               ASET 1 0
  87  00 00 00               LI 0 0
  90  00 01 00               LI 1 0
  93  12 00 05 68            BNE 0 5 104
  97  12 01 06 68            BNE 1 6 104
 101  13 99 01               JMP 153
 104  00 02 00               LI 2 0
 107  00 03 00               LI 3 0
 110  05                     READ
 111  08 02 00 00 04         EXTRACT 2 0 0 4
 116  08 03 00 04 04         EXTRACT 3 0 4 4
 121  0b 07 07 02            ADD 7 7 2
 125  0c 08 08 03            ADC 8 8 3
 129  0c 09 09 04            ADC 9 9 4
 133  0c 0a 0a 04            ADC 10 10 4
 137  03                     AINC
 138  04 00                  INC 0
 140  11 01                  INCC 1
 142  12 00 05 68            BNE 0 5 104
 146  12 01 06 68            BNE 1 6 104
 150  13 99 01               JMP 153
 153  0e 07 00 04            PUT 7 0 4
 157  0e 08 04 04            PUT 8 4 4
 161  0e 09 08 04            PUT 9 8 4
 165  0e 0a 0c 04            PUT 10 12 4
 169  0f                     OUT
 170  10                     STOP
```

</details>

<a id="fabrication-2"></a>
#### 8b-6r-20i-Iris · 256 B · native · dedicated

Native register width 8 bits; 6 writable registers including 0 pointer registers. Data RAM has 256 usable bytes and a 8-bit interface. Hardwired control reads the length and samples and writes a 16-bit sum. The [compiled C program](../benchmarks/stream_loop.c) has 94 linked bytes.

<a id="fabrication-2-code"></a>
<details><summary>Complete linked image</summary>

```text
   0  00 02 00               LI 2 0
   3  09                     IN
   4  0a 03 00 08            GET 3 0 8
   8  02 00 00               ASET 0 0
  11  00 00 00               LI 0 0
  14  12 00 03 14            BNE 0 3 20
  18  13 28                  JMP 40
  20  09                     IN
  21  0a 01 00 08            GET 1 0 8
  25  07 01 00 00 08         INSERT 1 0 0 8
  30  06                     WRITE
  31  03                     AINC
  32  04 00                  INC 0
  34  12 00 03 14            BNE 0 3 20
  38  13 28                  JMP 40
  40  00 04 00               LI 4 0
  43  00 05 00               LI 5 0
  46  02 00 00               ASET 0 0
  49  00 00 00               LI 0 0
  52  12 00 03 3a            BNE 0 3 58
  56  13 54                  JMP 84
  58  00 01 00               LI 1 0
  61  05                     READ
  62  08 01 00 00 08         EXTRACT 1 0 0 8
  67  0b 04 04 01            ADD 4 4 1
  71  0c 05 05 02            ADC 5 5 2
  75  03                     AINC
  76  04 00                  INC 0
  78  12 00 03 3a            BNE 0 3 58
  82  13 54                  JMP 84
  84  0e 04 00 08            PUT 4 0 8
  88  0e 05 08 08            PUT 5 8 8
  92  0f                     OUT
  93  10                     STOP
```

</details>

<a id="fabrication-3"></a>
#### 16b-5r-20i-Iris · 256 B · byte · dedicated

Native register width 16 bits; 5 writable registers including 0 pointer registers. Data RAM has 256 usable bytes and a 8-bit interface. Hardwired control reads the length and samples and writes a 16-bit sum. The [compiled C program](../benchmarks/stream_loop.c) has 83 linked bytes.

<a id="fabrication-3-code"></a>
<details><summary>Complete linked image</summary>

```text
   0  00 02 00               LI 2 0
   3  09                     IN
   4  0a 03 00 08            GET 3 0 8
   8  02 00 00               ASET 0 0
  11  00 00 00               LI 0 0
  14  12 00 03 14            BNE 0 3 20
  18  13 28                  JMP 40
  20  09                     IN
  21  0a 01 00 08            GET 1 0 8
  25  07 01 00 00 08         INSERT 1 0 0 8
  30  06                     WRITE
  31  03                     AINC
  32  04 00                  INC 0
  34  12 00 03 14            BNE 0 3 20
  38  13 28                  JMP 40
  40  00 04 00               LI 4 0
  43  02 00 00               ASET 0 0
  46  00 00 00               LI 0 0
  49  12 00 03 37            BNE 0 3 55
  53  13 4d                  JMP 77
  55  00 01 00               LI 1 0
  58  05                     READ
  59  08 01 00 00 08         EXTRACT 1 0 0 8
  64  0b 04 04 01            ADD 4 4 1
  68  03                     AINC
  69  04 00                  INC 0
  71  12 00 03 37            BNE 0 3 55
  75  13 4d                  JMP 77
  77  0e 04 00 10            PUT 4 0 16
  81  0f                     OUT
  82  10                     STOP
```

</details>

<a id="fabrication-4"></a>
#### 16b-5r-20i-Iris · 256 B · native · dedicated

Native register width 16 bits; 5 writable registers including 0 pointer registers. Data RAM has 256 usable bytes and a 16-bit interface. Hardwired control reads the length and samples and writes a 16-bit sum. The [compiled C program](../benchmarks/stream_loop.c) has 125 linked bytes.

<a id="fabrication-4-code"></a>
<details><summary>Complete linked image</summary>

```text
   0  00 02 00               LI 2 0
   3  09                     IN
   4  0a 03 00 08            GET 3 0 8
   8  02 00 00               ASET 0 0
  11  00 00 00               LI 0 0
  14  12 00 03 14            BNE 0 3 20
  18  13 3d                  JMP 61
  20  09                     IN
  21  0a 01 00 08            GET 1 0 8
  25  05                     READ
  26  07 01 00 00 08         INSERT 1 0 0 8
  31  06                     WRITE
  32  04 00                  INC 0
  34  12 00 03 28            BNE 0 3 40
  38  13 3d                  JMP 61
  40  09                     IN
  41  0a 01 00 08            GET 1 0 8
  45  05                     READ
  46  07 01 00 08 08         INSERT 1 0 8 8
  51  06                     WRITE
  52  03                     AINC
  53  04 00                  INC 0
  55  12 00 03 14            BNE 0 3 20
  59  13 3d                  JMP 61
  61  00 04 00               LI 4 0
  64  02 00 00               ASET 0 0
  67  00 00 00               LI 0 0
  70  12 00 03 4c            BNE 0 3 76
  74  13 77                  JMP 119
  76  00 01 00               LI 1 0
  79  05                     READ
  80  08 01 00 00 08         EXTRACT 1 0 0 8
  85  0b 04 04 01            ADD 4 4 1
  89  04 00                  INC 0
  91  12 00 03 61            BNE 0 3 97
  95  13 77                  JMP 119
  97  00 01 00               LI 1 0
 100  05                     READ
 101  08 01 00 08 08         EXTRACT 1 0 8 8
 106  0b 04 04 01            ADD 4 4 1
 110  03                     AINC
 111  04 00                  INC 0
 113  12 00 03 4c            BNE 0 3 76
 117  13 77                  JMP 119
 119  0e 04 00 10            PUT 4 0 16
 123  0f                     OUT
 124  10                     STOP
```

</details>

<a id="fabrication-5"></a>
#### 16b-5r-20i-Iris · 1024 B · byte · dedicated

Native register width 16 bits; 5 writable registers including 0 pointer registers. Data RAM has 1024 usable bytes and a 8-bit interface. Hardwired control reads the length and samples and writes a 16-bit sum. The [compiled C program](../benchmarks/stream_loop.c) has 83 linked bytes.
[Identical program listing](#fabrication-3-code).

48 of 4,352 C processors passed every workload. Of 317,696 input cases, 151,776 ran and 165,920 could not run because compilation failed. The 2562 Boolean-only machines lack a C backend and device interface.

[Generation parameters](../matrix.json) · [Reading guide and register roles](../README.md#reading-the-results) · [Instruction definitions](instructions.md)

## Workloads

| Program and inputs | Cases per machine | Passed | Compile failure | Execution failure |
|---|---:|---:|---:|---:|
| [examples/power.c](#work-0) | 6 | 3120 | 1232 | 0 |
| [examples/operators.c](#work-1) | 13 | 320 | 4032 | 0 |
| [examples/numeric.c](#work-2) | 13 | 384 | 3968 | 0 |
| [accumulator-register](#work-3) | 5 | 2048 | 2304 | 0 |
| [accumulator-ram](#work-4) | 5 | 2560 | 1792 | 0 |
| [stream-and-reuse](#work-5) | 6 | 768 | 2816 | 768 |
| [eight-operands](#work-6) | 4 | 1408 | 2944 | 0 |
| [boolean/intersection](#work-7) | 7 | 4096 | 256 | 0 |
| [boolean/union](#work-8) | 7 | 4096 | 256 | 0 |
| [boolean/difference_bits](#work-9) | 7 | 4096 | 256 | 0 |

## Native word widths

The [configured range](../parameters.json) applies to the Boolean generator and the C backend eligibility check. A Boolean pass means the machine solved all logic targets and matched the scalar oracle on the input probes, including the highest native bit. C machines count designs admitted to compilation; full C qualification also requires execution.

| Native bits | Boolean machines tested | Boolean passes | C machines tested | C backend | Best steps for 5-bit data | Best steps for 32-bit data |
|---:|---:|---:|---:|---|---:|---:|
| 4 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 160 | 704 |
| 5 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 616 |
| 6 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 528 |
| 7 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 440 |
| 8 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 352 |
| 9 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 352 |
| 10 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 352 |
| 11 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 264 |
| 12 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 264 |
| 13 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 264 |
| 14 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 264 |
| 15 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 264 |
| 16 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 176 |
| 17 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 176 |
| 18 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 176 |
| 19 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 176 |
| 20 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 176 |
| 21 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 176 |
| 22 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 176 |
| 23 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 176 |
| 24 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 176 |
| 25 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 176 |
| 26 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 176 |
| 27 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 176 |
| 28 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 176 |
| 29 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 176 |
| 30 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 176 |
| 31 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 176 |
| 32 | 42 | 17 | 4352 | Available | 80 | 88 |
| 33 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 34 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 35 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 36 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 37 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 38 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 39 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 40 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 41 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 42 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 43 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 44 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 45 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 46 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 47 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 48 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 49 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 50 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 51 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 52 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 53 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 54 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 55 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 56 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 57 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 58 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 59 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 60 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 61 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 62 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 63 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |
| 64 | 42 | 17 | 0 | The current C ABI requires 32-bit words | 80 | 88 |

Best steps counts the fewest native instructions, including STOP, across the complete set of Boolean targets and all input pairs at the stated payload size. A driver splits and rejoins wide inputs. Driver, memory and peripheral costs are excluded. These counts do not measure energy.
- 5-bit application data: 10 identical pairs per target at every native width.
- 32-bit application data: 11 identical pairs per target at every native width.

## Compiled native sample sum

488 configurations executed the same [C program](../benchmarks/sample_sum.c). Each reads 100 five-bit values, stores each as a C byte, reloads them and sends one 16-bit sum. Zero, maximum and mixed inputs returned [0, 3100, 1527] respectively. Every input event, output event and final RAM byte was checked. See the [machine, registers, instruction effects and listing command](../README.md#native-stream-probe). The Control32 qualification suite above uses a separate backend.

| Core bits | RAM bytes | Memory (bits) | Pointer | Registers (pointer subset) | Instructions / cycles per case | RAM reads | RAM writes |
|---:|---:|---|---|---|---:|---:|---:|
| 4 | 256 | byte (8) | dedicated | 12 (0) | 2104 | 100 | 100 |
| 4 | 256 | byte (8) | multiword | 14 (2) | 2116 | 100 | 100 |
| 4 | 256 | native (4) | dedicated | 12 (0) | 2506 | 200 | 200 |
| 4 | 256 | native (4) | multiword | 15 (3) | 2530 | 200 | 200 |
| 4 | 1024 | byte (8) | dedicated | 12 (0) | 2106 | 100 | 100 |
| 4 | 1024 | byte (8) | multiword | 15 (3) | 2118 | 100 | 100 |
| 4 | 1024 | native (4) | dedicated | 12 (0) | 2506 | 200 | 200 |
| 4 | 1024 | native (4) | multiword | 15 (3) | 2530 | 200 | 200 |
| 5 | 256 | byte (8) | dedicated | 12 (0) | 2203 | 100 | 100 |
| 5 | 256 | byte (8) | multiword | 14 (2) | 2209 | 100 | 100 |
| 5 | 256 | native (5) | dedicated | 12 (0) | 3003 | 400 | 240 |
| 5 | 256 | native (5) | multiword | 14 (2) | 3011 | 400 | 240 |
| 5 | 1024 | byte (8) | dedicated | 12 (0) | 2203 | 100 | 100 |
| 5 | 1024 | byte (8) | multiword | 14 (2) | 2209 | 100 | 100 |
| 5 | 1024 | native (5) | dedicated | 12 (0) | 3005 | 400 | 240 |
| 5 | 1024 | native (5) | multiword | 15 (3) | 3013 | 400 | 240 |
| 6 | 256 | byte (8) | dedicated | 9 (0) | 2003 | 100 | 100 |
| 6 | 256 | byte (8) | multiword | 11 (2) | 2005 | 100 | 100 |
| 6 | 256 | native (6) | dedicated | 9 (0) | 2536 | 333 | 200 |
| 6 | 256 | native (6) | multiword | 11 (2) | 2540 | 333 | 200 |
| 6 | 1024 | byte (8) | dedicated | 9 (0) | 2003 | 100 | 100 |
| 6 | 1024 | byte (8) | multiword | 11 (2) | 2005 | 100 | 100 |
| 6 | 1024 | native (6) | dedicated | 9 (0) | 2536 | 333 | 200 |
| 6 | 1024 | native (6) | multiword | 11 (2) | 2540 | 333 | 200 |
| 7 | 256 | byte (8) | dedicated | 9 (0) | 2003 | 100 | 100 |
| 7 | 256 | byte (8) | multiword | 11 (2) | 2003 | 100 | 100 |
| 7 | 256 | native (7) | dedicated | 9 (0) | 2574 | 371 | 200 |
| 7 | 256 | native (7) | multiword | 11 (2) | 2574 | 371 | 200 |
| 7 | 1024 | byte (8) | dedicated | 9 (0) | 2003 | 100 | 100 |
| 7 | 1024 | byte (8) | multiword | 11 (2) | 2003 | 100 | 100 |
| 7 | 1024 | native (7) | dedicated | 9 (0) | 2574 | 371 | 200 |
| 7 | 1024 | native (7) | multiword | 11 (2) | 2574 | 371 | 200 |
| 8 | 256 | byte (8) | dedicated | 6 (0) | 1302 | 100 | 100 |
| 8 | 256 | byte (8) | multiword | 7 (1) | 1302 | 100 | 100 |
| 8 | 256 | native (8) | dedicated | 6 (0) | 1302 | 100 | 100 |
| 8 | 256 | native (8) | multiword | 7 (1) | 1302 | 100 | 100 |
| 8 | 1024 | byte (8) | dedicated | 6 (0) | 1304 | 100 | 100 |
| 8 | 1024 | byte (8) | multiword | 8 (2) | 1304 | 100 | 100 |
| 8 | 1024 | native (8) | dedicated | 6 (0) | 1304 | 100 | 100 |
| 8 | 1024 | native (8) | multiword | 8 (2) | 1304 | 100 | 100 |
| 9 | 256 | byte (8) | dedicated | 6 (0) | 1401 | 100 | 100 |
| 9 | 256 | byte (8) | multiword | 7 (1) | 1401 | 100 | 100 |
| 9 | 256 | native (9) | dedicated | 6 (0) | 1864 | 354 | 177 |
| 9 | 256 | native (9) | multiword | 7 (1) | 1864 | 354 | 177 |
| 9 | 1024 | byte (8) | dedicated | 6 (0) | 1403 | 100 | 100 |
| 9 | 1024 | byte (8) | multiword | 8 (2) | 1403 | 100 | 100 |
| 9 | 1024 | native (9) | dedicated | 6 (0) | 1866 | 354 | 177 |
| 9 | 1024 | native (9) | multiword | 8 (2) | 1866 | 354 | 177 |
| 10 | 256 | byte (8) | dedicated | 6 (0) | 1401 | 100 | 100 |
| 10 | 256 | byte (8) | multiword | 7 (1) | 1401 | 100 | 100 |
| 10 | 256 | native (10) | dedicated | 6 (0) | 1761 | 320 | 160 |
| 10 | 256 | native (10) | multiword | 7 (1) | 1761 | 320 | 160 |
| 10 | 1024 | byte (8) | dedicated | 6 (0) | 1401 | 100 | 100 |
| 10 | 1024 | byte (8) | multiword | 7 (1) | 1401 | 100 | 100 |
| 10 | 1024 | native (10) | dedicated | 6 (0) | 1761 | 320 | 160 |
| 10 | 1024 | native (10) | multiword | 7 (1) | 1761 | 320 | 160 |
| 11 | 256 | byte (8) | dedicated | 6 (0) | 1401 | 100 | 100 |
| 11 | 256 | byte (8) | multiword | 7 (1) | 1401 | 100 | 100 |
| 11 | 256 | native (11) | dedicated | 6 (0) | 1762 | 326 | 163 |
| 11 | 256 | native (11) | multiword | 7 (1) | 1762 | 326 | 163 |
| 11 | 1024 | byte (8) | dedicated | 6 (0) | 1401 | 100 | 100 |
| 11 | 1024 | byte (8) | multiword | 7 (1) | 1401 | 100 | 100 |
| 11 | 1024 | native (11) | dedicated | 6 (0) | 1762 | 326 | 163 |
| 11 | 1024 | native (11) | multiword | 7 (1) | 1762 | 326 | 163 |
| 12 | 256 | byte (8) | dedicated | 6 (0) | 1401 | 100 | 100 |
| 12 | 256 | byte (8) | multiword | 7 (1) | 1401 | 100 | 100 |
| 12 | 256 | native (12) | dedicated | 6 (0) | 1600 | 266 | 133 |
| 12 | 256 | native (12) | multiword | 7 (1) | 1600 | 266 | 133 |
| 12 | 1024 | byte (8) | dedicated | 6 (0) | 1401 | 100 | 100 |
| 12 | 1024 | byte (8) | multiword | 7 (1) | 1401 | 100 | 100 |
| 12 | 1024 | native (12) | dedicated | 6 (0) | 1600 | 266 | 133 |
| 12 | 1024 | native (12) | multiword | 7 (1) | 1600 | 266 | 133 |
| 13 | 256 | byte (8) | dedicated | 6 (0) | 1401 | 100 | 100 |
| 13 | 256 | byte (8) | multiword | 7 (1) | 1401 | 100 | 100 |
| 13 | 256 | native (13) | dedicated | 6 (0) | 1695 | 308 | 154 |
| 13 | 256 | native (13) | multiword | 7 (1) | 1695 | 308 | 154 |
| 13 | 1024 | byte (8) | dedicated | 6 (0) | 1401 | 100 | 100 |
| 13 | 1024 | byte (8) | multiword | 7 (1) | 1401 | 100 | 100 |
| 13 | 1024 | native (13) | dedicated | 6 (0) | 1695 | 308 | 154 |
| 13 | 1024 | native (13) | multiword | 7 (1) | 1695 | 308 | 154 |
| 14 | 256 | byte (8) | dedicated | 6 (0) | 1401 | 100 | 100 |
| 14 | 256 | byte (8) | multiword | 7 (1) | 1401 | 100 | 100 |
| 14 | 256 | native (14) | dedicated | 6 (0) | 1632 | 286 | 143 |
| 14 | 256 | native (14) | multiword | 7 (1) | 1632 | 286 | 143 |
| 14 | 1024 | byte (8) | dedicated | 6 (0) | 1401 | 100 | 100 |
| 14 | 1024 | byte (8) | multiword | 7 (1) | 1401 | 100 | 100 |
| 14 | 1024 | native (14) | dedicated | 6 (0) | 1632 | 286 | 143 |
| 14 | 1024 | native (14) | multiword | 7 (1) | 1632 | 286 | 143 |
| 15 | 256 | byte (8) | dedicated | 6 (0) | 1401 | 100 | 100 |
| 15 | 256 | byte (8) | multiword | 7 (1) | 1401 | 100 | 100 |
| 15 | 256 | native (15) | dedicated | 6 (0) | 1644 | 294 | 147 |
| 15 | 256 | native (15) | multiword | 7 (1) | 1644 | 294 | 147 |
| 15 | 1024 | byte (8) | dedicated | 6 (0) | 1401 | 100 | 100 |
| 15 | 1024 | byte (8) | multiword | 7 (1) | 1401 | 100 | 100 |
| 15 | 1024 | native (15) | dedicated | 6 (0) | 1644 | 294 | 147 |
| 15 | 1024 | native (15) | multiword | 7 (1) | 1644 | 294 | 147 |
| 16 | 256 | byte (8) | dedicated | 3 (0) | 1102 | 100 | 100 |
| 16 | 256 | byte (8) | multiword | 4 (1) | 1102 | 100 | 100 |
| 16 | 256 | native (16) | dedicated | 3 (0) | 1102 | 200 | 100 |
| 16 | 256 | native (16) | multiword | 4 (1) | 1102 | 200 | 100 |
| 16 | 1024 | byte (8) | dedicated | 3 (0) | 1102 | 100 | 100 |
| 16 | 1024 | byte (8) | multiword | 4 (1) | 1102 | 100 | 100 |
| 16 | 1024 | native (16) | dedicated | 3 (0) | 1102 | 200 | 100 |
| 16 | 1024 | native (16) | multiword | 4 (1) | 1102 | 200 | 100 |
| 17 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 17 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 17 | 256 | native (17) | dedicated | 3 (0) | 1407 | 284 | 142 |
| 17 | 256 | native (17) | multiword | 4 (1) | 1407 | 284 | 142 |
| 17 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 17 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 17 | 1024 | native (17) | dedicated | 3 (0) | 1407 | 284 | 142 |
| 17 | 1024 | native (17) | multiword | 4 (1) | 1407 | 284 | 142 |
| 18 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 18 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 18 | 256 | native (18) | dedicated | 3 (0) | 1356 | 266 | 133 |
| 18 | 256 | native (18) | multiword | 4 (1) | 1356 | 266 | 133 |
| 18 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 18 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 18 | 1024 | native (18) | dedicated | 3 (0) | 1356 | 266 | 133 |
| 18 | 1024 | native (18) | multiword | 4 (1) | 1356 | 266 | 133 |
| 19 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 19 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 19 | 256 | native (19) | dedicated | 3 (0) | 1372 | 274 | 137 |
| 19 | 256 | native (19) | multiword | 4 (1) | 1372 | 274 | 137 |
| 19 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 19 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 19 | 1024 | native (19) | dedicated | 3 (0) | 1372 | 274 | 137 |
| 19 | 1024 | native (19) | multiword | 4 (1) | 1372 | 274 | 137 |
| 20 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 20 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 20 | 256 | native (20) | dedicated | 3 (0) | 1281 | 240 | 120 |
| 20 | 256 | native (20) | multiword | 4 (1) | 1281 | 240 | 120 |
| 20 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 20 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 20 | 1024 | native (20) | dedicated | 3 (0) | 1281 | 240 | 120 |
| 20 | 1024 | native (20) | multiword | 4 (1) | 1281 | 240 | 120 |
| 21 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 21 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 21 | 256 | native (21) | dedicated | 3 (0) | 1349 | 268 | 134 |
| 21 | 256 | native (21) | multiword | 4 (1) | 1349 | 268 | 134 |
| 21 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 21 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 21 | 1024 | native (21) | dedicated | 3 (0) | 1349 | 268 | 134 |
| 21 | 1024 | native (21) | multiword | 4 (1) | 1349 | 268 | 134 |
| 22 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 22 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 22 | 256 | native (22) | dedicated | 3 (0) | 1310 | 254 | 127 |
| 22 | 256 | native (22) | multiword | 4 (1) | 1310 | 254 | 127 |
| 22 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 22 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 22 | 1024 | native (22) | dedicated | 3 (0) | 1310 | 254 | 127 |
| 22 | 1024 | native (22) | multiword | 4 (1) | 1310 | 254 | 127 |
| 23 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 23 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 23 | 256 | native (23) | dedicated | 3 (0) | 1321 | 260 | 130 |
| 23 | 256 | native (23) | multiword | 4 (1) | 1321 | 260 | 130 |
| 23 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 23 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 23 | 1024 | native (23) | dedicated | 3 (0) | 1321 | 260 | 130 |
| 23 | 1024 | native (23) | multiword | 4 (1) | 1321 | 260 | 130 |
| 24 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 24 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 24 | 256 | native (24) | dedicated | 3 (0) | 1169 | 200 | 100 |
| 24 | 256 | native (24) | multiword | 4 (1) | 1169 | 200 | 100 |
| 24 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 24 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 24 | 1024 | native (24) | dedicated | 3 (0) | 1169 | 200 | 100 |
| 24 | 1024 | native (24) | multiword | 4 (1) | 1169 | 200 | 100 |
| 25 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 25 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 25 | 256 | native (25) | dedicated | 3 (0) | 1305 | 256 | 128 |
| 25 | 256 | native (25) | multiword | 4 (1) | 1305 | 256 | 128 |
| 25 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 25 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 25 | 1024 | native (25) | dedicated | 3 (0) | 1305 | 256 | 128 |
| 25 | 1024 | native (25) | multiword | 4 (1) | 1305 | 256 | 128 |
| 26 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 26 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 26 | 256 | native (26) | dedicated | 3 (0) | 1278 | 246 | 123 |
| 26 | 256 | native (26) | multiword | 4 (1) | 1278 | 246 | 123 |
| 26 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 26 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 26 | 1024 | native (26) | dedicated | 3 (0) | 1278 | 246 | 123 |
| 26 | 1024 | native (26) | multiword | 4 (1) | 1278 | 246 | 123 |
| 27 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 27 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 27 | 256 | native (27) | dedicated | 3 (0) | 1291 | 252 | 126 |
| 27 | 256 | native (27) | multiword | 4 (1) | 1291 | 252 | 126 |
| 27 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 27 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 27 | 1024 | native (27) | dedicated | 3 (0) | 1291 | 252 | 126 |
| 27 | 1024 | native (27) | multiword | 4 (1) | 1291 | 252 | 126 |
| 28 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 28 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 28 | 256 | native (28) | dedicated | 3 (0) | 1229 | 228 | 114 |
| 28 | 256 | native (28) | multiword | 4 (1) | 1229 | 228 | 114 |
| 28 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 28 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 28 | 1024 | native (28) | dedicated | 3 (0) | 1229 | 228 | 114 |
| 28 | 1024 | native (28) | multiword | 4 (1) | 1229 | 228 | 114 |
| 29 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 29 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 29 | 256 | native (29) | dedicated | 3 (0) | 1277 | 248 | 124 |
| 29 | 256 | native (29) | multiword | 4 (1) | 1277 | 248 | 124 |
| 29 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 29 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 29 | 1024 | native (29) | dedicated | 3 (0) | 1277 | 248 | 124 |
| 29 | 1024 | native (29) | multiword | 4 (1) | 1277 | 248 | 124 |
| 30 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 30 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 30 | 256 | native (30) | dedicated | 3 (0) | 1255 | 240 | 120 |
| 30 | 256 | native (30) | multiword | 4 (1) | 1255 | 240 | 120 |
| 30 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 30 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 30 | 1024 | native (30) | dedicated | 3 (0) | 1255 | 240 | 120 |
| 30 | 1024 | native (30) | multiword | 4 (1) | 1255 | 240 | 120 |
| 31 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 31 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 31 | 256 | native (31) | dedicated | 3 (0) | 1263 | 244 | 122 |
| 31 | 256 | native (31) | multiword | 4 (1) | 1263 | 244 | 122 |
| 31 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 31 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 31 | 1024 | native (31) | dedicated | 3 (0) | 1263 | 244 | 122 |
| 31 | 1024 | native (31) | multiword | 4 (1) | 1263 | 244 | 122 |
| 32 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 32 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 32 | 256 | native (32) | dedicated | 3 (0) | 1151 | 200 | 100 |
| 32 | 256 | native (32) | multiword | 4 (1) | 1151 | 200 | 100 |
| 32 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 32 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 32 | 1024 | native (32) | dedicated | 3 (0) | 1151 | 200 | 100 |
| 32 | 1024 | native (32) | multiword | 4 (1) | 1151 | 200 | 100 |
| 33 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 33 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 33 | 256 | native (33) | dedicated | 3 (0) | 1256 | 242 | 121 |
| 33 | 256 | native (33) | multiword | 4 (1) | 1256 | 242 | 121 |
| 33 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 33 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 33 | 1024 | native (33) | dedicated | 3 (0) | 1256 | 242 | 121 |
| 33 | 1024 | native (33) | multiword | 4 (1) | 1256 | 242 | 121 |
| 34 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 34 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 34 | 256 | native (34) | dedicated | 3 (0) | 1239 | 236 | 118 |
| 34 | 256 | native (34) | multiword | 4 (1) | 1239 | 236 | 118 |
| 34 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 34 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 34 | 1024 | native (34) | dedicated | 3 (0) | 1239 | 236 | 118 |
| 34 | 1024 | native (34) | multiword | 4 (1) | 1239 | 236 | 118 |
| 35 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 35 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 35 | 256 | native (35) | dedicated | 3 (0) | 1247 | 240 | 120 |
| 35 | 256 | native (35) | multiword | 4 (1) | 1247 | 240 | 120 |
| 35 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 35 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 35 | 1024 | native (35) | dedicated | 3 (0) | 1247 | 240 | 120 |
| 35 | 1024 | native (35) | multiword | 4 (1) | 1247 | 240 | 120 |
| 36 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 36 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 36 | 256 | native (36) | dedicated | 3 (0) | 1202 | 222 | 111 |
| 36 | 256 | native (36) | multiword | 4 (1) | 1202 | 222 | 111 |
| 36 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 36 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 36 | 1024 | native (36) | dedicated | 3 (0) | 1202 | 222 | 111 |
| 36 | 1024 | native (36) | multiword | 4 (1) | 1202 | 222 | 111 |
| 37 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 37 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 37 | 256 | native (37) | dedicated | 3 (0) | 1240 | 238 | 119 |
| 37 | 256 | native (37) | multiword | 4 (1) | 1240 | 238 | 119 |
| 37 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 37 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 37 | 1024 | native (37) | dedicated | 3 (0) | 1240 | 238 | 119 |
| 37 | 1024 | native (37) | multiword | 4 (1) | 1240 | 238 | 119 |
| 38 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 38 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 38 | 256 | native (38) | dedicated | 3 (0) | 1225 | 232 | 116 |
| 38 | 256 | native (38) | multiword | 4 (1) | 1225 | 232 | 116 |
| 38 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 38 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 38 | 1024 | native (38) | dedicated | 3 (0) | 1225 | 232 | 116 |
| 38 | 1024 | native (38) | multiword | 4 (1) | 1225 | 232 | 116 |
| 39 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 39 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 39 | 256 | native (39) | dedicated | 3 (0) | 1233 | 236 | 118 |
| 39 | 256 | native (39) | multiword | 4 (1) | 1233 | 236 | 118 |
| 39 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 39 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 39 | 1024 | native (39) | dedicated | 3 (0) | 1233 | 236 | 118 |
| 39 | 1024 | native (39) | multiword | 4 (1) | 1233 | 236 | 118 |
| 40 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 40 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 40 | 256 | native (40) | dedicated | 3 (0) | 1141 | 200 | 100 |
| 40 | 256 | native (40) | multiword | 4 (1) | 1141 | 200 | 100 |
| 40 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 40 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 40 | 1024 | native (40) | dedicated | 3 (0) | 1141 | 200 | 100 |
| 40 | 1024 | native (40) | multiword | 4 (1) | 1141 | 200 | 100 |
| 41 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 41 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 41 | 256 | native (41) | dedicated | 3 (0) | 1226 | 234 | 117 |
| 41 | 256 | native (41) | multiword | 4 (1) | 1226 | 234 | 117 |
| 41 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 41 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 41 | 1024 | native (41) | dedicated | 3 (0) | 1226 | 234 | 117 |
| 41 | 1024 | native (41) | multiword | 4 (1) | 1226 | 234 | 117 |
| 42 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 42 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 42 | 256 | native (42) | dedicated | 3 (0) | 1216 | 230 | 115 |
| 42 | 256 | native (42) | multiword | 4 (1) | 1216 | 230 | 115 |
| 42 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 42 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 42 | 1024 | native (42) | dedicated | 3 (0) | 1216 | 230 | 115 |
| 42 | 1024 | native (42) | multiword | 4 (1) | 1216 | 230 | 115 |
| 43 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 43 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 43 | 256 | native (43) | dedicated | 3 (0) | 1219 | 232 | 116 |
| 43 | 256 | native (43) | multiword | 4 (1) | 1219 | 232 | 116 |
| 43 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 43 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 43 | 1024 | native (43) | dedicated | 3 (0) | 1219 | 232 | 116 |
| 43 | 1024 | native (43) | multiword | 4 (1) | 1219 | 232 | 116 |
| 44 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 44 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 44 | 256 | native (44) | dedicated | 3 (0) | 1184 | 218 | 109 |
| 44 | 256 | native (44) | multiword | 4 (1) | 1184 | 218 | 109 |
| 44 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 44 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 44 | 1024 | native (44) | dedicated | 3 (0) | 1184 | 218 | 109 |
| 44 | 1024 | native (44) | multiword | 4 (1) | 1184 | 218 | 109 |
| 45 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 45 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 45 | 256 | native (45) | dedicated | 3 (0) | 1212 | 230 | 115 |
| 45 | 256 | native (45) | multiword | 4 (1) | 1212 | 230 | 115 |
| 45 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 45 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 45 | 1024 | native (45) | dedicated | 3 (0) | 1212 | 230 | 115 |
| 45 | 1024 | native (45) | multiword | 4 (1) | 1212 | 230 | 115 |
| 46 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 46 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 46 | 256 | native (46) | dedicated | 3 (0) | 1202 | 226 | 113 |
| 46 | 256 | native (46) | multiword | 4 (1) | 1202 | 226 | 113 |
| 46 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 46 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 46 | 1024 | native (46) | dedicated | 3 (0) | 1202 | 226 | 113 |
| 46 | 1024 | native (46) | multiword | 4 (1) | 1202 | 226 | 113 |
| 47 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 47 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 47 | 256 | native (47) | dedicated | 3 (0) | 1212 | 230 | 115 |
| 47 | 256 | native (47) | multiword | 4 (1) | 1212 | 230 | 115 |
| 47 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 47 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 47 | 1024 | native (47) | dedicated | 3 (0) | 1212 | 230 | 115 |
| 47 | 1024 | native (47) | multiword | 4 (1) | 1212 | 230 | 115 |
| 48 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 48 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 48 | 256 | native (48) | dedicated | 3 (0) | 1135 | 200 | 100 |
| 48 | 256 | native (48) | multiword | 4 (1) | 1135 | 200 | 100 |
| 48 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 48 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 48 | 1024 | native (48) | dedicated | 3 (0) | 1135 | 200 | 100 |
| 48 | 1024 | native (48) | multiword | 4 (1) | 1135 | 200 | 100 |
| 49 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 49 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 49 | 256 | native (49) | dedicated | 3 (0) | 1205 | 228 | 114 |
| 49 | 256 | native (49) | multiword | 4 (1) | 1205 | 228 | 114 |
| 49 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 49 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 49 | 1024 | native (49) | dedicated | 3 (0) | 1205 | 228 | 114 |
| 49 | 1024 | native (49) | multiword | 4 (1) | 1205 | 228 | 114 |
| 50 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 50 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 50 | 256 | native (50) | dedicated | 3 (0) | 1193 | 224 | 112 |
| 50 | 256 | native (50) | multiword | 4 (1) | 1193 | 224 | 112 |
| 50 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 50 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 50 | 1024 | native (50) | dedicated | 3 (0) | 1193 | 224 | 112 |
| 50 | 1024 | native (50) | multiword | 4 (1) | 1193 | 224 | 112 |
| 51 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 51 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 51 | 256 | native (51) | dedicated | 3 (0) | 1203 | 228 | 114 |
| 51 | 256 | native (51) | multiword | 4 (1) | 1203 | 228 | 114 |
| 51 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 51 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 51 | 1024 | native (51) | dedicated | 3 (0) | 1203 | 228 | 114 |
| 51 | 1024 | native (51) | multiword | 4 (1) | 1203 | 228 | 114 |
| 52 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 52 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 52 | 256 | native (52) | dedicated | 3 (0) | 1173 | 216 | 108 |
| 52 | 256 | native (52) | multiword | 4 (1) | 1173 | 216 | 108 |
| 52 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 52 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 52 | 1024 | native (52) | dedicated | 3 (0) | 1173 | 216 | 108 |
| 52 | 1024 | native (52) | multiword | 4 (1) | 1173 | 216 | 108 |
| 53 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 53 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 53 | 256 | native (53) | dedicated | 3 (0) | 1203 | 228 | 114 |
| 53 | 256 | native (53) | multiword | 4 (1) | 1203 | 228 | 114 |
| 53 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 53 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 53 | 1024 | native (53) | dedicated | 3 (0) | 1203 | 228 | 114 |
| 53 | 1024 | native (53) | multiword | 4 (1) | 1203 | 228 | 114 |
| 54 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 54 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 54 | 256 | native (54) | dedicated | 3 (0) | 1186 | 222 | 111 |
| 54 | 256 | native (54) | multiword | 4 (1) | 1186 | 222 | 111 |
| 54 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 54 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 54 | 1024 | native (54) | dedicated | 3 (0) | 1186 | 222 | 111 |
| 54 | 1024 | native (54) | multiword | 4 (1) | 1186 | 222 | 111 |
| 55 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 55 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 55 | 256 | native (55) | dedicated | 3 (0) | 1196 | 226 | 113 |
| 55 | 256 | native (55) | multiword | 4 (1) | 1196 | 226 | 113 |
| 55 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 55 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 55 | 1024 | native (55) | dedicated | 3 (0) | 1196 | 226 | 113 |
| 55 | 1024 | native (55) | multiword | 4 (1) | 1196 | 226 | 113 |
| 56 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 56 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 56 | 256 | native (56) | dedicated | 3 (0) | 1131 | 200 | 100 |
| 56 | 256 | native (56) | multiword | 4 (1) | 1131 | 200 | 100 |
| 56 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 56 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 56 | 1024 | native (56) | dedicated | 3 (0) | 1131 | 200 | 100 |
| 56 | 1024 | native (56) | multiword | 4 (1) | 1131 | 200 | 100 |
| 57 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 57 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 57 | 256 | native (57) | dedicated | 3 (0) | 1196 | 226 | 113 |
| 57 | 256 | native (57) | multiword | 4 (1) | 1196 | 226 | 113 |
| 57 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 57 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 57 | 1024 | native (57) | dedicated | 3 (0) | 1196 | 226 | 113 |
| 57 | 1024 | native (57) | multiword | 4 (1) | 1196 | 226 | 113 |
| 58 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 58 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 58 | 256 | native (58) | dedicated | 3 (0) | 1179 | 220 | 110 |
| 58 | 256 | native (58) | multiword | 4 (1) | 1179 | 220 | 110 |
| 58 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 58 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 58 | 1024 | native (58) | dedicated | 3 (0) | 1179 | 220 | 110 |
| 58 | 1024 | native (58) | multiword | 4 (1) | 1179 | 220 | 110 |
| 59 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 59 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 59 | 256 | native (59) | dedicated | 3 (0) | 1189 | 224 | 112 |
| 59 | 256 | native (59) | multiword | 4 (1) | 1189 | 224 | 112 |
| 59 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 59 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 59 | 1024 | native (59) | dedicated | 3 (0) | 1189 | 224 | 112 |
| 59 | 1024 | native (59) | multiword | 4 (1) | 1189 | 224 | 112 |
| 60 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 60 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 60 | 256 | native (60) | dedicated | 3 (0) | 1164 | 214 | 107 |
| 60 | 256 | native (60) | multiword | 4 (1) | 1164 | 214 | 107 |
| 60 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 60 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 60 | 1024 | native (60) | dedicated | 3 (0) | 1164 | 214 | 107 |
| 60 | 1024 | native (60) | multiword | 4 (1) | 1164 | 214 | 107 |
| 61 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 61 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 61 | 256 | native (61) | dedicated | 3 (0) | 1189 | 224 | 112 |
| 61 | 256 | native (61) | multiword | 4 (1) | 1189 | 224 | 112 |
| 61 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 61 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 61 | 1024 | native (61) | dedicated | 3 (0) | 1189 | 224 | 112 |
| 61 | 1024 | native (61) | multiword | 4 (1) | 1189 | 224 | 112 |
| 62 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 62 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 62 | 256 | native (62) | dedicated | 3 (0) | 1172 | 218 | 109 |
| 62 | 256 | native (62) | multiword | 4 (1) | 1172 | 218 | 109 |
| 62 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 62 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 62 | 1024 | native (62) | dedicated | 3 (0) | 1172 | 218 | 109 |
| 62 | 1024 | native (62) | multiword | 4 (1) | 1172 | 218 | 109 |
| 63 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 63 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 63 | 256 | native (63) | dedicated | 3 (0) | 1182 | 222 | 111 |
| 63 | 256 | native (63) | multiword | 4 (1) | 1182 | 222 | 111 |
| 63 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 63 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 63 | 1024 | native (63) | dedicated | 3 (0) | 1182 | 222 | 111 |
| 63 | 1024 | native (63) | multiword | 4 (1) | 1182 | 222 | 111 |
| 64 | 256 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 64 | 256 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 64 | 256 | native (64) | dedicated | 3 (0) | 1127 | 200 | 100 |
| 64 | 256 | native (64) | multiword | 4 (1) | 1127 | 200 | 100 |
| 64 | 1024 | byte (8) | dedicated | 3 (0) | 1201 | 100 | 100 |
| 64 | 1024 | byte (8) | multiword | 4 (1) | 1201 | 100 | 100 |
| 64 | 1024 | native (64) | dedicated | 3 (0) | 1127 | 200 | 100 |
| 64 | 1024 | native (64) | multiword | 4 (1) | 1127 | 200 | 100 |

## Runtime-count stream loops

488 images executed 4,392 cases of the [runtime-count C program](../benchmarks/stream_loop.c). The first peripheral byte specifies how many samples follow. Input events, the returned sum, every RAM byte and padding were checked for every case. For each length, sample i equals (13 × i + floor(i / 7)) modulo 32. Length → verified output: 0 → 0, 1 → 0, 16 → 227, 31 → 467, 32 → 490, 99 → 1506, 100 → 1527, 101 → 1529, 255 → 3891.

Each row compares the fixed program and runtime loop on the same 100 samples. The loop additionally reads one length byte. Stored instructions and encoded bytes describe program storage. Cycles count executed instructions at one assumed tick each. R/W counts external RAM word reads/writes. See the [ISA, register roles, encoding and listing command](../README.md#runtime-count-stream-loops).

| Core bits | RAM bytes | Memory (bits) | Pointer | Loop registers (pointer subset) | Stored instructions fixed / loop | Encoded bytes fixed / loop | Cycles fixed / loop | Loop R/W |
|---:|---:|---|---|---|---|---|---|---|
| 4 | 256 | byte (8) | dedicated | 11 (0) | 2104 / 55 | 6712 / 169 | 2104 / 2340 | 100 / 100 |
| 4 | 256 | byte (8) | multiword | 13 (2) | 2116 / 57 | 6934 / 175 | 2116 / 2540 | 100 / 100 |
| 4 | 256 | native (4) | dedicated | 11 (0) | 2506 / 61 | 7118 / 179 | 2506 / 2742 | 200 / 200 |
| 4 | 256 | native (4) | multiword | 14 (3) | 2530 / 69 | 7564 / 199 | 2530 / 3542 | 200 / 200 |
| 4 | 1024 | byte (8) | dedicated | 11 (0) | 2106 / 57 | 6718 / 175 | 2106 / 2342 | 100 / 100 |
| 4 | 1024 | byte (8) | multiword | 14 (3) | 2118 / 61 | 6940 / 185 | 2118 / 2742 | 100 / 100 |
| 4 | 1024 | native (4) | dedicated | 11 (0) | 2506 / 61 | 7118 / 179 | 2506 / 2742 | 200 / 200 |
| 4 | 1024 | native (4) | multiword | 14 (3) | 2530 / 69 | 7564 / 199 | 2530 / 3542 | 200 / 200 |
| 5 | 256 | byte (8) | dedicated | 11 (0) | 2203 / 56 | 7009 / 172 | 2203 / 2434 | 100 / 100 |
| 5 | 256 | byte (8) | multiword | 13 (2) | 2209 / 58 | 7219 / 178 | 2209 / 2634 | 100 / 100 |
| 5 | 256 | native (5) | dedicated | 11 (0) | 3003 / 208 | 8769 / 616 | 3003 / 3234 | 400 / 240 |
| 5 | 256 | native (5) | multiword | 13 (2) | 3011 / 224 | 9103 / 666 | 3011 / 3554 | 400 / 240 |
| 5 | 1024 | byte (8) | dedicated | 11 (0) | 2203 / 56 | 7009 / 172 | 2203 / 2434 | 100 / 100 |
| 5 | 1024 | byte (8) | multiword | 13 (2) | 2209 / 58 | 7219 / 178 | 2209 / 2634 | 100 / 100 |
| 5 | 1024 | native (5) | dedicated | 11 (0) | 3005 / 210 | 8775 / 622 | 3005 / 3236 | 400 / 240 |
| 5 | 1024 | native (5) | multiword | 14 (3) | 3013 / 242 | 9109 / 704 | 3013 / 3876 | 400 / 240 |
| 6 | 256 | byte (8) | dedicated | 10 (0) | 2003 / 53 | 6309 / 161 | 2003 / 2328 | 100 / 100 |
| 6 | 256 | byte (8) | multiword | 12 (2) | 2005 / 55 | 6511 / 167 | 2005 / 2528 | 100 / 100 |
| 6 | 256 | native (6) | dedicated | 10 (0) | 2536 / 123 | 7370 / 357 | 2536 / 2859 | 333 / 200 |
| 6 | 256 | native (6) | multiword | 12 (2) | 2540 / 131 | 7644 / 381 | 2540 / 3125 | 333 / 200 |
| 6 | 1024 | byte (8) | dedicated | 10 (0) | 2003 / 53 | 6309 / 161 | 2003 / 2328 | 100 / 100 |
| 6 | 1024 | byte (8) | multiword | 12 (2) | 2005 / 55 | 6511 / 167 | 2005 / 2528 | 100 / 100 |
| 6 | 1024 | native (6) | dedicated | 10 (0) | 2536 / 123 | 7370 / 357 | 2536 / 2859 | 333 / 200 |
| 6 | 1024 | native (6) | multiword | 12 (2) | 2540 / 131 | 7644 / 381 | 2540 / 3125 | 333 / 200 |
| 7 | 256 | byte (8) | dedicated | 10 (0) | 2003 / 53 | 6309 / 161 | 2003 / 2326 | 100 / 100 |
| 7 | 256 | byte (8) | multiword | 12 (2) | 2003 / 55 | 6507 / 167 | 2003 / 2526 | 100 / 100 |
| 7 | 256 | native (7) | dedicated | 10 (0) | 2574 / 255 | 7560 / 765 | 2574 / 2895 | 371 / 200 |
| 7 | 256 | native (7) | multiword | 12 (2) | 2574 / 271 | 7788 / 821 | 2574 / 3123 | 371 / 200 |
| 7 | 1024 | byte (8) | dedicated | 10 (0) | 2003 / 53 | 6309 / 161 | 2003 / 2326 | 100 / 100 |
| 7 | 1024 | byte (8) | multiword | 12 (2) | 2003 / 55 | 6507 / 167 | 2003 / 2526 | 100 / 100 |
| 7 | 1024 | native (7) | dedicated | 10 (0) | 2574 / 255 | 7560 / 765 | 2574 / 2895 | 371 / 200 |
| 7 | 1024 | native (7) | multiword | 12 (2) | 2574 / 271 | 7788 / 821 | 2574 / 3123 | 371 / 200 |
| 8 | 256 | byte (8) | dedicated | 6 (0) | 1302 / 34 | 3606 / 94 | 1302 / 1517 | 100 / 100 |
| 8 | 256 | byte (8) | multiword | 7 (1) | 1302 / 34 | 3804 / 96 | 1302 / 1517 | 100 / 100 |
| 8 | 256 | native (8) | dedicated | 6 (0) | 1302 / 34 | 3606 / 94 | 1302 / 1517 | 100 / 100 |
| 8 | 256 | native (8) | multiword | 7 (1) | 1302 / 34 | 3804 / 96 | 1302 / 1517 | 100 / 100 |
| 8 | 1024 | byte (8) | dedicated | 6 (0) | 1304 / 36 | 3612 / 100 | 1304 / 1519 | 100 / 100 |
| 8 | 1024 | byte (8) | multiword | 8 (2) | 1304 / 38 | 3810 / 106 | 1304 / 1719 | 100 / 100 |
| 8 | 1024 | native (8) | dedicated | 6 (0) | 1304 / 36 | 3612 / 100 | 1304 / 1519 | 100 / 100 |
| 8 | 1024 | native (8) | multiword | 8 (2) | 1304 / 38 | 3810 / 106 | 1304 / 1719 | 100 / 100 |
| 9 | 256 | byte (8) | dedicated | 6 (0) | 1401 / 35 | 3903 / 97 | 1401 / 1617 | 100 / 100 |
| 9 | 256 | byte (8) | multiword | 7 (1) | 1401 / 35 | 4101 / 99 | 1401 / 1617 | 100 / 100 |
| 9 | 256 | native (9) | dedicated | 6 (0) | 1864 / 221 | 4982 / 604 | 1864 / 2078 | 354 / 177 |
| 9 | 256 | native (9) | multiword | 7 (1) | 1864 / 221 | 5158 / 620 | 1864 / 2078 | 354 / 177 |
| 9 | 1024 | byte (8) | dedicated | 6 (0) | 1403 / 37 | 3909 / 103 | 1403 / 1619 | 100 / 100 |
| 9 | 1024 | byte (8) | multiword | 8 (2) | 1403 / 39 | 4107 / 109 | 1403 / 1819 | 100 / 100 |
| 9 | 1024 | native (9) | dedicated | 6 (0) | 1866 / 223 | 4988 / 610 | 1866 / 2080 | 354 / 177 |
| 9 | 1024 | native (9) | multiword | 8 (2) | 1866 / 239 | 5164 / 659 | 1866 / 2256 | 354 / 177 |
| 10 | 256 | byte (8) | dedicated | 6 (0) | 1401 / 35 | 3903 / 97 | 1401 / 1617 | 100 / 100 |
| 10 | 256 | byte (8) | multiword | 7 (1) | 1401 / 35 | 4101 / 99 | 1401 / 1617 | 100 / 100 |
| 10 | 256 | native (10) | dedicated | 6 (0) | 1761 / 125 | 4743 / 335 | 1761 / 1977 | 320 / 160 |
| 10 | 256 | native (10) | multiword | 7 (1) | 1761 / 125 | 4901 / 343 | 1761 / 1977 | 320 / 160 |
| 10 | 1024 | byte (8) | dedicated | 6 (0) | 1401 / 35 | 3903 / 97 | 1401 / 1617 | 100 / 100 |
| 10 | 1024 | byte (8) | multiword | 7 (1) | 1401 / 35 | 4101 / 99 | 1401 / 1617 | 100 / 100 |
| 10 | 1024 | native (10) | dedicated | 6 (0) | 1761 / 125 | 4743 / 335 | 1761 / 1977 | 320 / 160 |
| 10 | 1024 | native (10) | multiword | 7 (1) | 1761 / 125 | 4901 / 343 | 1761 / 1977 | 320 / 160 |
| 11 | 256 | byte (8) | dedicated | 6 (0) | 1401 / 35 | 3903 / 97 | 1401 / 1617 | 100 / 100 |
| 11 | 256 | byte (8) | multiword | 7 (1) | 1401 / 35 | 4101 / 99 | 1401 / 1617 | 100 / 100 |
| 11 | 256 | native (11) | dedicated | 6 (0) | 1762 / 255 | 4768 / 707 | 1762 / 1976 | 326 / 163 |
| 11 | 256 | native (11) | multiword | 7 (1) | 1762 / 255 | 4912 / 723 | 1762 / 1976 | 326 / 163 |
| 11 | 1024 | byte (8) | dedicated | 6 (0) | 1401 / 35 | 3903 / 97 | 1401 / 1617 | 100 / 100 |
| 11 | 1024 | byte (8) | multiword | 7 (1) | 1401 / 35 | 4101 / 99 | 1401 / 1617 | 100 / 100 |
| 11 | 1024 | native (11) | dedicated | 6 (0) | 1762 / 255 | 4768 / 707 | 1762 / 1976 | 326 / 163 |
| 11 | 1024 | native (11) | multiword | 7 (1) | 1762 / 255 | 4912 / 723 | 1762 / 1976 | 326 / 163 |
| 12 | 256 | byte (8) | dedicated | 6 (0) | 1401 / 35 | 3903 / 97 | 1401 / 1617 | 100 / 100 |
| 12 | 256 | byte (8) | multiword | 7 (1) | 1401 / 35 | 4101 / 99 | 1401 / 1617 | 100 / 100 |
| 12 | 256 | native (12) | dedicated | 6 (0) | 1600 / 77 | 4366 / 209 | 1600 / 1814 | 266 / 133 |
| 12 | 256 | native (12) | multiword | 7 (1) | 1600 / 77 | 4498 / 213 | 1600 / 1814 | 266 / 133 |
| 12 | 1024 | byte (8) | dedicated | 6 (0) | 1401 / 35 | 3903 / 97 | 1401 / 1617 | 100 / 100 |
| 12 | 1024 | byte (8) | multiword | 7 (1) | 1401 / 35 | 4101 / 99 | 1401 / 1617 | 100 / 100 |
| 12 | 1024 | native (12) | dedicated | 6 (0) | 1600 / 77 | 4366 / 209 | 1600 / 1814 | 266 / 133 |
| 12 | 1024 | native (12) | multiword | 7 (1) | 1600 / 77 | 4498 / 213 | 1600 / 1814 | 266 / 133 |
| 13 | 256 | byte (8) | dedicated | 6 (0) | 1401 / 35 | 3903 / 97 | 1401 / 1617 | 100 / 100 |
| 13 | 256 | byte (8) | multiword | 7 (1) | 1401 / 35 | 4101 / 99 | 1401 / 1617 | 100 / 100 |
| 13 | 256 | native (13) | dedicated | 6 (0) | 1695 / 289 | 4629 / 822 | 1695 / 1909 | 308 / 154 |
| 13 | 256 | native (13) | multiword | 7 (1) | 1695 / 289 | 4751 / 838 | 1695 / 1909 | 308 / 154 |
| 13 | 1024 | byte (8) | dedicated | 6 (0) | 1401 / 35 | 3903 / 97 | 1401 / 1617 | 100 / 100 |
| 13 | 1024 | byte (8) | multiword | 7 (1) | 1401 / 35 | 4101 / 99 | 1401 / 1617 | 100 / 100 |
| 13 | 1024 | native (13) | dedicated | 6 (0) | 1695 / 289 | 4629 / 822 | 1695 / 1909 | 308 / 154 |
| 13 | 1024 | native (13) | multiword | 7 (1) | 1695 / 289 | 4751 / 838 | 1695 / 1909 | 308 / 154 |
| 14 | 256 | byte (8) | dedicated | 6 (0) | 1401 / 35 | 3903 / 97 | 1401 / 1617 | 100 / 100 |
| 14 | 256 | byte (8) | multiword | 7 (1) | 1401 / 35 | 4101 / 99 | 1401 / 1617 | 100 / 100 |
| 14 | 256 | native (14) | dedicated | 6 (0) | 1632 / 159 | 4478 / 441 | 1632 / 1846 | 286 / 143 |
| 14 | 256 | native (14) | multiword | 7 (1) | 1632 / 159 | 4592 / 449 | 1632 / 1846 | 286 / 143 |
| 14 | 1024 | byte (8) | dedicated | 6 (0) | 1401 / 35 | 3903 / 97 | 1401 / 1617 | 100 / 100 |
| 14 | 1024 | byte (8) | multiword | 7 (1) | 1401 / 35 | 4101 / 99 | 1401 / 1617 | 100 / 100 |
| 14 | 1024 | native (14) | dedicated | 6 (0) | 1632 / 159 | 4478 / 441 | 1632 / 1846 | 286 / 143 |
| 14 | 1024 | native (14) | multiword | 7 (1) | 1632 / 159 | 4592 / 449 | 1632 / 1846 | 286 / 143 |
| 15 | 256 | byte (8) | dedicated | 6 (0) | 1401 / 35 | 3903 / 97 | 1401 / 1617 | 100 / 100 |
| 15 | 256 | byte (8) | multiword | 7 (1) | 1401 / 35 | 4101 / 99 | 1401 / 1617 | 100 / 100 |
| 15 | 256 | native (15) | dedicated | 6 (0) | 1644 / 323 | 4522 / 925 | 1644 / 1858 | 294 / 147 |
| 15 | 256 | native (15) | multiword | 7 (1) | 1644 / 323 | 4628 / 941 | 1644 / 1858 | 294 / 147 |
| 15 | 1024 | byte (8) | dedicated | 6 (0) | 1401 / 35 | 3903 / 97 | 1401 / 1617 | 100 / 100 |
| 15 | 1024 | byte (8) | multiword | 7 (1) | 1401 / 35 | 4101 / 99 | 1401 / 1617 | 100 / 100 |
| 15 | 1024 | native (15) | dedicated | 6 (0) | 1644 / 323 | 4522 / 925 | 1644 / 1858 | 294 / 147 |
| 15 | 1024 | native (15) | multiword | 7 (1) | 1644 / 323 | 4628 / 941 | 1644 / 1858 | 294 / 147 |
| 16 | 256 | byte (8) | dedicated | 5 (0) | 1102 / 31 | 2906 / 83 | 1102 / 1415 | 100 / 100 |
| 16 | 256 | byte (8) | multiword | 6 (1) | 1102 / 31 | 3104 / 85 | 1102 / 1415 | 100 / 100 |
| 16 | 256 | native (16) | dedicated | 5 (0) | 1102 / 47 | 2906 / 125 | 1102 / 1415 | 200 / 100 |
| 16 | 256 | native (16) | multiword | 6 (1) | 1102 / 47 | 3004 / 127 | 1102 / 1415 | 200 / 100 |
| 16 | 1024 | byte (8) | dedicated | 5 (0) | 1102 / 31 | 2906 / 83 | 1102 / 1415 | 100 / 100 |
| 16 | 1024 | byte (8) | multiword | 6 (1) | 1102 / 31 | 3104 / 85 | 1102 / 1415 | 100 / 100 |
| 16 | 1024 | native (16) | dedicated | 5 (0) | 1102 / 47 | 2906 / 125 | 1102 / 1415 | 200 / 100 |
| 16 | 1024 | native (16) | multiword | 6 (1) | 1102 / 47 | 3004 / 127 | 1102 / 1415 | 200 / 100 |
| 17 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 17 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 17 | 256 | native (17) | dedicated | 5 (0) | 1407 / 338 | 3943 / 988 | 1407 / 1719 | 284 / 142 |
| 17 | 256 | native (17) | multiword | 6 (1) | 1407 / 338 | 4037 / 1004 | 1407 / 1719 | 284 / 142 |
| 17 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 17 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 17 | 1024 | native (17) | dedicated | 5 (0) | 1407 / 338 | 3943 / 988 | 1407 / 1719 | 284 / 142 |
| 17 | 1024 | native (17) | multiword | 6 (1) | 1407 / 338 | 4037 / 1004 | 1407 / 1719 | 284 / 142 |
| 18 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 18 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 18 | 256 | native (18) | dedicated | 5 (0) | 1356 / 182 | 3820 / 517 | 1356 / 1668 | 266 / 133 |
| 18 | 256 | native (18) | multiword | 6 (1) | 1356 / 182 | 3908 / 525 | 1356 / 1668 | 266 / 133 |
| 18 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 18 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 18 | 1024 | native (18) | dedicated | 5 (0) | 1356 / 182 | 3820 / 517 | 1356 / 1668 | 266 / 133 |
| 18 | 1024 | native (18) | multiword | 6 (1) | 1356 / 182 | 3908 / 525 | 1356 / 1668 | 266 / 133 |
| 19 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 19 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 19 | 256 | native (19) | dedicated | 5 (0) | 1372 / 370 | 3868 / 1088 | 1372 / 1684 | 274 / 137 |
| 19 | 256 | native (19) | multiword | 6 (1) | 1372 / 370 | 3952 / 1104 | 1372 / 1684 | 274 / 137 |
| 19 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 19 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 19 | 1024 | native (19) | dedicated | 5 (0) | 1372 / 370 | 3868 / 1088 | 1372 / 1684 | 274 / 137 |
| 19 | 1024 | native (19) | multiword | 6 (1) | 1372 / 370 | 3952 / 1104 | 1372 / 1684 | 274 / 137 |
| 20 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 20 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 20 | 256 | native (20) | dedicated | 5 (0) | 1281 / 104 | 3641 / 288 | 1281 / 1595 | 240 / 120 |
| 20 | 256 | native (20) | multiword | 6 (1) | 1281 / 104 | 3719 / 292 | 1281 / 1595 | 240 / 120 |
| 20 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 20 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 20 | 1024 | native (20) | dedicated | 5 (0) | 1281 / 104 | 3641 / 288 | 1281 / 1595 | 240 / 120 |
| 20 | 1024 | native (20) | multiword | 6 (1) | 1281 / 104 | 3719 / 292 | 1281 / 1595 | 240 / 120 |
| 21 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 21 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 21 | 256 | native (21) | dedicated | 5 (0) | 1349 / 402 | 3821 / 1187 | 1349 / 1661 | 268 / 134 |
| 21 | 256 | native (21) | multiword | 6 (1) | 1349 / 402 | 3897 / 1203 | 1349 / 1661 | 268 / 134 |
| 21 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 21 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 21 | 1024 | native (21) | dedicated | 5 (0) | 1349 / 402 | 3821 / 1187 | 1349 / 1661 | 268 / 134 |
| 21 | 1024 | native (21) | multiword | 6 (1) | 1349 / 402 | 3897 / 1203 | 1349 / 1661 | 268 / 134 |
| 22 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 22 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 22 | 256 | native (22) | dedicated | 5 (0) | 1310 / 214 | 3726 / 615 | 1310 / 1622 | 254 / 127 |
| 22 | 256 | native (22) | multiword | 6 (1) | 1310 / 214 | 3798 / 623 | 1310 / 1622 | 254 / 127 |
| 22 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 22 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 22 | 1024 | native (22) | dedicated | 5 (0) | 1310 / 214 | 3726 / 615 | 1310 / 1622 | 254 / 127 |
| 22 | 1024 | native (22) | multiword | 6 (1) | 1310 / 214 | 3798 / 623 | 1310 / 1622 | 254 / 127 |
| 23 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 23 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 23 | 256 | native (23) | dedicated | 5 (0) | 1321 / 434 | 3761 / 1287 | 1321 / 1633 | 260 / 130 |
| 23 | 256 | native (23) | multiword | 6 (1) | 1321 / 434 | 3829 / 1303 | 1321 / 1633 | 260 / 130 |
| 23 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 23 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 23 | 1024 | native (23) | dedicated | 5 (0) | 1321 / 434 | 3761 / 1287 | 1321 / 1633 | 260 / 130 |
| 23 | 1024 | native (23) | multiword | 6 (1) | 1321 / 434 | 3829 / 1303 | 1321 / 1633 | 260 / 130 |
| 24 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 24 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 24 | 256 | native (24) | dedicated | 5 (0) | 1169 / 65 | 3369 / 181 | 1169 / 1481 | 200 / 100 |
| 24 | 256 | native (24) | multiword | 6 (1) | 1169 / 65 | 3435 / 183 | 1169 / 1481 | 200 / 100 |
| 24 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 24 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 24 | 1024 | native (24) | dedicated | 5 (0) | 1169 / 65 | 3369 / 181 | 1169 / 1481 | 200 / 100 |
| 24 | 1024 | native (24) | multiword | 6 (1) | 1169 / 65 | 3435 / 183 | 1169 / 1481 | 200 / 100 |
| 25 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 25 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 25 | 256 | native (25) | dedicated | 5 (0) | 1305 / 466 | 3729 / 1387 | 1305 / 1619 | 256 / 128 |
| 25 | 256 | native (25) | multiword | 6 (1) | 1305 / 466 | 3791 / 1403 | 1305 / 1619 | 256 / 128 |
| 25 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 25 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 25 | 1024 | native (25) | dedicated | 5 (0) | 1305 / 466 | 3729 / 1387 | 1305 / 1619 | 256 / 128 |
| 25 | 1024 | native (25) | multiword | 6 (1) | 1305 / 466 | 3791 / 1403 | 1305 / 1619 | 256 / 128 |
| 26 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 26 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 26 | 256 | native (26) | dedicated | 5 (0) | 1278 / 246 | 3662 / 714 | 1278 / 1590 | 246 / 123 |
| 26 | 256 | native (26) | multiword | 6 (1) | 1278 / 246 | 3722 / 722 | 1278 / 1590 | 246 / 123 |
| 26 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 26 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 26 | 1024 | native (26) | dedicated | 5 (0) | 1278 / 246 | 3662 / 714 | 1278 / 1590 | 246 / 123 |
| 26 | 1024 | native (26) | multiword | 6 (1) | 1278 / 246 | 3722 / 722 | 1278 / 1590 | 246 / 123 |
| 27 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 27 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 27 | 256 | native (27) | dedicated | 5 (0) | 1291 / 498 | 3699 / 1487 | 1291 / 1603 | 252 / 126 |
| 27 | 256 | native (27) | multiword | 6 (1) | 1291 / 498 | 3757 / 1503 | 1291 / 1603 | 252 / 126 |
| 27 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 27 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 27 | 1024 | native (27) | dedicated | 5 (0) | 1291 / 498 | 3699 / 1487 | 1291 / 1603 | 252 / 126 |
| 27 | 1024 | native (27) | multiword | 6 (1) | 1291 / 498 | 3757 / 1503 | 1291 / 1603 | 252 / 126 |
| 28 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 28 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 28 | 256 | native (28) | dedicated | 5 (0) | 1229 / 136 | 3541 / 388 | 1229 / 1541 | 228 / 114 |
| 28 | 256 | native (28) | multiword | 6 (1) | 1229 / 136 | 3597 / 392 | 1229 / 1541 | 228 / 114 |
| 28 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 28 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 28 | 1024 | native (28) | dedicated | 5 (0) | 1229 / 136 | 3541 / 388 | 1229 / 1541 | 228 / 114 |
| 28 | 1024 | native (28) | multiword | 6 (1) | 1229 / 136 | 3597 / 392 | 1229 / 1541 | 228 / 114 |
| 29 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 29 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 29 | 256 | native (29) | dedicated | 5 (0) | 1277 / 530 | 3669 / 1587 | 1277 / 1589 | 248 / 124 |
| 29 | 256 | native (29) | multiword | 6 (1) | 1277 / 530 | 3723 / 1603 | 1277 / 1589 | 248 / 124 |
| 29 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 29 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 29 | 1024 | native (29) | dedicated | 5 (0) | 1277 / 530 | 3669 / 1587 | 1277 / 1589 | 248 / 124 |
| 29 | 1024 | native (29) | multiword | 6 (1) | 1277 / 530 | 3723 / 1603 | 1277 / 1589 | 248 / 124 |
| 30 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 30 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 30 | 256 | native (30) | dedicated | 5 (0) | 1255 / 278 | 3615 / 827 | 1255 / 1567 | 240 / 120 |
| 30 | 256 | native (30) | multiword | 6 (1) | 1255 / 278 | 3667 / 835 | 1255 / 1567 | 240 / 120 |
| 30 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 30 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 30 | 1024 | native (30) | dedicated | 5 (0) | 1255 / 278 | 3615 / 827 | 1255 / 1567 | 240 / 120 |
| 30 | 1024 | native (30) | multiword | 6 (1) | 1255 / 278 | 3667 / 835 | 1255 / 1567 | 240 / 120 |
| 31 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 31 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 31 | 256 | native (31) | dedicated | 5 (0) | 1263 / 562 | 3639 / 1687 | 1263 / 1575 | 244 / 122 |
| 31 | 256 | native (31) | multiword | 6 (1) | 1263 / 562 | 3689 / 1703 | 1263 / 1575 | 244 / 122 |
| 31 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 31 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 31 | 1024 | native (31) | dedicated | 5 (0) | 1263 / 562 | 3639 / 1687 | 1263 / 1575 | 244 / 122 |
| 31 | 1024 | native (31) | multiword | 6 (1) | 1263 / 562 | 3689 / 1703 | 1263 / 1575 | 244 / 122 |
| 32 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 32 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 32 | 256 | native (32) | dedicated | 5 (0) | 1151 / 81 | 3351 / 227 | 1151 / 1465 | 200 / 100 |
| 32 | 256 | native (32) | multiword | 6 (1) | 1151 / 81 | 3399 / 229 | 1151 / 1465 | 200 / 100 |
| 32 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 32 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 32 | 1024 | native (32) | dedicated | 5 (0) | 1151 / 81 | 3351 / 227 | 1151 / 1465 | 200 / 100 |
| 32 | 1024 | native (32) | multiword | 6 (1) | 1151 / 81 | 3399 / 229 | 1151 / 1465 | 200 / 100 |
| 33 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 33 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 33 | 256 | native (33) | dedicated | 5 (0) | 1256 / 594 | 3624 / 1787 | 1256 / 1568 | 242 / 121 |
| 33 | 256 | native (33) | multiword | 6 (1) | 1256 / 594 | 3672 / 1803 | 1256 / 1568 | 242 / 121 |
| 33 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 33 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 33 | 1024 | native (33) | dedicated | 5 (0) | 1256 / 594 | 3624 / 1787 | 1256 / 1568 | 242 / 121 |
| 33 | 1024 | native (33) | multiword | 6 (1) | 1256 / 594 | 3672 / 1803 | 1256 / 1568 | 242 / 121 |
| 34 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 34 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 34 | 256 | native (34) | dedicated | 5 (0) | 1239 / 310 | 3583 / 927 | 1239 / 1551 | 236 / 118 |
| 34 | 256 | native (34) | multiword | 6 (1) | 1239 / 310 | 3629 / 935 | 1239 / 1551 | 236 / 118 |
| 34 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 34 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 34 | 1024 | native (34) | dedicated | 5 (0) | 1239 / 310 | 3583 / 927 | 1239 / 1551 | 236 / 118 |
| 34 | 1024 | native (34) | multiword | 6 (1) | 1239 / 310 | 3629 / 935 | 1239 / 1551 | 236 / 118 |
| 35 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 35 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 35 | 256 | native (35) | dedicated | 5 (0) | 1247 / 626 | 3607 / 1887 | 1247 / 1559 | 240 / 120 |
| 35 | 256 | native (35) | multiword | 6 (1) | 1247 / 626 | 3651 / 1903 | 1247 / 1559 | 240 / 120 |
| 35 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 35 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 35 | 1024 | native (35) | dedicated | 5 (0) | 1247 / 626 | 3607 / 1887 | 1247 / 1559 | 240 / 120 |
| 35 | 1024 | native (35) | multiword | 6 (1) | 1247 / 626 | 3651 / 1903 | 1247 / 1559 | 240 / 120 |
| 36 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 36 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 36 | 256 | native (36) | dedicated | 5 (0) | 1202 / 168 | 3490 / 486 | 1202 / 1514 | 222 / 111 |
| 36 | 256 | native (36) | multiword | 6 (1) | 1202 / 168 | 3534 / 490 | 1202 / 1514 | 222 / 111 |
| 36 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 36 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 36 | 1024 | native (36) | dedicated | 5 (0) | 1202 / 168 | 3490 / 486 | 1202 / 1514 | 222 / 111 |
| 36 | 1024 | native (36) | multiword | 6 (1) | 1202 / 168 | 3534 / 490 | 1202 / 1514 | 222 / 111 |
| 37 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 37 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 37 | 256 | native (37) | dedicated | 5 (0) | 1240 / 658 | 3592 / 1987 | 1240 / 1552 | 238 / 119 |
| 37 | 256 | native (37) | multiword | 6 (1) | 1240 / 658 | 3634 / 2003 | 1240 / 1552 | 238 / 119 |
| 37 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 37 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 37 | 1024 | native (37) | dedicated | 5 (0) | 1240 / 658 | 3592 / 1987 | 1240 / 1552 | 238 / 119 |
| 37 | 1024 | native (37) | multiword | 6 (1) | 1240 / 658 | 3634 / 2003 | 1240 / 1552 | 238 / 119 |
| 38 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 38 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 38 | 256 | native (38) | dedicated | 5 (0) | 1225 / 342 | 3553 / 1026 | 1225 / 1537 | 232 / 116 |
| 38 | 256 | native (38) | multiword | 6 (1) | 1225 / 342 | 3595 / 1034 | 1225 / 1537 | 232 / 116 |
| 38 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 38 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 38 | 1024 | native (38) | dedicated | 5 (0) | 1225 / 342 | 3553 / 1026 | 1225 / 1537 | 232 / 116 |
| 38 | 1024 | native (38) | multiword | 6 (1) | 1225 / 342 | 3595 / 1034 | 1225 / 1537 | 232 / 116 |
| 39 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 39 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 39 | 256 | native (39) | dedicated | 5 (0) | 1233 / 690 | 3577 / 2086 | 1233 / 1545 | 236 / 118 |
| 39 | 256 | native (39) | multiword | 6 (1) | 1233 / 690 | 3617 / 2102 | 1233 / 1545 | 236 / 118 |
| 39 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 39 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 39 | 1024 | native (39) | dedicated | 5 (0) | 1233 / 690 | 3577 / 2086 | 1233 / 1545 | 236 / 118 |
| 39 | 1024 | native (39) | multiword | 6 (1) | 1233 / 690 | 3617 / 2102 | 1233 / 1545 | 236 / 118 |
| 40 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 40 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 40 | 256 | native (40) | dedicated | 5 (0) | 1141 / 97 | 3341 / 273 | 1141 / 1455 | 200 / 100 |
| 40 | 256 | native (40) | multiword | 6 (1) | 1141 / 97 | 3379 / 275 | 1141 / 1455 | 200 / 100 |
| 40 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 40 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 40 | 1024 | native (40) | dedicated | 5 (0) | 1141 / 97 | 3341 / 273 | 1141 / 1455 | 200 / 100 |
| 40 | 1024 | native (40) | multiword | 6 (1) | 1141 / 97 | 3379 / 275 | 1141 / 1455 | 200 / 100 |
| 41 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 41 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 41 | 256 | native (41) | dedicated | 5 (0) | 1226 / 722 | 3562 / 2186 | 1226 / 1538 | 234 / 117 |
| 41 | 256 | native (41) | multiword | 6 (1) | 1226 / 722 | 3600 / 2202 | 1226 / 1538 | 234 / 117 |
| 41 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 41 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 41 | 1024 | native (41) | dedicated | 5 (0) | 1226 / 722 | 3562 / 2186 | 1226 / 1538 | 234 / 117 |
| 41 | 1024 | native (41) | multiword | 6 (1) | 1226 / 722 | 3600 / 2202 | 1226 / 1538 | 234 / 117 |
| 42 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 42 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 42 | 256 | native (42) | dedicated | 5 (0) | 1216 / 374 | 3536 / 1126 | 1216 / 1528 | 230 / 115 |
| 42 | 256 | native (42) | multiword | 6 (1) | 1216 / 374 | 3574 / 1134 | 1216 / 1528 | 230 / 115 |
| 42 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 42 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 42 | 1024 | native (42) | dedicated | 5 (0) | 1216 / 374 | 3536 / 1126 | 1216 / 1528 | 230 / 115 |
| 42 | 1024 | native (42) | multiword | 6 (1) | 1216 / 374 | 3574 / 1134 | 1216 / 1528 | 230 / 115 |
| 43 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 43 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 43 | 256 | native (43) | dedicated | 5 (0) | 1219 / 754 | 3547 / 2286 | 1219 / 1531 | 232 / 116 |
| 43 | 256 | native (43) | multiword | 6 (1) | 1219 / 754 | 3583 / 2302 | 1219 / 1531 | 232 / 116 |
| 43 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 43 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 43 | 1024 | native (43) | dedicated | 5 (0) | 1219 / 754 | 3547 / 2286 | 1219 / 1531 | 232 / 116 |
| 43 | 1024 | native (43) | multiword | 6 (1) | 1219 / 754 | 3583 / 2302 | 1219 / 1531 | 232 / 116 |
| 44 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 44 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 44 | 256 | native (44) | dedicated | 5 (0) | 1184 / 200 | 3456 / 584 | 1184 / 1496 | 218 / 109 |
| 44 | 256 | native (44) | multiword | 6 (1) | 1184 / 200 | 3492 / 588 | 1184 / 1496 | 218 / 109 |
| 44 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 44 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 44 | 1024 | native (44) | dedicated | 5 (0) | 1184 / 200 | 3456 / 584 | 1184 / 1496 | 218 / 109 |
| 44 | 1024 | native (44) | multiword | 6 (1) | 1184 / 200 | 3492 / 588 | 1184 / 1496 | 218 / 109 |
| 45 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 45 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 45 | 256 | native (45) | dedicated | 5 (0) | 1212 / 786 | 3532 / 2386 | 1212 / 1524 | 230 / 115 |
| 45 | 256 | native (45) | multiword | 6 (1) | 1212 / 786 | 3566 / 2402 | 1212 / 1524 | 230 / 115 |
| 45 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 45 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 45 | 1024 | native (45) | dedicated | 5 (0) | 1212 / 786 | 3532 / 2386 | 1212 / 1524 | 230 / 115 |
| 45 | 1024 | native (45) | multiword | 6 (1) | 1212 / 786 | 3566 / 2402 | 1212 / 1524 | 230 / 115 |
| 46 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 46 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 46 | 256 | native (46) | dedicated | 5 (0) | 1202 / 406 | 3506 / 1226 | 1202 / 1514 | 226 / 113 |
| 46 | 256 | native (46) | multiword | 6 (1) | 1202 / 406 | 3540 / 1234 | 1202 / 1514 | 226 / 113 |
| 46 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 46 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 46 | 1024 | native (46) | dedicated | 5 (0) | 1202 / 406 | 3506 / 1226 | 1202 / 1514 | 226 / 113 |
| 46 | 1024 | native (46) | multiword | 6 (1) | 1202 / 406 | 3540 / 1234 | 1202 / 1514 | 226 / 113 |
| 47 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 47 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 47 | 256 | native (47) | dedicated | 5 (0) | 1212 / 818 | 3532 / 2486 | 1212 / 1524 | 230 / 115 |
| 47 | 256 | native (47) | multiword | 6 (1) | 1212 / 818 | 3566 / 2502 | 1212 / 1524 | 230 / 115 |
| 47 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 47 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 47 | 1024 | native (47) | dedicated | 5 (0) | 1212 / 818 | 3532 / 2486 | 1212 / 1524 | 230 / 115 |
| 47 | 1024 | native (47) | multiword | 6 (1) | 1212 / 818 | 3566 / 2502 | 1212 / 1524 | 230 / 115 |
| 48 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 48 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 48 | 256 | native (48) | dedicated | 5 (0) | 1135 / 113 | 3335 / 319 | 1135 / 1447 | 200 / 100 |
| 48 | 256 | native (48) | multiword | 6 (1) | 1135 / 113 | 3367 / 321 | 1135 / 1447 | 200 / 100 |
| 48 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 48 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 48 | 1024 | native (48) | dedicated | 5 (0) | 1135 / 113 | 3335 / 319 | 1135 / 1447 | 200 / 100 |
| 48 | 1024 | native (48) | multiword | 6 (1) | 1135 / 113 | 3367 / 321 | 1135 / 1447 | 200 / 100 |
| 49 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 49 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 49 | 256 | native (49) | dedicated | 5 (0) | 1205 / 850 | 3517 / 2586 | 1205 / 1517 | 228 / 114 |
| 49 | 256 | native (49) | multiword | 6 (1) | 1205 / 850 | 3549 / 2602 | 1205 / 1517 | 228 / 114 |
| 49 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 49 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 49 | 1024 | native (49) | dedicated | 5 (0) | 1205 / 850 | 3517 / 2586 | 1205 / 1517 | 228 / 114 |
| 49 | 1024 | native (49) | multiword | 6 (1) | 1205 / 850 | 3549 / 2602 | 1205 / 1517 | 228 / 114 |
| 50 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 50 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 50 | 256 | native (50) | dedicated | 5 (0) | 1193 / 438 | 3489 / 1326 | 1193 / 1507 | 224 / 112 |
| 50 | 256 | native (50) | multiword | 6 (1) | 1193 / 438 | 3519 / 1334 | 1193 / 1507 | 224 / 112 |
| 50 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 50 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 50 | 1024 | native (50) | dedicated | 5 (0) | 1193 / 438 | 3489 / 1326 | 1193 / 1507 | 224 / 112 |
| 50 | 1024 | native (50) | multiword | 6 (1) | 1193 / 438 | 3519 / 1334 | 1193 / 1507 | 224 / 112 |
| 51 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 51 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 51 | 256 | native (51) | dedicated | 5 (0) | 1203 / 882 | 3515 / 2686 | 1203 / 1515 | 228 / 114 |
| 51 | 256 | native (51) | multiword | 6 (1) | 1203 / 882 | 3545 / 2702 | 1203 / 1515 | 228 / 114 |
| 51 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 51 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 51 | 1024 | native (51) | dedicated | 5 (0) | 1203 / 882 | 3515 / 2686 | 1203 / 1515 | 228 / 114 |
| 51 | 1024 | native (51) | multiword | 6 (1) | 1203 / 882 | 3545 / 2702 | 1203 / 1515 | 228 / 114 |
| 52 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 52 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 52 | 256 | native (52) | dedicated | 5 (0) | 1173 / 232 | 3437 / 682 | 1173 / 1485 | 216 / 108 |
| 52 | 256 | native (52) | multiword | 6 (1) | 1173 / 232 | 3467 / 686 | 1173 / 1485 | 216 / 108 |
| 52 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 52 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 52 | 1024 | native (52) | dedicated | 5 (0) | 1173 / 232 | 3437 / 682 | 1173 / 1485 | 216 / 108 |
| 52 | 1024 | native (52) | multiword | 6 (1) | 1173 / 232 | 3467 / 686 | 1173 / 1485 | 216 / 108 |
| 53 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 53 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 53 | 256 | native (53) | dedicated | 5 (0) | 1203 / 914 | 3515 / 2786 | 1203 / 1515 | 228 / 114 |
| 53 | 256 | native (53) | multiword | 6 (1) | 1203 / 914 | 3545 / 2802 | 1203 / 1515 | 228 / 114 |
| 53 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 53 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 53 | 1024 | native (53) | dedicated | 5 (0) | 1203 / 914 | 3515 / 2786 | 1203 / 1515 | 228 / 114 |
| 53 | 1024 | native (53) | multiword | 6 (1) | 1203 / 914 | 3545 / 2802 | 1203 / 1515 | 228 / 114 |
| 54 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 54 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 54 | 256 | native (54) | dedicated | 5 (0) | 1186 / 470 | 3474 / 1426 | 1186 / 1498 | 222 / 111 |
| 54 | 256 | native (54) | multiword | 6 (1) | 1186 / 470 | 3502 / 1434 | 1186 / 1498 | 222 / 111 |
| 54 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 54 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 54 | 1024 | native (54) | dedicated | 5 (0) | 1186 / 470 | 3474 / 1426 | 1186 / 1498 | 222 / 111 |
| 54 | 1024 | native (54) | multiword | 6 (1) | 1186 / 470 | 3502 / 1434 | 1186 / 1498 | 222 / 111 |
| 55 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 55 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 55 | 256 | native (55) | dedicated | 5 (0) | 1196 / 946 | 3500 / 2886 | 1196 / 1508 | 226 / 113 |
| 55 | 256 | native (55) | multiword | 6 (1) | 1196 / 946 | 3528 / 2902 | 1196 / 1508 | 226 / 113 |
| 55 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 55 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 55 | 1024 | native (55) | dedicated | 5 (0) | 1196 / 946 | 3500 / 2886 | 1196 / 1508 | 226 / 113 |
| 55 | 1024 | native (55) | multiword | 6 (1) | 1196 / 946 | 3528 / 2902 | 1196 / 1508 | 226 / 113 |
| 56 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 56 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 56 | 256 | native (56) | dedicated | 5 (0) | 1131 / 129 | 3331 / 365 | 1131 / 1443 | 200 / 100 |
| 56 | 256 | native (56) | multiword | 6 (1) | 1131 / 129 | 3359 / 367 | 1131 / 1443 | 200 / 100 |
| 56 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 56 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 56 | 1024 | native (56) | dedicated | 5 (0) | 1131 / 129 | 3331 / 365 | 1131 / 1443 | 200 / 100 |
| 56 | 1024 | native (56) | multiword | 6 (1) | 1131 / 129 | 3359 / 367 | 1131 / 1443 | 200 / 100 |
| 57 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 57 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 57 | 256 | native (57) | dedicated | 5 (0) | 1196 / 978 | 3500 / 2986 | 1196 / 1508 | 226 / 113 |
| 57 | 256 | native (57) | multiword | 6 (1) | 1196 / 978 | 3528 / 3002 | 1196 / 1508 | 226 / 113 |
| 57 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 57 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 57 | 1024 | native (57) | dedicated | 5 (0) | 1196 / 978 | 3500 / 2986 | 1196 / 1508 | 226 / 113 |
| 57 | 1024 | native (57) | multiword | 6 (1) | 1196 / 978 | 3528 / 3002 | 1196 / 1508 | 226 / 113 |
| 58 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 58 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 58 | 256 | native (58) | dedicated | 5 (0) | 1179 / 502 | 3459 / 1526 | 1179 / 1491 | 220 / 110 |
| 58 | 256 | native (58) | multiword | 6 (1) | 1179 / 502 | 3485 / 1534 | 1179 / 1491 | 220 / 110 |
| 58 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 58 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 58 | 1024 | native (58) | dedicated | 5 (0) | 1179 / 502 | 3459 / 1526 | 1179 / 1491 | 220 / 110 |
| 58 | 1024 | native (58) | multiword | 6 (1) | 1179 / 502 | 3485 / 1534 | 1179 / 1491 | 220 / 110 |
| 59 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 59 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 59 | 256 | native (59) | dedicated | 5 (0) | 1189 / 1010 | 3485 / 3086 | 1189 / 1501 | 224 / 112 |
| 59 | 256 | native (59) | multiword | 6 (1) | 1189 / 1010 | 3511 / 3102 | 1189 / 1501 | 224 / 112 |
| 59 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 59 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 59 | 1024 | native (59) | dedicated | 5 (0) | 1189 / 1010 | 3485 / 3086 | 1189 / 1501 | 224 / 112 |
| 59 | 1024 | native (59) | multiword | 6 (1) | 1189 / 1010 | 3511 / 3102 | 1189 / 1501 | 224 / 112 |
| 60 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 60 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 60 | 256 | native (60) | dedicated | 5 (0) | 1164 / 264 | 3420 / 796 | 1164 / 1476 | 214 / 107 |
| 60 | 256 | native (60) | multiword | 6 (1) | 1164 / 264 | 3446 / 800 | 1164 / 1476 | 214 / 107 |
| 60 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 60 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 60 | 1024 | native (60) | dedicated | 5 (0) | 1164 / 264 | 3420 / 796 | 1164 / 1476 | 214 / 107 |
| 60 | 1024 | native (60) | multiword | 6 (1) | 1164 / 264 | 3446 / 800 | 1164 / 1476 | 214 / 107 |
| 61 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 61 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 61 | 256 | native (61) | dedicated | 5 (0) | 1189 / 1042 | 3485 / 3186 | 1189 / 1501 | 224 / 112 |
| 61 | 256 | native (61) | multiword | 6 (1) | 1189 / 1042 | 3511 / 3202 | 1189 / 1501 | 224 / 112 |
| 61 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 61 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 61 | 1024 | native (61) | dedicated | 5 (0) | 1189 / 1042 | 3485 / 3186 | 1189 / 1501 | 224 / 112 |
| 61 | 1024 | native (61) | multiword | 6 (1) | 1189 / 1042 | 3511 / 3202 | 1189 / 1501 | 224 / 112 |
| 62 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 62 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 62 | 256 | native (62) | dedicated | 5 (0) | 1172 / 534 | 3444 / 1626 | 1172 / 1484 | 218 / 109 |
| 62 | 256 | native (62) | multiword | 6 (1) | 1172 / 534 | 3468 / 1634 | 1172 / 1484 | 218 / 109 |
| 62 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 62 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 62 | 1024 | native (62) | dedicated | 5 (0) | 1172 / 534 | 3444 / 1626 | 1172 / 1484 | 218 / 109 |
| 62 | 1024 | native (62) | multiword | 6 (1) | 1172 / 534 | 3468 / 1634 | 1172 / 1484 | 218 / 109 |
| 63 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 63 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 63 | 256 | native (63) | dedicated | 5 (0) | 1182 / 1074 | 3470 / 3286 | 1182 / 1494 | 222 / 111 |
| 63 | 256 | native (63) | multiword | 6 (1) | 1182 / 1074 | 3494 / 3302 | 1182 / 1494 | 222 / 111 |
| 63 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 63 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 63 | 1024 | native (63) | dedicated | 5 (0) | 1182 / 1074 | 3470 / 3286 | 1182 / 1494 | 222 / 111 |
| 63 | 1024 | native (63) | multiword | 6 (1) | 1182 / 1074 | 3494 / 3302 | 1182 / 1494 | 222 / 111 |
| 64 | 256 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 64 | 256 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 64 | 256 | native (64) | dedicated | 5 (0) | 1127 / 145 | 3327 / 421 | 1127 / 1439 | 200 / 100 |
| 64 | 256 | native (64) | multiword | 6 (1) | 1127 / 145 | 3351 / 423 | 1127 / 1439 | 200 / 100 |
| 64 | 1024 | byte (8) | dedicated | 5 (0) | 1201 / 32 | 3401 / 88 | 1201 / 1515 | 100 / 100 |
| 64 | 1024 | byte (8) | multiword | 6 (1) | 1201 / 32 | 3599 / 90 | 1201 / 1515 | 100 / 100 |
| 64 | 1024 | native (64) | dedicated | 5 (0) | 1127 / 145 | 3327 / 421 | 1127 / 1439 | 200 / 100 |
| 64 | 1024 | native (64) | multiword | 6 (1) | 1127 / 145 | 3351 / 423 | 1127 / 1439 | 200 / 100 |

## Byte-addressed instruction fetch

The [byte-fetch model and hardwired core](../README.md#byte-addressed-instruction-fetch) run the [runtime-count C program](../benchmarks/stream_loop.c) from linked bytes. All nine lengths per machine matched the instruction-index oracle, including the complete RAM and peripheral trace. Below, each row covers one 100-sample execution. Total ticks = program byte reads + retired instructions. Each data read/write occurs during its instruction retirement tick.

| Core bits | RAM bytes | Data memory (bits) | Pointer | Linked bytes | Program byte reads | Instructions | Total ticks | Data reads | Data writes |
|---:|---:|---|---|---:|---:|---:|---:|---:|---:|
| 4 | 256 | byte (8) | dedicated | 171 | 7235 | 2340 | 9575 | 100 | 100 |
| 4 | 256 | byte (8) | multiword | 177 | 7835 | 2540 | 10375 | 100 | 100 |
| 4 | 256 | native (4) | dedicated | 181 | 7641 | 2742 | 10383 | 200 | 200 |
| 4 | 256 | native (4) | multiword | 201 | 9641 | 3542 | 13183 | 200 | 200 |
| 4 | 1024 | byte (8) | dedicated | 177 | 7241 | 2342 | 9583 | 100 | 100 |
| 4 | 1024 | byte (8) | multiword | 187 | 8241 | 2742 | 10983 | 100 | 100 |
| 4 | 1024 | native (4) | dedicated | 181 | 7641 | 2742 | 10383 | 200 | 200 |
| 4 | 1024 | native (4) | multiword | 201 | 9641 | 3542 | 13183 | 200 | 200 |
| 5 | 256 | byte (8) | dedicated | 174 | 7511 | 2434 | 9945 | 100 | 100 |
| 5 | 256 | byte (8) | multiword | 180 | 8111 | 2634 | 10745 | 100 | 100 |
| 5 | 256 | native (5) | dedicated | 632 | 9419 | 3234 | 12653 | 400 | 240 |
| 5 | 256 | native (5) | multiword | 682 | 10399 | 3554 | 13953 | 400 | 240 |
| 5 | 1024 | byte (8) | dedicated | 174 | 7511 | 2434 | 9945 | 100 | 100 |
| 5 | 1024 | byte (8) | multiword | 180 | 8111 | 2634 | 10745 | 100 | 100 |
| 5 | 1024 | native (5) | dedicated | 638 | 9425 | 3236 | 12661 | 400 | 240 |
| 5 | 1024 | native (5) | multiword | 720 | 11045 | 3876 | 14921 | 400 | 240 |
| 6 | 256 | byte (8) | dedicated | 163 | 7088 | 2328 | 9416 | 100 | 100 |
| 6 | 256 | byte (8) | multiword | 169 | 7688 | 2528 | 10216 | 100 | 100 |
| 6 | 256 | native (6) | dedicated | 373 | 8251 | 2859 | 11110 | 333 | 200 |
| 6 | 256 | native (6) | multiword | 397 | 9049 | 3125 | 12174 | 333 | 200 |
| 6 | 1024 | byte (8) | dedicated | 163 | 7088 | 2328 | 9416 | 100 | 100 |
| 6 | 1024 | byte (8) | multiword | 169 | 7688 | 2528 | 10216 | 100 | 100 |
| 6 | 1024 | native (6) | dedicated | 373 | 8251 | 2859 | 11110 | 333 | 200 |
| 6 | 1024 | native (6) | multiword | 397 | 9049 | 3125 | 12174 | 333 | 200 |
| 7 | 256 | byte (8) | dedicated | 163 | 7080 | 2326 | 9406 | 100 | 100 |
| 7 | 256 | byte (8) | multiword | 169 | 7680 | 2526 | 10206 | 100 | 100 |
| 7 | 256 | native (7) | dedicated | 781 | 8488 | 2895 | 11383 | 371 | 200 |
| 7 | 256 | native (7) | multiword | 829 | 9172 | 3123 | 12295 | 371 | 200 |
| 7 | 1024 | byte (8) | dedicated | 163 | 7080 | 2326 | 9406 | 100 | 100 |
| 7 | 1024 | byte (8) | multiword | 169 | 7680 | 2526 | 10206 | 100 | 100 |
| 7 | 1024 | native (7) | dedicated | 781 | 8488 | 2895 | 11383 | 371 | 200 |
| 7 | 1024 | native (7) | multiword | 829 | 9172 | 3123 | 12295 | 371 | 200 |
| 8 | 256 | byte (8) | dedicated | 94 | 4248 | 1517 | 5765 | 100 | 100 |
| 8 | 256 | byte (8) | multiword | 96 | 4448 | 1517 | 5965 | 100 | 100 |
| 8 | 256 | native (8) | dedicated | 94 | 4248 | 1517 | 5765 | 100 | 100 |
| 8 | 256 | native (8) | multiword | 96 | 4448 | 1517 | 5965 | 100 | 100 |
| 8 | 1024 | byte (8) | dedicated | 100 | 4254 | 1519 | 5773 | 100 | 100 |
| 8 | 1024 | byte (8) | multiword | 106 | 4854 | 1719 | 6573 | 100 | 100 |
| 8 | 1024 | native (8) | dedicated | 100 | 4254 | 1519 | 5773 | 100 | 100 |
| 8 | 1024 | native (8) | multiword | 106 | 4854 | 1719 | 6573 | 100 | 100 |
| 9 | 256 | byte (8) | dedicated | 97 | 4548 | 1617 | 6165 | 100 | 100 |
| 9 | 256 | byte (8) | multiword | 99 | 4748 | 1617 | 6365 | 100 | 100 |
| 9 | 256 | native (9) | dedicated | 622 | 5783 | 2078 | 7861 | 354 | 177 |
| 9 | 256 | native (9) | multiword | 638 | 5959 | 2078 | 8037 | 354 | 177 |
| 9 | 1024 | byte (8) | dedicated | 103 | 4554 | 1619 | 6173 | 100 | 100 |
| 9 | 1024 | byte (8) | multiword | 109 | 5154 | 1819 | 6973 | 100 | 100 |
| 9 | 1024 | native (9) | dedicated | 628 | 5789 | 2080 | 7869 | 354 | 177 |
| 9 | 1024 | native (9) | multiword | 676 | 6317 | 2256 | 8573 | 354 | 177 |
| 10 | 256 | byte (8) | dedicated | 97 | 4548 | 1617 | 6165 | 100 | 100 |
| 10 | 256 | byte (8) | multiword | 99 | 4748 | 1617 | 6365 | 100 | 100 |
| 10 | 256 | native (10) | dedicated | 354 | 5511 | 1977 | 7488 | 320 | 160 |
| 10 | 256 | native (10) | multiword | 362 | 5671 | 1977 | 7648 | 320 | 160 |
| 10 | 1024 | byte (8) | dedicated | 97 | 4548 | 1617 | 6165 | 100 | 100 |
| 10 | 1024 | byte (8) | multiword | 99 | 4748 | 1617 | 6365 | 100 | 100 |
| 10 | 1024 | native (10) | dedicated | 354 | 5511 | 1977 | 7488 | 320 | 160 |
| 10 | 1024 | native (10) | multiword | 362 | 5671 | 1977 | 7648 | 320 | 160 |
| 11 | 256 | byte (8) | dedicated | 97 | 4548 | 1617 | 6165 | 100 | 100 |
| 11 | 256 | byte (8) | multiword | 99 | 4748 | 1617 | 6365 | 100 | 100 |
| 11 | 256 | native (11) | dedicated | 725 | 5568 | 1976 | 7544 | 326 | 163 |
| 11 | 256 | native (11) | multiword | 741 | 5712 | 1976 | 7688 | 326 | 163 |
| 11 | 1024 | byte (8) | dedicated | 97 | 4548 | 1617 | 6165 | 100 | 100 |
| 11 | 1024 | byte (8) | multiword | 99 | 4748 | 1617 | 6365 | 100 | 100 |
| 11 | 1024 | native (11) | dedicated | 725 | 5568 | 1976 | 7544 | 326 | 163 |
| 11 | 1024 | native (11) | multiword | 741 | 5712 | 1976 | 7688 | 326 | 163 |
| 12 | 256 | byte (8) | dedicated | 97 | 4548 | 1617 | 6165 | 100 | 100 |
| 12 | 256 | byte (8) | multiword | 99 | 4748 | 1617 | 6365 | 100 | 100 |
| 12 | 256 | native (12) | dedicated | 215 | 5077 | 1814 | 6891 | 266 | 133 |
| 12 | 256 | native (12) | multiword | 219 | 5209 | 1814 | 7023 | 266 | 133 |
| 12 | 1024 | byte (8) | dedicated | 97 | 4548 | 1617 | 6165 | 100 | 100 |
| 12 | 1024 | byte (8) | multiword | 99 | 4748 | 1617 | 6365 | 100 | 100 |
| 12 | 1024 | native (12) | dedicated | 215 | 5077 | 1814 | 6891 | 266 | 133 |
| 12 | 1024 | native (12) | multiword | 219 | 5209 | 1814 | 7023 | 266 | 133 |
| 13 | 256 | byte (8) | dedicated | 97 | 4548 | 1617 | 6165 | 100 | 100 |
| 13 | 256 | byte (8) | multiword | 99 | 4748 | 1617 | 6365 | 100 | 100 |
| 13 | 256 | native (13) | dedicated | 829 | 5436 | 1909 | 7345 | 308 | 154 |
| 13 | 256 | native (13) | multiword | 845 | 5558 | 1909 | 7467 | 308 | 154 |
| 13 | 1024 | byte (8) | dedicated | 97 | 4548 | 1617 | 6165 | 100 | 100 |
| 13 | 1024 | byte (8) | multiword | 99 | 4748 | 1617 | 6365 | 100 | 100 |
| 13 | 1024 | native (13) | dedicated | 829 | 5436 | 1909 | 7345 | 308 | 154 |
| 13 | 1024 | native (13) | multiword | 845 | 5558 | 1909 | 7467 | 308 | 154 |
| 14 | 256 | byte (8) | dedicated | 97 | 4548 | 1617 | 6165 | 100 | 100 |
| 14 | 256 | byte (8) | multiword | 99 | 4748 | 1617 | 6365 | 100 | 100 |
| 14 | 256 | native (14) | dedicated | 457 | 5252 | 1846 | 7098 | 286 | 143 |
| 14 | 256 | native (14) | multiword | 465 | 5366 | 1846 | 7212 | 286 | 143 |
| 14 | 1024 | byte (8) | dedicated | 97 | 4548 | 1617 | 6165 | 100 | 100 |
| 14 | 1024 | byte (8) | multiword | 99 | 4748 | 1617 | 6365 | 100 | 100 |
| 14 | 1024 | native (14) | dedicated | 457 | 5252 | 1846 | 7098 | 286 | 143 |
| 14 | 1024 | native (14) | multiword | 465 | 5366 | 1846 | 7212 | 286 | 143 |
| 15 | 256 | byte (8) | dedicated | 97 | 4548 | 1617 | 6165 | 100 | 100 |
| 15 | 256 | byte (8) | multiword | 99 | 4748 | 1617 | 6365 | 100 | 100 |
| 15 | 256 | native (15) | dedicated | 933 | 5334 | 1858 | 7192 | 294 | 147 |
| 15 | 256 | native (15) | multiword | 949 | 5440 | 1858 | 7298 | 294 | 147 |
| 15 | 1024 | byte (8) | dedicated | 97 | 4548 | 1617 | 6165 | 100 | 100 |
| 15 | 1024 | byte (8) | multiword | 99 | 4748 | 1617 | 6365 | 100 | 100 |
| 15 | 1024 | native (15) | dedicated | 933 | 5334 | 1858 | 7192 | 294 | 147 |
| 15 | 1024 | native (15) | multiword | 949 | 5440 | 1858 | 7298 | 294 | 147 |
| 16 | 256 | byte (8) | dedicated | 83 | 3841 | 1415 | 5256 | 100 | 100 |
| 16 | 256 | byte (8) | multiword | 85 | 4041 | 1415 | 5456 | 100 | 100 |
| 16 | 256 | native (16) | dedicated | 125 | 3841 | 1415 | 5256 | 200 | 100 |
| 16 | 256 | native (16) | multiword | 127 | 3941 | 1415 | 5356 | 200 | 100 |
| 16 | 1024 | byte (8) | dedicated | 83 | 3841 | 1415 | 5256 | 100 | 100 |
| 16 | 1024 | byte (8) | multiword | 85 | 4041 | 1415 | 5456 | 100 | 100 |
| 16 | 1024 | native (16) | dedicated | 125 | 3841 | 1415 | 5256 | 200 | 100 |
| 16 | 1024 | native (16) | multiword | 127 | 3941 | 1415 | 5356 | 200 | 100 |
| 17 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 17 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 17 | 256 | native (17) | dedicated | 996 | 5055 | 1719 | 6774 | 284 | 142 |
| 17 | 256 | native (17) | multiword | 1012 | 5149 | 1719 | 6868 | 284 | 142 |
| 17 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 17 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 17 | 1024 | native (17) | dedicated | 996 | 5055 | 1719 | 6774 | 284 | 142 |
| 17 | 1024 | native (17) | multiword | 1012 | 5149 | 1719 | 6868 | 284 | 142 |
| 18 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 18 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 18 | 256 | native (18) | dedicated | 536 | 4905 | 1668 | 6573 | 266 | 133 |
| 18 | 256 | native (18) | multiword | 544 | 4993 | 1668 | 6661 | 266 | 133 |
| 18 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 18 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 18 | 1024 | native (18) | dedicated | 536 | 4905 | 1668 | 6573 | 266 | 133 |
| 18 | 1024 | native (18) | multiword | 544 | 4993 | 1668 | 6661 | 266 | 133 |
| 19 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 19 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 19 | 256 | native (19) | dedicated | 1096 | 4980 | 1684 | 6664 | 274 | 137 |
| 19 | 256 | native (19) | multiword | 1112 | 5064 | 1684 | 6748 | 274 | 137 |
| 19 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 19 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 19 | 1024 | native (19) | dedicated | 1096 | 4980 | 1684 | 6664 | 274 | 137 |
| 19 | 1024 | native (19) | multiword | 1112 | 5064 | 1684 | 6748 | 274 | 137 |
| 20 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 20 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 20 | 256 | native (20) | dedicated | 306 | 4684 | 1595 | 6279 | 240 | 120 |
| 20 | 256 | native (20) | multiword | 310 | 4764 | 1595 | 6359 | 240 | 120 |
| 20 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 20 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 20 | 1024 | native (20) | dedicated | 306 | 4684 | 1595 | 6279 | 240 | 120 |
| 20 | 1024 | native (20) | multiword | 310 | 4764 | 1595 | 6359 | 240 | 120 |
| 21 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 21 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 21 | 256 | native (21) | dedicated | 1196 | 4938 | 1661 | 6599 | 268 | 134 |
| 21 | 256 | native (21) | multiword | 1212 | 5014 | 1661 | 6675 | 268 | 134 |
| 21 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 21 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 21 | 1024 | native (21) | dedicated | 1196 | 4938 | 1661 | 6599 | 268 | 134 |
| 21 | 1024 | native (21) | multiword | 1212 | 5014 | 1661 | 6675 | 268 | 134 |
| 22 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 22 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 22 | 256 | native (22) | dedicated | 636 | 4821 | 1622 | 6443 | 254 | 127 |
| 22 | 256 | native (22) | multiword | 644 | 4893 | 1622 | 6515 | 254 | 127 |
| 22 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 22 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 22 | 1024 | native (22) | dedicated | 636 | 4821 | 1622 | 6443 | 254 | 127 |
| 22 | 1024 | native (22) | multiword | 644 | 4893 | 1622 | 6515 | 254 | 127 |
| 23 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 23 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 23 | 256 | native (23) | dedicated | 1296 | 4878 | 1633 | 6511 | 260 | 130 |
| 23 | 256 | native (23) | multiword | 1312 | 4946 | 1633 | 6579 | 260 | 130 |
| 23 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 23 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 23 | 1024 | native (23) | dedicated | 1296 | 4878 | 1633 | 6511 | 260 | 130 |
| 23 | 1024 | native (23) | multiword | 1312 | 4946 | 1633 | 6579 | 260 | 130 |
| 24 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 24 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 24 | 256 | native (24) | dedicated | 186 | 4341 | 1481 | 5822 | 200 | 100 |
| 24 | 256 | native (24) | multiword | 188 | 4407 | 1481 | 5888 | 200 | 100 |
| 24 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 24 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 24 | 1024 | native (24) | dedicated | 186 | 4341 | 1481 | 5822 | 200 | 100 |
| 24 | 1024 | native (24) | multiword | 188 | 4407 | 1481 | 5888 | 200 | 100 |
| 25 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 25 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 25 | 256 | native (25) | dedicated | 1396 | 4852 | 1619 | 6471 | 256 | 128 |
| 25 | 256 | native (25) | multiword | 1412 | 4916 | 1619 | 6535 | 256 | 128 |
| 25 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 25 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 25 | 1024 | native (25) | dedicated | 1396 | 4852 | 1619 | 6471 | 256 | 128 |
| 25 | 1024 | native (25) | multiword | 1412 | 4916 | 1619 | 6535 | 256 | 128 |
| 26 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 26 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 26 | 256 | native (26) | dedicated | 736 | 4764 | 1590 | 6354 | 246 | 123 |
| 26 | 256 | native (26) | multiword | 744 | 4824 | 1590 | 6414 | 246 | 123 |
| 26 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 26 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 26 | 1024 | native (26) | dedicated | 736 | 4764 | 1590 | 6354 | 246 | 123 |
| 26 | 1024 | native (26) | multiword | 744 | 4824 | 1590 | 6414 | 246 | 123 |
| 27 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 27 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 27 | 256 | native (27) | dedicated | 1496 | 4821 | 1603 | 6424 | 252 | 126 |
| 27 | 256 | native (27) | multiword | 1512 | 4879 | 1603 | 6482 | 252 | 126 |
| 27 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 27 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 27 | 1024 | native (27) | dedicated | 1496 | 4821 | 1603 | 6424 | 252 | 126 |
| 27 | 1024 | native (27) | multiword | 1512 | 4879 | 1603 | 6482 | 252 | 126 |
| 28 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 28 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 28 | 256 | native (28) | dedicated | 406 | 4610 | 1541 | 6151 | 228 | 114 |
| 28 | 256 | native (28) | multiword | 410 | 4666 | 1541 | 6207 | 228 | 114 |
| 28 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 28 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 28 | 1024 | native (28) | dedicated | 406 | 4610 | 1541 | 6151 | 228 | 114 |
| 28 | 1024 | native (28) | multiword | 410 | 4666 | 1541 | 6207 | 228 | 114 |
| 29 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 29 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 29 | 256 | native (29) | dedicated | 1596 | 4791 | 1589 | 6380 | 248 | 124 |
| 29 | 256 | native (29) | multiword | 1612 | 4845 | 1589 | 6434 | 248 | 124 |
| 29 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 29 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 29 | 1024 | native (29) | dedicated | 1596 | 4791 | 1589 | 6380 | 248 | 124 |
| 29 | 1024 | native (29) | multiword | 1612 | 4845 | 1589 | 6434 | 248 | 124 |
| 30 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 30 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 30 | 256 | native (30) | dedicated | 836 | 4722 | 1567 | 6289 | 240 | 120 |
| 30 | 256 | native (30) | multiword | 844 | 4774 | 1567 | 6341 | 240 | 120 |
| 30 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 30 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 30 | 1024 | native (30) | dedicated | 836 | 4722 | 1567 | 6289 | 240 | 120 |
| 30 | 1024 | native (30) | multiword | 844 | 4774 | 1567 | 6341 | 240 | 120 |
| 31 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 31 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 31 | 256 | native (31) | dedicated | 1696 | 4761 | 1575 | 6336 | 244 | 122 |
| 31 | 256 | native (31) | multiword | 1712 | 4811 | 1575 | 6386 | 244 | 122 |
| 31 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 31 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 31 | 1024 | native (31) | dedicated | 1696 | 4761 | 1575 | 6336 | 244 | 122 |
| 31 | 1024 | native (31) | multiword | 1712 | 4811 | 1575 | 6386 | 244 | 122 |
| 32 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 32 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 32 | 256 | native (32) | dedicated | 235 | 4367 | 1465 | 5832 | 200 | 100 |
| 32 | 256 | native (32) | multiword | 237 | 4417 | 1465 | 5882 | 200 | 100 |
| 32 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 32 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 32 | 1024 | native (32) | dedicated | 235 | 4367 | 1465 | 5832 | 200 | 100 |
| 32 | 1024 | native (32) | multiword | 237 | 4417 | 1465 | 5882 | 200 | 100 |
| 33 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 33 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 33 | 256 | native (33) | dedicated | 1796 | 4749 | 1568 | 6317 | 242 | 121 |
| 33 | 256 | native (33) | multiword | 1812 | 4797 | 1568 | 6365 | 242 | 121 |
| 33 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 33 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 33 | 1024 | native (33) | dedicated | 1796 | 4749 | 1568 | 6317 | 242 | 121 |
| 33 | 1024 | native (33) | multiword | 1812 | 4797 | 1568 | 6365 | 242 | 121 |
| 34 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 34 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 34 | 256 | native (34) | dedicated | 936 | 4695 | 1551 | 6246 | 236 | 118 |
| 34 | 256 | native (34) | multiword | 944 | 4741 | 1551 | 6292 | 236 | 118 |
| 34 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 34 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 34 | 1024 | native (34) | dedicated | 936 | 4695 | 1551 | 6246 | 236 | 118 |
| 34 | 1024 | native (34) | multiword | 944 | 4741 | 1551 | 6292 | 236 | 118 |
| 35 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 35 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 35 | 256 | native (35) | dedicated | 1896 | 4734 | 1559 | 6293 | 240 | 120 |
| 35 | 256 | native (35) | multiword | 1912 | 4778 | 1559 | 6337 | 240 | 120 |
| 35 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 35 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 35 | 1024 | native (35) | dedicated | 1896 | 4734 | 1559 | 6293 | 240 | 120 |
| 35 | 1024 | native (35) | multiword | 1912 | 4778 | 1559 | 6337 | 240 | 120 |
| 36 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 36 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 36 | 256 | native (36) | dedicated | 506 | 4575 | 1514 | 6089 | 222 | 111 |
| 36 | 256 | native (36) | multiword | 510 | 4619 | 1514 | 6133 | 222 | 111 |
| 36 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 36 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 36 | 1024 | native (36) | dedicated | 506 | 4575 | 1514 | 6089 | 222 | 111 |
| 36 | 1024 | native (36) | multiword | 510 | 4619 | 1514 | 6133 | 222 | 111 |
| 37 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 37 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 37 | 256 | native (37) | dedicated | 1996 | 4719 | 1552 | 6271 | 238 | 119 |
| 37 | 256 | native (37) | multiword | 2012 | 4761 | 1552 | 6313 | 238 | 119 |
| 37 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 37 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 37 | 1024 | native (37) | dedicated | 1996 | 4719 | 1552 | 6271 | 238 | 119 |
| 37 | 1024 | native (37) | multiword | 2012 | 4761 | 1552 | 6313 | 238 | 119 |
| 38 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 38 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 38 | 256 | native (38) | dedicated | 1036 | 4665 | 1537 | 6202 | 232 | 116 |
| 38 | 256 | native (38) | multiword | 1044 | 4707 | 1537 | 6244 | 232 | 116 |
| 38 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 38 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 38 | 1024 | native (38) | dedicated | 1036 | 4665 | 1537 | 6202 | 232 | 116 |
| 38 | 1024 | native (38) | multiword | 1044 | 4707 | 1537 | 6244 | 232 | 116 |
| 39 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 39 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 39 | 256 | native (39) | dedicated | 2096 | 4704 | 1545 | 6249 | 236 | 118 |
| 39 | 256 | native (39) | multiword | 2112 | 4744 | 1545 | 6289 | 236 | 118 |
| 39 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 39 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 39 | 1024 | native (39) | dedicated | 2096 | 4704 | 1545 | 6249 | 236 | 118 |
| 39 | 1024 | native (39) | multiword | 2112 | 4744 | 1545 | 6289 | 236 | 118 |
| 40 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 40 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 40 | 256 | native (40) | dedicated | 285 | 4383 | 1455 | 5838 | 200 | 100 |
| 40 | 256 | native (40) | multiword | 287 | 4423 | 1455 | 5878 | 200 | 100 |
| 40 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 40 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 40 | 1024 | native (40) | dedicated | 285 | 4383 | 1455 | 5838 | 200 | 100 |
| 40 | 1024 | native (40) | multiword | 287 | 4423 | 1455 | 5878 | 200 | 100 |
| 41 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 41 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 41 | 256 | native (41) | dedicated | 2195 | 4686 | 1538 | 6224 | 234 | 117 |
| 41 | 256 | native (41) | multiword | 2211 | 4724 | 1538 | 6262 | 234 | 117 |
| 41 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 41 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 41 | 1024 | native (41) | dedicated | 2195 | 4686 | 1538 | 6224 | 234 | 117 |
| 41 | 1024 | native (41) | multiword | 2211 | 4724 | 1538 | 6262 | 234 | 117 |
| 42 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 42 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 42 | 256 | native (42) | dedicated | 1135 | 4648 | 1528 | 6176 | 230 | 115 |
| 42 | 256 | native (42) | multiword | 1143 | 4686 | 1528 | 6214 | 230 | 115 |
| 42 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 42 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 42 | 1024 | native (42) | dedicated | 1135 | 4648 | 1528 | 6176 | 230 | 115 |
| 42 | 1024 | native (42) | multiword | 1143 | 4686 | 1528 | 6214 | 230 | 115 |
| 43 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 43 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 43 | 256 | native (43) | dedicated | 2295 | 4671 | 1531 | 6202 | 232 | 116 |
| 43 | 256 | native (43) | multiword | 2311 | 4707 | 1531 | 6238 | 232 | 116 |
| 43 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 43 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 43 | 1024 | native (43) | dedicated | 2295 | 4671 | 1531 | 6202 | 232 | 116 |
| 43 | 1024 | native (43) | multiword | 2311 | 4707 | 1531 | 6238 | 232 | 116 |
| 44 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 44 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 44 | 256 | native (44) | dedicated | 605 | 4542 | 1496 | 6038 | 218 | 109 |
| 44 | 256 | native (44) | multiword | 609 | 4578 | 1496 | 6074 | 218 | 109 |
| 44 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 44 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 44 | 1024 | native (44) | dedicated | 605 | 4542 | 1496 | 6038 | 218 | 109 |
| 44 | 1024 | native (44) | multiword | 609 | 4578 | 1496 | 6074 | 218 | 109 |
| 45 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 45 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 45 | 256 | native (45) | dedicated | 2395 | 4656 | 1524 | 6180 | 230 | 115 |
| 45 | 256 | native (45) | multiword | 2411 | 4690 | 1524 | 6214 | 230 | 115 |
| 45 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 45 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 45 | 1024 | native (45) | dedicated | 2395 | 4656 | 1524 | 6180 | 230 | 115 |
| 45 | 1024 | native (45) | multiword | 2411 | 4690 | 1524 | 6214 | 230 | 115 |
| 46 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 46 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 46 | 256 | native (46) | dedicated | 1235 | 4618 | 1514 | 6132 | 226 | 113 |
| 46 | 256 | native (46) | multiword | 1243 | 4652 | 1514 | 6166 | 226 | 113 |
| 46 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 46 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 46 | 1024 | native (46) | dedicated | 1235 | 4618 | 1514 | 6132 | 226 | 113 |
| 46 | 1024 | native (46) | multiword | 1243 | 4652 | 1514 | 6166 | 226 | 113 |
| 47 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 47 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 47 | 256 | native (47) | dedicated | 2495 | 4656 | 1524 | 6180 | 230 | 115 |
| 47 | 256 | native (47) | multiword | 2511 | 4690 | 1524 | 6214 | 230 | 115 |
| 47 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 47 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 47 | 1024 | native (47) | dedicated | 2495 | 4656 | 1524 | 6180 | 230 | 115 |
| 47 | 1024 | native (47) | multiword | 2511 | 4690 | 1524 | 6214 | 230 | 115 |
| 48 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 48 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 48 | 256 | native (48) | dedicated | 340 | 4376 | 1447 | 5823 | 200 | 100 |
| 48 | 256 | native (48) | multiword | 342 | 4408 | 1447 | 5855 | 200 | 100 |
| 48 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 48 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 48 | 1024 | native (48) | dedicated | 340 | 4376 | 1447 | 5823 | 200 | 100 |
| 48 | 1024 | native (48) | multiword | 342 | 4408 | 1447 | 5855 | 200 | 100 |
| 49 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 49 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 49 | 256 | native (49) | dedicated | 2595 | 4644 | 1517 | 6161 | 228 | 114 |
| 49 | 256 | native (49) | multiword | 2611 | 4676 | 1517 | 6193 | 228 | 114 |
| 49 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 49 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 49 | 1024 | native (49) | dedicated | 2595 | 4644 | 1517 | 6161 | 228 | 114 |
| 49 | 1024 | native (49) | multiword | 2611 | 4676 | 1517 | 6193 | 228 | 114 |
| 50 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 50 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 50 | 256 | native (50) | dedicated | 1335 | 4608 | 1507 | 6115 | 224 | 112 |
| 50 | 256 | native (50) | multiword | 1343 | 4640 | 1507 | 6147 | 224 | 112 |
| 50 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 50 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 50 | 1024 | native (50) | dedicated | 1335 | 4608 | 1507 | 6115 | 224 | 112 |
| 50 | 1024 | native (50) | multiword | 1343 | 4640 | 1507 | 6147 | 224 | 112 |
| 51 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 51 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 51 | 256 | native (51) | dedicated | 2695 | 4645 | 1515 | 6160 | 228 | 114 |
| 51 | 256 | native (51) | multiword | 2711 | 4675 | 1515 | 6190 | 228 | 114 |
| 51 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 51 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 51 | 1024 | native (51) | dedicated | 2695 | 4645 | 1515 | 6160 | 228 | 114 |
| 51 | 1024 | native (51) | multiword | 2711 | 4675 | 1515 | 6190 | 228 | 114 |
| 52 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 52 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 52 | 256 | native (52) | dedicated | 705 | 4531 | 1485 | 6016 | 216 | 108 |
| 52 | 256 | native (52) | multiword | 709 | 4561 | 1485 | 6046 | 216 | 108 |
| 52 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 52 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 52 | 1024 | native (52) | dedicated | 705 | 4531 | 1485 | 6016 | 216 | 108 |
| 52 | 1024 | native (52) | multiword | 709 | 4561 | 1485 | 6046 | 216 | 108 |
| 53 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 53 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 53 | 256 | native (53) | dedicated | 2795 | 4645 | 1515 | 6160 | 228 | 114 |
| 53 | 256 | native (53) | multiword | 2811 | 4675 | 1515 | 6190 | 228 | 114 |
| 53 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 53 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 53 | 1024 | native (53) | dedicated | 2795 | 4645 | 1515 | 6160 | 228 | 114 |
| 53 | 1024 | native (53) | multiword | 2811 | 4675 | 1515 | 6190 | 228 | 114 |
| 54 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 54 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 54 | 256 | native (54) | dedicated | 1435 | 4592 | 1498 | 6090 | 222 | 111 |
| 54 | 256 | native (54) | multiword | 1443 | 4620 | 1498 | 6118 | 222 | 111 |
| 54 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 54 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 54 | 1024 | native (54) | dedicated | 1435 | 4592 | 1498 | 6090 | 222 | 111 |
| 54 | 1024 | native (54) | multiword | 1443 | 4620 | 1498 | 6118 | 222 | 111 |
| 55 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 55 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 55 | 256 | native (55) | dedicated | 2895 | 4630 | 1508 | 6138 | 226 | 113 |
| 55 | 256 | native (55) | multiword | 2911 | 4658 | 1508 | 6166 | 226 | 113 |
| 55 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 55 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 55 | 1024 | native (55) | dedicated | 2895 | 4630 | 1508 | 6138 | 226 | 113 |
| 55 | 1024 | native (55) | multiword | 2911 | 4658 | 1508 | 6166 | 226 | 113 |
| 56 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 56 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 56 | 256 | native (56) | dedicated | 390 | 4386 | 1443 | 5829 | 200 | 100 |
| 56 | 256 | native (56) | multiword | 392 | 4414 | 1443 | 5857 | 200 | 100 |
| 56 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 56 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 56 | 1024 | native (56) | dedicated | 390 | 4386 | 1443 | 5829 | 200 | 100 |
| 56 | 1024 | native (56) | multiword | 392 | 4414 | 1443 | 5857 | 200 | 100 |
| 57 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 57 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 57 | 256 | native (57) | dedicated | 2995 | 4630 | 1508 | 6138 | 226 | 113 |
| 57 | 256 | native (57) | multiword | 3011 | 4658 | 1508 | 6166 | 226 | 113 |
| 57 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 57 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 57 | 1024 | native (57) | dedicated | 2995 | 4630 | 1508 | 6138 | 226 | 113 |
| 57 | 1024 | native (57) | multiword | 3011 | 4658 | 1508 | 6166 | 226 | 113 |
| 58 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 58 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 58 | 256 | native (58) | dedicated | 1535 | 4577 | 1491 | 6068 | 220 | 110 |
| 58 | 256 | native (58) | multiword | 1543 | 4603 | 1491 | 6094 | 220 | 110 |
| 58 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 58 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 58 | 1024 | native (58) | dedicated | 1535 | 4577 | 1491 | 6068 | 220 | 110 |
| 58 | 1024 | native (58) | multiword | 1543 | 4603 | 1491 | 6094 | 220 | 110 |
| 59 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 59 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 59 | 256 | native (59) | dedicated | 3095 | 4615 | 1501 | 6116 | 224 | 112 |
| 59 | 256 | native (59) | multiword | 3111 | 4641 | 1501 | 6142 | 224 | 112 |
| 59 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 59 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 59 | 1024 | native (59) | dedicated | 3095 | 4615 | 1501 | 6116 | 224 | 112 |
| 59 | 1024 | native (59) | multiword | 3111 | 4641 | 1501 | 6142 | 224 | 112 |
| 60 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 60 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 60 | 256 | native (60) | dedicated | 805 | 4520 | 1476 | 5996 | 214 | 107 |
| 60 | 256 | native (60) | multiword | 809 | 4546 | 1476 | 6022 | 214 | 107 |
| 60 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 60 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 60 | 1024 | native (60) | dedicated | 805 | 4520 | 1476 | 5996 | 214 | 107 |
| 60 | 1024 | native (60) | multiword | 809 | 4546 | 1476 | 6022 | 214 | 107 |
| 61 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 61 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 61 | 256 | native (61) | dedicated | 3195 | 4615 | 1501 | 6116 | 224 | 112 |
| 61 | 256 | native (61) | multiword | 3211 | 4641 | 1501 | 6142 | 224 | 112 |
| 61 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 61 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 61 | 1024 | native (61) | dedicated | 3195 | 4615 | 1501 | 6116 | 224 | 112 |
| 61 | 1024 | native (61) | multiword | 3211 | 4641 | 1501 | 6142 | 224 | 112 |
| 62 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 62 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 62 | 256 | native (62) | dedicated | 1635 | 4562 | 1484 | 6046 | 218 | 109 |
| 62 | 256 | native (62) | multiword | 1643 | 4586 | 1484 | 6070 | 218 | 109 |
| 62 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 62 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 62 | 1024 | native (62) | dedicated | 1635 | 4562 | 1484 | 6046 | 218 | 109 |
| 62 | 1024 | native (62) | multiword | 1643 | 4586 | 1484 | 6070 | 218 | 109 |
| 63 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 63 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 63 | 256 | native (63) | dedicated | 3295 | 4600 | 1494 | 6094 | 222 | 111 |
| 63 | 256 | native (63) | multiword | 3311 | 4624 | 1494 | 6118 | 222 | 111 |
| 63 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 63 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 63 | 1024 | native (63) | dedicated | 3295 | 4600 | 1494 | 6094 | 222 | 111 |
| 63 | 1024 | native (63) | multiword | 3311 | 4624 | 1494 | 6118 | 222 | 111 |
| 64 | 256 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 64 | 256 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 64 | 256 | native (64) | dedicated | 440 | 4392 | 1439 | 5831 | 200 | 100 |
| 64 | 256 | native (64) | multiword | 442 | 4416 | 1439 | 5855 | 200 | 100 |
| 64 | 1024 | byte (8) | dedicated | 88 | 4341 | 1515 | 5856 | 100 | 100 |
| 64 | 1024 | byte (8) | multiword | 90 | 4541 | 1515 | 6056 | 100 | 100 |
| 64 | 1024 | native (64) | dedicated | 440 | 4392 | 1439 | 5831 | 200 | 100 |
| 64 | 1024 | native (64) | multiword | 442 | 4416 | 1439 | 5855 | 200 | 100 |

### Hardwired byte-fetch implementations

We synthesize all global frontier configurations plus a reference per memory choice minimizing total ticks, linked image bytes or combined data transfers. Ties select the smallest core width, then capacity and pointer mode in alphabetical order. Each row passed all nine input lengths in Icarus Verilog. Yosys generic cells cover the core and decoder; both memories are external. Depth counts logic elements along the longest combinational path.

| Core bits | RAM bytes | Data memory (bits) | Pointer | Selected for | Program counter bits | Generic cells | Logic depth |
|---:|---:|---|---|---|---:|---:|---:|
| 16 | 256 | byte (8) | dedicated | cycles, storage, frontier | 7 | 2485 | 31 |
| 4 | 256 | byte (8) | dedicated | traffic | 8 | 1704 | 28 |
| 16 | 256 | native (16) | dedicated | cycles | 7 | 2363 | 29 |
| 8 | 256 | native (8) | dedicated | storage, traffic | 7 | 1783 | 30 |
| 16 | 1024 | byte (8) | dedicated | frontier | 7 | 2501 | 31 |

## Discrete transistor technologies

976 physical configurations share the verified native traces. Each configuration crosses a processor and memory organization with one [technology and electrical fixture](../README.md#discrete-technology-comparison). The same nine workload lengths apply to each technology. Timing scenarios are available only for configurations with synthesized depth.

| Technology | Inverters in series | Input rising delay (ns) | Input falling delay (ns) | Output low / high (V) |
|---|---:|---:|---:|---|
| mosfet | 1 | 0.80 | 39.66 | 0.03 / 5.00 |
| mosfet | 28 | 938.79 | 961.98 | 0.03 / 5.00 |
| mosfet | 29 | 962.65 | 1007.14 | 0.03 / 5.00 |
| mosfet | 30 | 1007.82 | 1031.00 | 0.03 / 5.00 |
| mosfet | 31 | 1031.67 | 1076.16 | 0.03 / 5.00 |
| bipolar | 1 | 163.51 | 333.73 | 0.09 / 5.00 |
| bipolar | 28 | 8293.79 | 8222.98 | 0.09 / 5.00 |
| bipolar | 29 | 8454.09 | 8657.21 | 0.09 / 5.00 |
| bipolar | 30 | 8888.32 | 8817.50 | 0.09 / 5.00 |
| bipolar | 31 | 9048.61 | 9251.73 | 0.09 / 5.00 |

Estimates below use a synthetic inverter chain plus the assumed memory access budget. The 100-sample duration uses the observed tick count. Actual processor clock periods remain uncharacterized.

| Core bits | RAM bytes | Data memory (bits) | Pointer | Technology | Proxy tick (ns) | 100-sample scenario (µs) |
|---:|---:|---|---|---|---:|---:|
| 4 | 256 | byte (8) | dedicated | mosfet | 1111.98 | 10647.17 |
| 4 | 256 | byte (8) | dedicated | bipolar | 8443.79 | 80849.33 |
| 8 | 256 | native (8) | dedicated | mosfet | 1181.00 | 6808.45 |
| 8 | 256 | native (8) | dedicated | bipolar | 9038.32 | 52105.89 |
| 16 | 256 | byte (8) | dedicated | mosfet | 1226.16 | 6444.70 |
| 16 | 256 | byte (8) | dedicated | bipolar | 9401.73 | 49415.49 |
| 16 | 256 | native (16) | dedicated | mosfet | 1157.14 | 6081.92 |
| 16 | 256 | native (16) | dedicated | bipolar | 8807.21 | 46290.69 |
| 16 | 1024 | byte (8) | dedicated | mosfet | 1226.16 | 6444.70 |
| 16 | 1024 | byte (8) | dedicated | bipolar | 9401.73 | 49415.49 |

## Address and memory organizations

488 configurations passed a full byte scan, sparse byte updates and a packed sample scan. Each row holds usable capacity fixed. See the [interface contract](../README.md#address-and-memory-organizations). A/D means address commands for scan/update. R/W means external word reads/writes for sparse updates. GPR counts native data registers occupied by one pointer. Packed reads counts external transfers for all complete samples in RAM, without inter-sample buffering.

| Core bits | Usable bytes | Memory choice (bits) | Physical words | Padding bits | Address formation | Dedicated bits | GPR | A/D | Byte scan reads | Update R/W | Packed sample bits | Samples | Packed reads |
|---:|---:|---|---:|---:|---|---:|---:|---|---:|---|---:|---:|---:|
| 4 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 257/32 | 256 | 0/16 | 5 | 409 | 613 |
| 4 | 256 | native (4) | 512 | 0 | dedicated | 9 | 0 | 514/64 | 512 | 0/32 | 5 | 409 | 818 |
| 4 | 256 | byte (8) | 256 | 0 | multiword | 0 | 2 | 272/32 | 256 | 0/16 | 5 | 409 | 613 |
| 4 | 256 | native (4) | 512 | 0 | multiword | 0 | 3 | 546/64 | 512 | 0/32 | 5 | 409 | 818 |
| 4 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1026/60 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 4 | 1024 | native (4) | 2048 | 0 | dedicated | 11 | 0 | 2050/80 | 2048 | 0/40 | 5 | 1638 | 3276 |
| 4 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 3 | 1092/60 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 4 | 1024 | native (4) | 2048 | 0 | multiword | 0 | 3 | 2184/80 | 2048 | 0/40 | 5 | 1638 | 3276 |
| 5 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 257/32 | 256 | 0/16 | 5 | 409 | 613 |
| 5 | 256 | native (5) | 410 | 2 | dedicated | 9 | 0 | 411/55 | 614 | 27/39 | 5 | 409 | 409 |
| 5 | 256 | byte (8) | 256 | 0 | multiword | 0 | 2 | 264/32 | 256 | 0/16 | 5 | 409 | 613 |
| 5 | 256 | native (5) | 410 | 2 | multiword | 0 | 2 | 423/55 | 614 | 27/39 | 5 | 409 | 409 |
| 5 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1025/40 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 5 | 1024 | native (5) | 1639 | 3 | dedicated | 11 | 0 | 1641/90 | 2458 | 35/50 | 5 | 1638 | 1638 |
| 5 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 2 | 1056/40 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 5 | 1024 | native (5) | 1639 | 3 | multiword | 0 | 3 | 1693/90 | 2458 | 35/50 | 5 | 1638 | 1638 |
| 6 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 257/32 | 256 | 0/16 | 5 | 409 | 613 |
| 6 | 256 | native (6) | 342 | 4 | dedicated | 9 | 0 | 343/48 | 512 | 23/32 | 5 | 409 | 681 |
| 6 | 256 | byte (8) | 256 | 0 | multiword | 0 | 2 | 260/32 | 256 | 0/16 | 5 | 409 | 613 |
| 6 | 256 | native (6) | 342 | 4 | multiword | 0 | 2 | 348/48 | 512 | 23/32 | 5 | 409 | 681 |
| 6 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1025/40 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 6 | 1024 | native (6) | 1366 | 4 | dedicated | 11 | 0 | 1367/60 | 2048 | 29/40 | 5 | 1638 | 2730 |
| 6 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 2 | 1040/40 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 6 | 1024 | native (6) | 1366 | 4 | multiword | 0 | 2 | 1388/60 | 2048 | 29/40 | 5 | 1638 | 2730 |
| 7 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 257/32 | 256 | 0/16 | 5 | 409 | 613 |
| 7 | 256 | native (7) | 293 | 3 | dedicated | 9 | 0 | 294/48 | 512 | 29/32 | 5 | 409 | 643 |
| 7 | 256 | byte (8) | 256 | 0 | multiword | 0 | 2 | 258/32 | 256 | 0/16 | 5 | 409 | 613 |
| 7 | 256 | native (7) | 293 | 3 | multiword | 0 | 2 | 296/48 | 512 | 29/32 | 5 | 409 | 643 |
| 7 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1025/40 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 7 | 1024 | native (7) | 1171 | 5 | dedicated | 11 | 0 | 1172/60 | 2048 | 36/40 | 5 | 1638 | 2574 |
| 7 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 2 | 1032/40 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 7 | 1024 | native (7) | 1171 | 5 | multiword | 0 | 2 | 1181/60 | 2048 | 36/40 | 5 | 1638 | 2574 |
| 8 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 8 | 256 | native (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 8 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 8 | 256 | native (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 8 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1025/40 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 8 | 1024 | native (8) | 1024 | 0 | dedicated | 10 | 0 | 1025/40 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 8 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 2 | 1028/40 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 8 | 1024 | native (8) | 1024 | 0 | multiword | 0 | 2 | 1028/40 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 9 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 9 | 256 | native (9) | 228 | 4 | dedicated | 8 | 0 | 228/29 | 455 | 29/29 | 5 | 409 | 591 |
| 9 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 9 | 256 | native (9) | 228 | 4 | multiword | 0 | 1 | 228/29 | 455 | 29/29 | 5 | 409 | 591 |
| 9 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1025/40 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 9 | 1024 | native (9) | 911 | 7 | dedicated | 10 | 0 | 912/56 | 1821 | 36/36 | 5 | 1638 | 2366 |
| 9 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 2 | 1026/40 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 9 | 1024 | native (9) | 911 | 7 | multiword | 0 | 2 | 913/56 | 1821 | 36/36 | 5 | 1638 | 2366 |
| 10 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 10 | 256 | native (10) | 205 | 2 | dedicated | 8 | 0 | 205/27 | 409 | 27/27 | 5 | 409 | 409 |
| 10 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 10 | 256 | native (10) | 205 | 2 | multiword | 0 | 1 | 205/27 | 409 | 27/27 | 5 | 409 | 409 |
| 10 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 10 | 1024 | native (10) | 820 | 8 | dedicated | 10 | 0 | 820/35 | 1639 | 35/35 | 5 | 1638 | 1638 |
| 10 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 10 | 1024 | native (10) | 820 | 8 | multiword | 0 | 1 | 820/35 | 1639 | 35/35 | 5 | 1638 | 1638 |
| 11 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 11 | 256 | native (11) | 187 | 9 | dedicated | 8 | 0 | 187/27 | 419 | 27/27 | 5 | 409 | 557 |
| 11 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 11 | 256 | native (11) | 187 | 9 | multiword | 0 | 1 | 187/27 | 419 | 27/27 | 5 | 409 | 557 |
| 11 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 11 | 1024 | native (11) | 745 | 3 | dedicated | 10 | 0 | 745/33 | 1675 | 33/33 | 5 | 1638 | 2234 |
| 11 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 11 | 1024 | native (11) | 745 | 3 | multiword | 0 | 1 | 745/33 | 1675 | 33/33 | 5 | 1638 | 2234 |
| 12 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 12 | 256 | native (12) | 171 | 4 | dedicated | 8 | 0 | 171/23 | 341 | 23/23 | 5 | 409 | 545 |
| 12 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 12 | 256 | native (12) | 171 | 4 | multiword | 0 | 1 | 171/23 | 341 | 23/23 | 5 | 409 | 545 |
| 12 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 12 | 1024 | native (12) | 683 | 4 | dedicated | 10 | 0 | 683/29 | 1365 | 29/29 | 5 | 1638 | 2184 |
| 12 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 12 | 1024 | native (12) | 683 | 4 | multiword | 0 | 1 | 683/29 | 1365 | 29/29 | 5 | 1638 | 2184 |
| 13 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 13 | 256 | native (13) | 158 | 6 | dedicated | 8 | 0 | 158/25 | 394 | 25/25 | 5 | 409 | 535 |
| 13 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 13 | 256 | native (13) | 158 | 6 | multiword | 0 | 1 | 158/25 | 394 | 25/25 | 5 | 409 | 535 |
| 13 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 13 | 1024 | native (13) | 631 | 11 | dedicated | 10 | 0 | 631/32 | 1576 | 32/32 | 5 | 1638 | 2142 |
| 13 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 13 | 1024 | native (13) | 631 | 11 | multiword | 0 | 1 | 631/32 | 1576 | 32/32 | 5 | 1638 | 2142 |
| 14 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 14 | 256 | native (14) | 147 | 10 | dedicated | 8 | 0 | 147/24 | 366 | 24/24 | 5 | 409 | 526 |
| 14 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 14 | 256 | native (14) | 147 | 10 | multiword | 0 | 1 | 147/24 | 366 | 24/24 | 5 | 409 | 526 |
| 14 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 14 | 1024 | native (14) | 586 | 12 | dedicated | 10 | 0 | 586/30 | 1463 | 30/30 | 5 | 1638 | 2106 |
| 14 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 14 | 1024 | native (14) | 586 | 12 | multiword | 0 | 1 | 586/30 | 1463 | 30/30 | 5 | 1638 | 2106 |
| 15 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 15 | 256 | native (15) | 137 | 7 | dedicated | 8 | 0 | 137/23 | 375 | 23/23 | 5 | 409 | 409 |
| 15 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 15 | 256 | native (15) | 137 | 7 | multiword | 0 | 1 | 137/23 | 375 | 23/23 | 5 | 409 | 409 |
| 15 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 15 | 1024 | native (15) | 547 | 13 | dedicated | 10 | 0 | 547/30 | 1502 | 30/30 | 5 | 1638 | 1638 |
| 15 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 15 | 1024 | native (15) | 547 | 13 | multiword | 0 | 1 | 547/30 | 1502 | 30/30 | 5 | 1638 | 1638 |
| 16 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 16 | 256 | native (16) | 128 | 0 | dedicated | 7 | 0 | 128/14 | 256 | 16/16 | 5 | 409 | 511 |
| 16 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 16 | 256 | native (16) | 128 | 0 | multiword | 0 | 1 | 128/14 | 256 | 16/16 | 5 | 409 | 511 |
| 16 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 16 | 1024 | native (16) | 512 | 0 | dedicated | 9 | 0 | 512/18 | 1024 | 20/20 | 5 | 1638 | 2047 |
| 16 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 16 | 1024 | native (16) | 512 | 0 | multiword | 0 | 1 | 512/18 | 1024 | 20/20 | 5 | 1638 | 2047 |
| 17 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 17 | 256 | native (17) | 121 | 9 | dedicated | 7 | 0 | 121/20 | 361 | 22/22 | 5 | 409 | 505 |
| 17 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 17 | 256 | native (17) | 121 | 9 | multiword | 0 | 1 | 121/20 | 361 | 22/22 | 5 | 409 | 505 |
| 17 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 17 | 1024 | native (17) | 482 | 2 | dedicated | 9 | 0 | 482/24 | 1445 | 27/27 | 5 | 1638 | 2023 |
| 17 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 17 | 1024 | native (17) | 482 | 2 | multiword | 0 | 1 | 482/24 | 1445 | 27/27 | 5 | 1638 | 2023 |
| 18 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 18 | 256 | native (18) | 114 | 4 | dedicated | 7 | 0 | 114/18 | 341 | 21/21 | 5 | 409 | 500 |
| 18 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 18 | 256 | native (18) | 114 | 4 | multiword | 0 | 1 | 114/18 | 341 | 21/21 | 5 | 409 | 500 |
| 18 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 18 | 1024 | native (18) | 456 | 16 | dedicated | 9 | 0 | 456/23 | 1366 | 27/27 | 5 | 1638 | 2002 |
| 18 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 18 | 1024 | native (18) | 456 | 16 | multiword | 0 | 1 | 456/23 | 1366 | 27/27 | 5 | 1638 | 2002 |
| 19 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 19 | 256 | native (19) | 108 | 4 | dedicated | 7 | 0 | 108/20 | 350 | 22/22 | 5 | 409 | 495 |
| 19 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 19 | 256 | native (19) | 108 | 4 | multiword | 0 | 1 | 108/20 | 350 | 22/22 | 5 | 409 | 495 |
| 19 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 19 | 1024 | native (19) | 432 | 16 | dedicated | 9 | 0 | 432/25 | 1402 | 28/28 | 5 | 1638 | 1983 |
| 19 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 19 | 1024 | native (19) | 432 | 16 | multiword | 0 | 1 | 432/25 | 1402 | 28/28 | 5 | 1638 | 1983 |
| 20 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 20 | 256 | native (20) | 103 | 12 | dedicated | 7 | 0 | 103/16 | 307 | 20/20 | 5 | 409 | 409 |
| 20 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 20 | 256 | native (20) | 103 | 12 | multiword | 0 | 1 | 103/16 | 307 | 20/20 | 5 | 409 | 409 |
| 20 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 20 | 1024 | native (20) | 410 | 8 | dedicated | 9 | 0 | 410/20 | 1229 | 25/25 | 5 | 1638 | 1638 |
| 20 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 20 | 1024 | native (20) | 410 | 8 | multiword | 0 | 1 | 410/20 | 1229 | 25/25 | 5 | 1638 | 1638 |
| 21 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 21 | 256 | native (21) | 98 | 10 | dedicated | 7 | 0 | 98/18 | 341 | 21/21 | 5 | 409 | 487 |
| 21 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 21 | 256 | native (21) | 98 | 10 | multiword | 0 | 1 | 98/18 | 341 | 21/21 | 5 | 409 | 487 |
| 21 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 21 | 1024 | native (21) | 391 | 19 | dedicated | 9 | 0 | 391/23 | 1366 | 27/27 | 5 | 1638 | 1950 |
| 21 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 21 | 1024 | native (21) | 391 | 19 | multiword | 0 | 1 | 391/23 | 1366 | 27/27 | 5 | 1638 | 1950 |
| 22 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 22 | 256 | native (22) | 94 | 20 | dedicated | 7 | 0 | 94/17 | 326 | 21/21 | 5 | 409 | 483 |
| 22 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 22 | 256 | native (22) | 94 | 20 | multiword | 0 | 1 | 94/17 | 326 | 21/21 | 5 | 409 | 483 |
| 22 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 22 | 1024 | native (22) | 373 | 14 | dedicated | 9 | 0 | 373/22 | 1303 | 26/26 | 5 | 1638 | 1936 |
| 22 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 22 | 1024 | native (22) | 373 | 14 | multiword | 0 | 1 | 373/22 | 1303 | 26/26 | 5 | 1638 | 1936 |
| 23 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 23 | 256 | native (23) | 90 | 22 | dedicated | 7 | 0 | 90/17 | 334 | 21/21 | 5 | 409 | 480 |
| 23 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 23 | 256 | native (23) | 90 | 22 | multiword | 0 | 1 | 90/17 | 334 | 21/21 | 5 | 409 | 480 |
| 23 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 23 | 1024 | native (23) | 357 | 19 | dedicated | 9 | 0 | 357/23 | 1336 | 27/27 | 5 | 1638 | 1923 |
| 23 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 23 | 1024 | native (23) | 357 | 19 | multiword | 0 | 1 | 357/23 | 1336 | 27/27 | 5 | 1638 | 1923 |
| 24 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 24 | 256 | native (24) | 86 | 16 | dedicated | 7 | 0 | 86/8 | 256 | 16/16 | 5 | 409 | 477 |
| 24 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 24 | 256 | native (24) | 86 | 16 | multiword | 0 | 1 | 86/8 | 256 | 16/16 | 5 | 409 | 477 |
| 24 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 24 | 1024 | native (24) | 342 | 16 | dedicated | 9 | 0 | 342/10 | 1024 | 20/20 | 5 | 1638 | 1911 |
| 24 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 24 | 1024 | native (24) | 342 | 16 | multiword | 0 | 1 | 342/10 | 1024 | 20/20 | 5 | 1638 | 1911 |
| 25 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 25 | 256 | native (25) | 82 | 2 | dedicated | 7 | 0 | 82/16 | 327 | 20/20 | 5 | 409 | 409 |
| 25 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 25 | 256 | native (25) | 82 | 2 | multiword | 0 | 1 | 82/16 | 327 | 20/20 | 5 | 409 | 409 |
| 25 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 25 | 1024 | native (25) | 328 | 8 | dedicated | 9 | 0 | 328/22 | 1311 | 26/26 | 5 | 1638 | 1638 |
| 25 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 25 | 1024 | native (25) | 328 | 8 | multiword | 0 | 1 | 328/22 | 1311 | 26/26 | 5 | 1638 | 1638 |
| 26 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 26 | 256 | native (26) | 79 | 6 | dedicated | 7 | 0 | 79/14 | 315 | 19/19 | 5 | 409 | 472 |
| 26 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 26 | 256 | native (26) | 79 | 6 | multiword | 0 | 1 | 79/14 | 315 | 19/19 | 5 | 409 | 472 |
| 26 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 26 | 1024 | native (26) | 316 | 24 | dedicated | 9 | 0 | 316/19 | 1261 | 25/25 | 5 | 1638 | 1890 |
| 26 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 26 | 1024 | native (26) | 316 | 24 | multiword | 0 | 1 | 316/19 | 1261 | 25/25 | 5 | 1638 | 1890 |
| 27 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 27 | 256 | native (27) | 76 | 4 | dedicated | 7 | 0 | 76/16 | 322 | 20/20 | 5 | 409 | 469 |
| 27 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 27 | 256 | native (27) | 76 | 4 | multiword | 0 | 1 | 76/16 | 322 | 20/20 | 5 | 409 | 469 |
| 27 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 27 | 1024 | native (27) | 304 | 16 | dedicated | 9 | 0 | 304/20 | 1290 | 25/25 | 5 | 1638 | 1881 |
| 27 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 27 | 1024 | native (27) | 304 | 16 | multiword | 0 | 1 | 304/20 | 1290 | 25/25 | 5 | 1638 | 1881 |
| 28 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 28 | 256 | native (28) | 74 | 24 | dedicated | 7 | 0 | 74/13 | 293 | 19/19 | 5 | 409 | 468 |
| 28 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 28 | 256 | native (28) | 74 | 24 | multiword | 0 | 1 | 74/13 | 293 | 19/19 | 5 | 409 | 468 |
| 28 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 28 | 1024 | native (28) | 293 | 12 | dedicated | 9 | 0 | 293/16 | 1170 | 23/23 | 5 | 1638 | 1872 |
| 28 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 28 | 1024 | native (28) | 293 | 12 | multiword | 0 | 1 | 293/16 | 1170 | 23/23 | 5 | 1638 | 1872 |
| 29 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 29 | 256 | native (29) | 71 | 11 | dedicated | 7 | 0 | 71/14 | 318 | 19/19 | 5 | 409 | 465 |
| 29 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 29 | 256 | native (29) | 71 | 11 | multiword | 0 | 1 | 71/14 | 318 | 19/19 | 5 | 409 | 465 |
| 29 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 29 | 1024 | native (29) | 283 | 15 | dedicated | 9 | 0 | 283/18 | 1271 | 24/24 | 5 | 1638 | 1864 |
| 29 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 29 | 1024 | native (29) | 283 | 15 | multiword | 0 | 1 | 283/18 | 1271 | 24/24 | 5 | 1638 | 1864 |
| 30 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 30 | 256 | native (30) | 69 | 22 | dedicated | 7 | 0 | 69/16 | 307 | 20/20 | 5 | 409 | 409 |
| 30 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 30 | 256 | native (30) | 69 | 22 | multiword | 0 | 1 | 69/16 | 307 | 20/20 | 5 | 409 | 409 |
| 30 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 30 | 1024 | native (30) | 274 | 28 | dedicated | 9 | 0 | 274/19 | 1229 | 25/25 | 5 | 1638 | 1638 |
| 30 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 30 | 1024 | native (30) | 274 | 28 | multiword | 0 | 1 | 274/19 | 1229 | 25/25 | 5 | 1638 | 1638 |
| 31 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 31 | 256 | native (31) | 67 | 29 | dedicated | 7 | 0 | 67/17 | 314 | 21/21 | 5 | 409 | 461 |
| 31 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 31 | 256 | native (31) | 67 | 29 | multiword | 0 | 1 | 67/17 | 314 | 21/21 | 5 | 409 | 461 |
| 31 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 31 | 1024 | native (31) | 265 | 23 | dedicated | 9 | 0 | 265/22 | 1255 | 26/26 | 5 | 1638 | 1850 |
| 31 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 31 | 1024 | native (31) | 265 | 23 | multiword | 0 | 1 | 265/22 | 1255 | 26/26 | 5 | 1638 | 1850 |
| 32 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 32 | 256 | native (32) | 64 | 0 | dedicated | 6 | 0 | 64/12 | 256 | 16/16 | 5 | 409 | 460 |
| 32 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 32 | 256 | native (32) | 64 | 0 | multiword | 0 | 1 | 64/12 | 256 | 16/16 | 5 | 409 | 460 |
| 32 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 32 | 1024 | native (32) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 1024 | 20/20 | 5 | 1638 | 1842 |
| 32 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 32 | 1024 | native (32) | 256 | 0 | multiword | 0 | 1 | 256/16 | 1024 | 20/20 | 5 | 1638 | 1842 |
| 33 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 33 | 256 | native (33) | 63 | 31 | dedicated | 6 | 0 | 63/16 | 311 | 21/21 | 5 | 409 | 458 |
| 33 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 33 | 256 | native (33) | 63 | 31 | multiword | 0 | 1 | 63/16 | 311 | 21/21 | 5 | 409 | 458 |
| 33 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 33 | 1024 | native (33) | 249 | 25 | dedicated | 8 | 0 | 249/21 | 1241 | 26/26 | 5 | 1638 | 1837 |
| 33 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 33 | 1024 | native (33) | 249 | 25 | multiword | 0 | 1 | 249/21 | 1241 | 26/26 | 5 | 1638 | 1837 |
| 34 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 34 | 256 | native (34) | 61 | 26 | dedicated | 6 | 0 | 61/15 | 301 | 20/20 | 5 | 409 | 457 |
| 34 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 34 | 256 | native (34) | 61 | 26 | multiword | 0 | 1 | 61/15 | 301 | 20/20 | 5 | 409 | 457 |
| 34 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 34 | 1024 | native (34) | 241 | 2 | dedicated | 8 | 0 | 241/17 | 1204 | 24/24 | 5 | 1638 | 1830 |
| 34 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 34 | 1024 | native (34) | 241 | 2 | multiword | 0 | 1 | 241/17 | 1204 | 24/24 | 5 | 1638 | 1830 |
| 35 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 35 | 256 | native (35) | 59 | 17 | dedicated | 6 | 0 | 59/11 | 307 | 18/18 | 5 | 409 | 409 |
| 35 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 35 | 256 | native (35) | 59 | 17 | multiword | 0 | 1 | 59/11 | 307 | 18/18 | 5 | 409 | 409 |
| 35 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 35 | 1024 | native (35) | 235 | 33 | dedicated | 8 | 0 | 235/16 | 1229 | 24/24 | 5 | 1638 | 1638 |
| 35 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 35 | 1024 | native (35) | 235 | 33 | multiword | 0 | 1 | 235/16 | 1229 | 24/24 | 5 | 1638 | 1638 |
| 36 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 36 | 256 | native (36) | 57 | 4 | dedicated | 6 | 0 | 57/11 | 284 | 18/18 | 5 | 409 | 454 |
| 36 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 36 | 256 | native (36) | 57 | 4 | multiword | 0 | 1 | 57/11 | 284 | 18/18 | 5 | 409 | 454 |
| 36 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 36 | 1024 | native (36) | 228 | 16 | dedicated | 8 | 0 | 228/15 | 1138 | 23/23 | 5 | 1638 | 1820 |
| 36 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 36 | 1024 | native (36) | 228 | 16 | multiword | 0 | 1 | 228/15 | 1138 | 23/23 | 5 | 1638 | 1820 |
| 37 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 37 | 256 | native (37) | 56 | 24 | dedicated | 6 | 0 | 56/13 | 305 | 19/19 | 5 | 409 | 453 |
| 37 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 37 | 256 | native (37) | 56 | 24 | multiword | 0 | 1 | 56/13 | 305 | 19/19 | 5 | 409 | 453 |
| 37 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 37 | 1024 | native (37) | 222 | 22 | dedicated | 8 | 0 | 222/15 | 1218 | 23/23 | 5 | 1638 | 1815 |
| 37 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 37 | 1024 | native (37) | 222 | 22 | multiword | 0 | 1 | 222/15 | 1218 | 23/23 | 5 | 1638 | 1815 |
| 38 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 38 | 256 | native (38) | 54 | 4 | dedicated | 6 | 0 | 54/11 | 296 | 18/18 | 5 | 409 | 452 |
| 38 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 38 | 256 | native (38) | 54 | 4 | multiword | 0 | 1 | 54/11 | 296 | 18/18 | 5 | 409 | 452 |
| 38 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 38 | 1024 | native (38) | 216 | 16 | dedicated | 8 | 0 | 216/15 | 1186 | 23/23 | 5 | 1638 | 1810 |
| 38 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 38 | 1024 | native (38) | 216 | 16 | multiword | 0 | 1 | 216/15 | 1186 | 23/23 | 5 | 1638 | 1810 |
| 39 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 39 | 256 | native (39) | 53 | 19 | dedicated | 6 | 0 | 53/11 | 302 | 18/18 | 5 | 409 | 451 |
| 39 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 39 | 256 | native (39) | 53 | 19 | multiword | 0 | 1 | 53/11 | 302 | 18/18 | 5 | 409 | 451 |
| 39 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 39 | 1024 | native (39) | 211 | 37 | dedicated | 8 | 0 | 211/16 | 1208 | 24/24 | 5 | 1638 | 1806 |
| 39 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 39 | 1024 | native (39) | 211 | 37 | multiword | 0 | 1 | 211/16 | 1208 | 24/24 | 5 | 1638 | 1806 |
| 40 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 40 | 256 | native (40) | 52 | 32 | dedicated | 6 | 0 | 52/7 | 256 | 16/16 | 5 | 409 | 409 |
| 40 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 40 | 256 | native (40) | 52 | 32 | multiword | 0 | 1 | 52/7 | 256 | 16/16 | 5 | 409 | 409 |
| 40 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 40 | 1024 | native (40) | 205 | 8 | dedicated | 8 | 0 | 205/9 | 1024 | 20/20 | 5 | 1638 | 1638 |
| 40 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 40 | 1024 | native (40) | 205 | 8 | multiword | 0 | 1 | 205/9 | 1024 | 20/20 | 5 | 1638 | 1638 |
| 41 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 41 | 256 | native (41) | 50 | 2 | dedicated | 6 | 0 | 50/11 | 299 | 18/18 | 5 | 409 | 449 |
| 41 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 41 | 256 | native (41) | 50 | 2 | multiword | 0 | 1 | 50/11 | 299 | 18/18 | 5 | 409 | 449 |
| 41 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 41 | 1024 | native (41) | 200 | 8 | dedicated | 8 | 0 | 200/17 | 1199 | 24/24 | 5 | 1638 | 1798 |
| 41 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 41 | 1024 | native (41) | 200 | 8 | multiword | 0 | 1 | 200/17 | 1199 | 24/24 | 5 | 1638 | 1798 |
| 42 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 42 | 256 | native (42) | 49 | 10 | dedicated | 6 | 0 | 49/11 | 292 | 18/18 | 5 | 409 | 448 |
| 42 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 42 | 256 | native (42) | 49 | 10 | multiword | 0 | 1 | 49/11 | 292 | 18/18 | 5 | 409 | 448 |
| 42 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 42 | 1024 | native (42) | 196 | 40 | dedicated | 8 | 0 | 196/14 | 1171 | 23/23 | 5 | 1638 | 1794 |
| 42 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 42 | 1024 | native (42) | 196 | 40 | multiword | 0 | 1 | 196/14 | 1171 | 23/23 | 5 | 1638 | 1794 |
| 43 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 43 | 256 | native (43) | 48 | 16 | dedicated | 6 | 0 | 48/13 | 298 | 19/19 | 5 | 409 | 447 |
| 43 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 43 | 256 | native (43) | 48 | 16 | multiword | 0 | 1 | 48/13 | 298 | 19/19 | 5 | 409 | 447 |
| 43 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 43 | 1024 | native (43) | 191 | 21 | dedicated | 8 | 0 | 191/15 | 1191 | 23/23 | 5 | 1638 | 1790 |
| 43 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 43 | 1024 | native (43) | 191 | 21 | multiword | 0 | 1 | 191/15 | 1191 | 23/23 | 5 | 1638 | 1790 |
| 44 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 44 | 256 | native (44) | 47 | 20 | dedicated | 6 | 0 | 47/9 | 279 | 17/17 | 5 | 409 | 446 |
| 44 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 44 | 256 | native (44) | 47 | 20 | multiword | 0 | 1 | 47/9 | 279 | 17/17 | 5 | 409 | 446 |
| 44 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 44 | 1024 | native (44) | 187 | 36 | dedicated | 8 | 0 | 187/13 | 1117 | 22/22 | 5 | 1638 | 1787 |
| 44 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 44 | 1024 | native (44) | 187 | 36 | multiword | 0 | 1 | 187/13 | 1117 | 22/22 | 5 | 1638 | 1787 |
| 45 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 45 | 256 | native (45) | 46 | 22 | dedicated | 6 | 0 | 46/9 | 296 | 17/17 | 5 | 409 | 409 |
| 45 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 45 | 256 | native (45) | 46 | 22 | multiword | 0 | 1 | 46/9 | 296 | 17/17 | 5 | 409 | 409 |
| 45 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 45 | 1024 | native (45) | 183 | 43 | dedicated | 8 | 0 | 183/14 | 1184 | 23/23 | 5 | 1638 | 1638 |
| 45 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 45 | 1024 | native (45) | 183 | 43 | multiword | 0 | 1 | 183/14 | 1184 | 23/23 | 5 | 1638 | 1638 |
| 46 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 46 | 256 | native (46) | 45 | 22 | dedicated | 6 | 0 | 45/9 | 289 | 17/17 | 5 | 409 | 445 |
| 46 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 46 | 256 | native (46) | 45 | 22 | multiword | 0 | 1 | 45/9 | 289 | 17/17 | 5 | 409 | 445 |
| 46 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 46 | 1024 | native (46) | 179 | 42 | dedicated | 8 | 0 | 179/14 | 1158 | 23/23 | 5 | 1638 | 1781 |
| 46 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 46 | 1024 | native (46) | 179 | 42 | multiword | 0 | 1 | 179/14 | 1158 | 23/23 | 5 | 1638 | 1781 |
| 47 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 47 | 256 | native (47) | 44 | 20 | dedicated | 6 | 0 | 44/9 | 294 | 17/17 | 5 | 409 | 444 |
| 47 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 47 | 256 | native (47) | 44 | 20 | multiword | 0 | 1 | 44/9 | 294 | 17/17 | 5 | 409 | 444 |
| 47 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 47 | 1024 | native (47) | 175 | 33 | dedicated | 8 | 0 | 175/13 | 1177 | 22/22 | 5 | 1638 | 1778 |
| 47 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 47 | 1024 | native (47) | 175 | 33 | multiword | 0 | 1 | 175/13 | 1177 | 22/22 | 5 | 1638 | 1778 |
| 48 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 48 | 256 | native (48) | 43 | 16 | dedicated | 6 | 0 | 43/7 | 256 | 16/16 | 5 | 409 | 443 |
| 48 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 48 | 256 | native (48) | 43 | 16 | multiword | 0 | 1 | 43/7 | 256 | 16/16 | 5 | 409 | 443 |
| 48 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 48 | 1024 | native (48) | 171 | 16 | dedicated | 8 | 0 | 171/9 | 1024 | 20/20 | 5 | 1638 | 1774 |
| 48 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 48 | 1024 | native (48) | 171 | 16 | multiword | 0 | 1 | 171/9 | 1024 | 20/20 | 5 | 1638 | 1774 |
| 49 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 49 | 256 | native (49) | 42 | 10 | dedicated | 6 | 0 | 42/9 | 292 | 17/17 | 5 | 409 | 442 |
| 49 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 49 | 256 | native (49) | 42 | 10 | multiword | 0 | 1 | 42/9 | 292 | 17/17 | 5 | 409 | 442 |
| 49 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 49 | 1024 | native (49) | 168 | 40 | dedicated | 8 | 0 | 168/11 | 1171 | 21/21 | 5 | 1638 | 1772 |
| 49 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 49 | 1024 | native (49) | 168 | 40 | multiword | 0 | 1 | 168/11 | 1171 | 21/21 | 5 | 1638 | 1772 |
| 50 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 50 | 256 | native (50) | 41 | 2 | dedicated | 6 | 0 | 41/9 | 286 | 17/17 | 5 | 409 | 409 |
| 50 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 50 | 256 | native (50) | 41 | 2 | multiword | 0 | 1 | 41/9 | 286 | 17/17 | 5 | 409 | 409 |
| 50 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 50 | 1024 | native (50) | 164 | 8 | dedicated | 8 | 0 | 164/15 | 1147 | 23/23 | 5 | 1638 | 1638 |
| 50 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 50 | 1024 | native (50) | 164 | 8 | multiword | 0 | 1 | 164/15 | 1147 | 23/23 | 5 | 1638 | 1638 |
| 51 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 51 | 256 | native (51) | 41 | 43 | dedicated | 6 | 0 | 41/13 | 291 | 19/19 | 5 | 409 | 441 |
| 51 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 51 | 256 | native (51) | 41 | 43 | multiword | 0 | 1 | 41/13 | 291 | 19/19 | 5 | 409 | 441 |
| 51 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 51 | 1024 | native (51) | 161 | 19 | dedicated | 8 | 0 | 161/15 | 1164 | 23/23 | 5 | 1638 | 1766 |
| 51 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 51 | 1024 | native (51) | 161 | 19 | multiword | 0 | 1 | 161/15 | 1164 | 23/23 | 5 | 1638 | 1766 |
| 52 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 52 | 256 | native (52) | 40 | 32 | dedicated | 6 | 0 | 40/9 | 276 | 17/17 | 5 | 409 | 441 |
| 52 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 52 | 256 | native (52) | 40 | 32 | multiword | 0 | 1 | 40/9 | 276 | 17/17 | 5 | 409 | 441 |
| 52 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 52 | 1024 | native (52) | 158 | 24 | dedicated | 8 | 0 | 158/11 | 1103 | 21/21 | 5 | 1638 | 1764 |
| 52 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 52 | 1024 | native (52) | 158 | 24 | multiword | 0 | 1 | 158/11 | 1103 | 21/21 | 5 | 1638 | 1764 |
| 53 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 53 | 256 | native (53) | 39 | 19 | dedicated | 6 | 0 | 39/7 | 290 | 16/16 | 5 | 409 | 440 |
| 53 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 53 | 256 | native (53) | 39 | 19 | multiword | 0 | 1 | 39/7 | 290 | 16/16 | 5 | 409 | 440 |
| 53 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 53 | 1024 | native (53) | 155 | 23 | dedicated | 8 | 0 | 155/9 | 1159 | 20/20 | 5 | 1638 | 1762 |
| 53 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 53 | 1024 | native (53) | 155 | 23 | multiword | 0 | 1 | 155/9 | 1159 | 20/20 | 5 | 1638 | 1762 |
| 54 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 54 | 256 | native (54) | 38 | 4 | dedicated | 6 | 0 | 38/9 | 284 | 17/17 | 5 | 409 | 439 |
| 54 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 54 | 256 | native (54) | 38 | 4 | multiword | 0 | 1 | 38/9 | 284 | 17/17 | 5 | 409 | 439 |
| 54 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 54 | 1024 | native (54) | 152 | 16 | dedicated | 8 | 0 | 152/13 | 1138 | 22/22 | 5 | 1638 | 1759 |
| 54 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 54 | 1024 | native (54) | 152 | 16 | multiword | 0 | 1 | 152/13 | 1138 | 22/22 | 5 | 1638 | 1759 |
| 55 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 55 | 256 | native (55) | 38 | 42 | dedicated | 6 | 0 | 38/7 | 289 | 16/16 | 5 | 409 | 409 |
| 55 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 55 | 256 | native (55) | 38 | 42 | multiword | 0 | 1 | 38/7 | 289 | 16/16 | 5 | 409 | 409 |
| 55 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 55 | 1024 | native (55) | 149 | 3 | dedicated | 8 | 0 | 149/9 | 1154 | 20/20 | 5 | 1638 | 1638 |
| 55 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 55 | 1024 | native (55) | 149 | 3 | multiword | 0 | 1 | 149/9 | 1154 | 20/20 | 5 | 1638 | 1638 |
| 56 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 56 | 256 | native (56) | 37 | 24 | dedicated | 6 | 0 | 37/7 | 256 | 16/16 | 5 | 409 | 438 |
| 56 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 56 | 256 | native (56) | 37 | 24 | multiword | 0 | 1 | 37/7 | 256 | 16/16 | 5 | 409 | 438 |
| 56 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 56 | 1024 | native (56) | 147 | 40 | dedicated | 8 | 0 | 147/9 | 1024 | 20/20 | 5 | 1638 | 1755 |
| 56 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 56 | 1024 | native (56) | 147 | 40 | multiword | 0 | 1 | 147/9 | 1024 | 20/20 | 5 | 1638 | 1755 |
| 57 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 57 | 256 | native (57) | 36 | 4 | dedicated | 6 | 0 | 36/13 | 287 | 19/19 | 5 | 409 | 437 |
| 57 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 57 | 256 | native (57) | 36 | 4 | multiword | 0 | 1 | 36/13 | 287 | 19/19 | 5 | 409 | 437 |
| 57 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 57 | 1024 | native (57) | 144 | 16 | dedicated | 8 | 0 | 144/17 | 1150 | 24/24 | 5 | 1638 | 1753 |
| 57 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 57 | 1024 | native (57) | 144 | 16 | multiword | 0 | 1 | 144/17 | 1150 | 24/24 | 5 | 1638 | 1753 |
| 58 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 58 | 256 | native (58) | 36 | 40 | dedicated | 6 | 0 | 36/9 | 283 | 17/17 | 5 | 409 | 437 |
| 58 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 58 | 256 | native (58) | 36 | 40 | multiword | 0 | 1 | 36/9 | 283 | 17/17 | 5 | 409 | 437 |
| 58 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 58 | 1024 | native (58) | 142 | 44 | dedicated | 8 | 0 | 142/11 | 1130 | 21/21 | 5 | 1638 | 1751 |
| 58 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 58 | 1024 | native (58) | 142 | 44 | multiword | 0 | 1 | 142/11 | 1130 | 21/21 | 5 | 1638 | 1751 |
| 59 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 59 | 256 | native (59) | 35 | 17 | dedicated | 6 | 0 | 35/9 | 286 | 17/17 | 5 | 409 | 437 |
| 59 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 59 | 256 | native (59) | 35 | 17 | multiword | 0 | 1 | 35/9 | 286 | 17/17 | 5 | 409 | 437 |
| 59 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 59 | 1024 | native (59) | 139 | 9 | dedicated | 8 | 0 | 139/11 | 1145 | 21/21 | 5 | 1638 | 1749 |
| 59 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 59 | 1024 | native (59) | 139 | 9 | multiword | 0 | 1 | 139/11 | 1145 | 21/21 | 5 | 1638 | 1749 |
| 60 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 60 | 256 | native (60) | 35 | 52 | dedicated | 6 | 0 | 35/11 | 273 | 18/18 | 5 | 409 | 409 |
| 60 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 60 | 256 | native (60) | 35 | 52 | multiword | 0 | 1 | 35/11 | 273 | 18/18 | 5 | 409 | 409 |
| 60 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 60 | 1024 | native (60) | 137 | 28 | dedicated | 8 | 0 | 137/13 | 1092 | 22/22 | 5 | 1638 | 1638 |
| 60 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 60 | 1024 | native (60) | 137 | 28 | multiword | 0 | 1 | 137/13 | 1092 | 22/22 | 5 | 1638 | 1638 |
| 61 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 61 | 256 | native (61) | 34 | 26 | dedicated | 6 | 0 | 34/11 | 285 | 18/18 | 5 | 409 | 436 |
| 61 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 61 | 256 | native (61) | 34 | 26 | multiword | 0 | 1 | 34/11 | 285 | 18/18 | 5 | 409 | 436 |
| 61 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 61 | 1024 | native (61) | 135 | 43 | dedicated | 8 | 0 | 135/13 | 1142 | 22/22 | 5 | 1638 | 1746 |
| 61 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 61 | 1024 | native (61) | 135 | 43 | multiword | 0 | 1 | 135/13 | 1142 | 22/22 | 5 | 1638 | 1746 |
| 62 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 62 | 256 | native (62) | 34 | 60 | dedicated | 6 | 0 | 34/12 | 281 | 19/19 | 5 | 409 | 435 |
| 62 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 62 | 256 | native (62) | 34 | 60 | multiword | 0 | 1 | 34/12 | 281 | 19/19 | 5 | 409 | 435 |
| 62 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 62 | 1024 | native (62) | 133 | 54 | dedicated | 8 | 0 | 133/17 | 1123 | 24/24 | 5 | 1638 | 1744 |
| 62 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 62 | 1024 | native (62) | 133 | 54 | multiword | 0 | 1 | 133/17 | 1123 | 24/24 | 5 | 1638 | 1744 |
| 63 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 63 | 256 | native (63) | 33 | 31 | dedicated | 6 | 0 | 33/13 | 284 | 19/19 | 5 | 409 | 435 |
| 63 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 63 | 256 | native (63) | 33 | 31 | multiword | 0 | 1 | 33/13 | 284 | 19/19 | 5 | 409 | 435 |
| 63 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 63 | 1024 | native (63) | 131 | 61 | dedicated | 8 | 0 | 131/18 | 1138 | 25/25 | 5 | 1638 | 1742 |
| 63 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 63 | 1024 | native (63) | 131 | 61 | multiword | 0 | 1 | 131/18 | 1138 | 25/25 | 5 | 1638 | 1742 |
| 64 | 256 | byte (8) | 256 | 0 | dedicated | 8 | 0 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 64 | 256 | native (64) | 32 | 0 | dedicated | 5 | 0 | 32/10 | 256 | 16/16 | 5 | 409 | 434 |
| 64 | 256 | byte (8) | 256 | 0 | multiword | 0 | 1 | 256/16 | 256 | 0/16 | 5 | 409 | 613 |
| 64 | 256 | native (64) | 32 | 0 | multiword | 0 | 1 | 32/10 | 256 | 16/16 | 5 | 409 | 434 |
| 64 | 1024 | byte (8) | 1024 | 0 | dedicated | 10 | 0 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 64 | 1024 | native (64) | 128 | 0 | dedicated | 7 | 0 | 128/14 | 1024 | 20/20 | 5 | 1638 | 1740 |
| 64 | 1024 | byte (8) | 1024 | 0 | multiword | 0 | 1 | 1024/20 | 1024 | 0/20 | 5 | 1638 | 2457 |
| 64 | 1024 | native (64) | 128 | 0 | multiword | 0 | 1 | 128/14 | 1024 | 20/20 | 5 | 1638 | 1740 |

## Ranking

Ordered by total [modeled clock cycles](../README.md#reading-the-results) in the sequential model. Equal totals tie. Each row links to its exact implementation and programs.

| Place | Processor | RAM bytes | Operands | Device | single_cycle | sequential | slow_ram |
|---:|---|---:|---|---|---:|---:|---:|
| 1 | [32b-28r-25i-Virginia](#cpu-1) | 1024 | register | mmio | 48,406 | 66,439 | 71,373 |
| 1 | [32b-30r-25i-Virginia](#cpu-2) | 1024 | register | mmio | 48,406 | 66,439 | 71,373 |
| 1 | [32b-32r-25i-Virginia](#cpu-3) | 1024 | register | mmio | 48,406 | 66,439 | 71,373 |
| 4 | [32b-28r-30i-Virginia-Clara](#cpu-4) | 1024 | retained | mmio | 48,434 | 66,467 | 71,401 |
| 4 | [32b-30r-30i-Virginia-Clara](#cpu-5) | 1024 | retained | mmio | 48,434 | 66,467 | 71,401 |
| 4 | [32b-32r-30i-Virginia-Clara](#cpu-6) | 1024 | retained | mmio | 48,434 | 66,467 | 71,401 |
| 7 | [32b-28r-27i-Zoe](#cpu-7) | 1024 | register | ports | 48,844 | 66,658 | 71,154 |
| 7 | [32b-30r-27i-Zoe](#cpu-8) | 1024 | register | ports | 48,844 | 66,658 | 71,154 |
| 7 | [32b-32r-27i-Zoe](#cpu-9) | 1024 | register | ports | 48,844 | 66,658 | 71,154 |
| 10 | [32b-28r-32i-Zoe-Clara](#cpu-10) | 1024 | retained | ports | 48,872 | 66,686 | 71,182 |
| 10 | [32b-30r-32i-Zoe-Clara](#cpu-11) | 1024 | retained | ports | 48,872 | 66,686 | 71,182 |
| 10 | [32b-32r-32i-Zoe-Clara](#cpu-12) | 1024 | retained | ports | 48,872 | 66,686 | 71,182 |
| 13 | [32b-28r-26i-Virginia-Elena](#cpu-13) | 1024 | direct | mmio | 49,173 | 69,688 | 79,586 |
| 13 | [32b-30r-26i-Virginia-Elena](#cpu-14) | 1024 | direct | mmio | 49,173 | 69,688 | 79,586 |
| 13 | [32b-32r-26i-Virginia-Elena](#cpu-15) | 1024 | direct | mmio | 49,173 | 69,688 | 79,586 |
| 16 | [32b-28r-28i-Zoe-Elena](#cpu-16) | 1024 | direct | ports | 49,611 | 69,907 | 79,367 |
| 16 | [32b-30r-28i-Zoe-Elena](#cpu-17) | 1024 | direct | ports | 49,611 | 69,907 | 79,367 |
| 16 | [32b-32r-28i-Zoe-Elena](#cpu-18) | 1024 | direct | ports | 49,611 | 69,907 | 79,367 |
| 19 | [32b-28r-30i-Virginia-Lucia](#cpu-19) | 1024 | address | mmio | 49,675 | 70,190 | 80,088 |
| 19 | [32b-30r-30i-Virginia-Lucia](#cpu-20) | 1024 | address | mmio | 49,675 | 70,190 | 80,088 |
| 19 | [32b-32r-30i-Virginia-Lucia](#cpu-21) | 1024 | address | mmio | 49,675 | 70,190 | 80,088 |
| 22 | [32b-28r-32i-Zoe-Lucia](#cpu-22) | 1024 | address | ports | 50,113 | 70,409 | 79,869 |
| 22 | [32b-30r-32i-Zoe-Lucia](#cpu-23) | 1024 | address | ports | 50,113 | 70,409 | 79,869 |
| 22 | [32b-32r-32i-Zoe-Lucia](#cpu-24) | 1024 | address | ports | 50,113 | 70,409 | 79,869 |
| 25 | [32b-28r-24i-Valeria](#cpu-25) | 1024 | register | mmio | 66,510 | 71,027 | 75,961 |
| 25 | [32b-30r-24i-Valeria](#cpu-26) | 1024 | register | mmio | 66,510 | 71,027 | 75,961 |
| 25 | [32b-32r-24i-Valeria](#cpu-27) | 1024 | register | mmio | 66,510 | 71,027 | 75,961 |
| 28 | [32b-28r-29i-Valeria-Clara](#cpu-28) | 1024 | retained | mmio | 66,538 | 71,055 | 75,989 |
| 28 | [32b-30r-29i-Valeria-Clara](#cpu-29) | 1024 | retained | mmio | 66,538 | 71,055 | 75,989 |
| 28 | [32b-32r-29i-Valeria-Clara](#cpu-30) | 1024 | retained | mmio | 66,538 | 71,055 | 75,989 |
| 31 | [32b-28r-26i-Vera](#cpu-31) | 1024 | register | ports | 66,948 | 71,246 | 75,742 |
| 31 | [32b-30r-26i-Vera](#cpu-32) | 1024 | register | ports | 66,948 | 71,246 | 75,742 |
| 31 | [32b-32r-26i-Vera](#cpu-33) | 1024 | register | ports | 66,948 | 71,246 | 75,742 |
| 34 | [32b-28r-31i-Vera-Clara](#cpu-34) | 1024 | retained | ports | 66,976 | 71,274 | 75,770 |
| 34 | [32b-30r-31i-Vera-Clara](#cpu-35) | 1024 | retained | ports | 66,976 | 71,274 | 75,770 |
| 34 | [32b-32r-31i-Vera-Clara](#cpu-36) | 1024 | retained | ports | 66,976 | 71,274 | 75,770 |
| 37 | [32b-28r-25i-Valeria-Elena](#cpu-37) | 1024 | direct | mmio | 67,277 | 74,276 | 84,174 |
| 37 | [32b-30r-25i-Valeria-Elena](#cpu-38) | 1024 | direct | mmio | 67,277 | 74,276 | 84,174 |
| 37 | [32b-32r-25i-Valeria-Elena](#cpu-39) | 1024 | direct | mmio | 67,277 | 74,276 | 84,174 |
| 40 | [32b-28r-27i-Vera-Elena](#cpu-40) | 1024 | direct | ports | 67,715 | 74,495 | 83,955 |
| 40 | [32b-30r-27i-Vera-Elena](#cpu-41) | 1024 | direct | ports | 67,715 | 74,495 | 83,955 |
| 40 | [32b-32r-27i-Vera-Elena](#cpu-42) | 1024 | direct | ports | 67,715 | 74,495 | 83,955 |
| 43 | [32b-28r-29i-Valeria-Lucia](#cpu-43) | 1024 | address | mmio | 67,779 | 74,778 | 84,676 |
| 43 | [32b-30r-29i-Valeria-Lucia](#cpu-44) | 1024 | address | mmio | 67,779 | 74,778 | 84,676 |
| 43 | [32b-32r-29i-Valeria-Lucia](#cpu-45) | 1024 | address | mmio | 67,779 | 74,778 | 84,676 |
| 46 | [32b-28r-31i-Vera-Lucia](#cpu-46) | 1024 | address | ports | 68,217 | 74,997 | 84,457 |
| 46 | [32b-30r-31i-Vera-Lucia](#cpu-47) | 1024 | address | ports | 68,217 | 74,997 | 84,457 |
| 46 | [32b-32r-31i-Vera-Lucia](#cpu-48) | 1024 | address | ports | 68,217 | 74,997 | 84,457 |

## Hardware comparison

576 complete processor circuits ran the compiled inputs. Every row passed the peripheral trace, RAM write sequence and retired instruction count for every input.

Sorted by cycles × depth, a relative time estimate assuming one delay unit per generic logic cell. Register setup, wiring and external zero-wait instruction/data memory delays are excluded. Cells count synthesized logic and flip-flops equally. Physical area, nanoseconds and transistor count are unmeasured.

| Processor | Address adder | Data adder bits | [Divider](../README.md#divider-implementations) | Simulated cycles | Generic cells | Flip-flops included | Logic depth | Cycles × depth |
|---|---|---:|---|---:|---:|---:|---:|---:|
| [32b-28r-25i-Virginia · 1024 B](#cpu-1) | shared | 32 | iterative32 | 49,615 | 14,397 | 1,124 | 56 | 2,778,440 |
| [32b-30r-25i-Virginia · 1024 B](#cpu-2) | shared | 32 | iterative32 | 49,615 | 14,399 | 1,124 | 56 | 2,778,440 |
| [32b-28r-25i-Virginia · 1024 B](#cpu-1) | dedicated | 32 | iterative32 | 49,615 | 14,617 | 1,124 | 56 | 2,778,440 |
| [32b-30r-25i-Virginia · 1024 B](#cpu-2) | dedicated | 32 | iterative32 | 49,615 | 14,619 | 1,124 | 56 | 2,778,440 |
| [32b-28r-27i-Zoe · 1024 B](#cpu-7) | shared | 32 | iterative32 | 50,053 | 14,517 | 1,124 | 56 | 2,802,968 |
| [32b-30r-27i-Zoe · 1024 B](#cpu-8) | shared | 32 | iterative32 | 50,053 | 14,519 | 1,124 | 56 | 2,802,968 |
| [32b-28r-27i-Zoe · 1024 B](#cpu-7) | dedicated | 32 | iterative32 | 50,053 | 14,737 | 1,124 | 56 | 2,802,968 |
| [32b-30r-27i-Zoe · 1024 B](#cpu-8) | dedicated | 32 | iterative32 | 50,053 | 14,739 | 1,124 | 56 | 2,802,968 |
| [32b-28r-26i-Virginia-Elena · 1024 B](#cpu-13) | shared | 32 | iterative32 | 50,382 | 15,083 | 1,157 | 56 | 2,821,392 |
| [32b-30r-26i-Virginia-Elena · 1024 B](#cpu-14) | shared | 32 | iterative32 | 50,382 | 15,085 | 1,157 | 56 | 2,821,392 |
| [32b-28r-26i-Virginia-Elena · 1024 B](#cpu-13) | dedicated | 32 | iterative32 | 50,382 | 15,303 | 1,157 | 56 | 2,821,392 |
| [32b-30r-26i-Virginia-Elena · 1024 B](#cpu-14) | dedicated | 32 | iterative32 | 50,382 | 15,305 | 1,157 | 56 | 2,821,392 |
| [32b-32r-25i-Virginia · 1024 B](#cpu-3) | shared | 32 | iterative32 | 49,615 | 18,570 | 2,148 | 57 | 2,828,055 |
| [32b-32r-25i-Virginia · 1024 B](#cpu-3) | dedicated | 32 | iterative32 | 49,615 | 18,790 | 2,148 | 57 | 2,828,055 |
| [32b-28r-28i-Zoe-Elena · 1024 B](#cpu-16) | shared | 32 | iterative32 | 50,820 | 15,203 | 1,157 | 56 | 2,845,920 |
| [32b-30r-28i-Zoe-Elena · 1024 B](#cpu-17) | shared | 32 | iterative32 | 50,820 | 15,205 | 1,157 | 56 | 2,845,920 |
| [32b-28r-28i-Zoe-Elena · 1024 B](#cpu-16) | dedicated | 32 | iterative32 | 50,820 | 15,423 | 1,157 | 56 | 2,845,920 |
| [32b-30r-28i-Zoe-Elena · 1024 B](#cpu-17) | dedicated | 32 | iterative32 | 50,820 | 15,425 | 1,157 | 56 | 2,845,920 |
| [32b-32r-27i-Zoe · 1024 B](#cpu-9) | shared | 32 | iterative32 | 50,053 | 18,690 | 2,148 | 57 | 2,853,021 |
| [32b-32r-27i-Zoe · 1024 B](#cpu-9) | dedicated | 32 | iterative32 | 50,053 | 18,910 | 2,148 | 57 | 2,853,021 |
| [32b-32r-26i-Virginia-Elena · 1024 B](#cpu-15) | shared | 32 | iterative32 | 50,382 | 19,256 | 2,181 | 57 | 2,871,774 |
| [32b-32r-26i-Virginia-Elena · 1024 B](#cpu-15) | dedicated | 32 | iterative32 | 50,382 | 19,476 | 2,181 | 57 | 2,871,774 |
| [32b-32r-28i-Zoe-Elena · 1024 B](#cpu-18) | shared | 32 | iterative32 | 50,820 | 19,376 | 2,181 | 57 | 2,896,740 |
| [32b-32r-28i-Zoe-Elena · 1024 B](#cpu-18) | dedicated | 32 | iterative32 | 50,820 | 19,596 | 2,181 | 57 | 2,896,740 |
| [32b-28r-30i-Virginia-Lucia · 1024 B](#cpu-19) | shared | 32 | iterative32 | 50,884 | 17,601 | 1,229 | 68 | 3,460,112 |
| [32b-30r-30i-Virginia-Lucia · 1024 B](#cpu-20) | shared | 32 | iterative32 | 50,884 | 17,603 | 1,229 | 68 | 3,460,112 |
| [32b-28r-30i-Virginia-Lucia · 1024 B](#cpu-19) | dedicated | 32 | iterative32 | 50,884 | 18,038 | 1,229 | 68 | 3,460,112 |
| [32b-30r-30i-Virginia-Lucia · 1024 B](#cpu-20) | dedicated | 32 | iterative32 | 50,884 | 18,040 | 1,229 | 68 | 3,460,112 |
| [32b-32r-30i-Virginia-Lucia · 1024 B](#cpu-21) | shared | 32 | iterative32 | 50,884 | 21,760 | 2,253 | 68 | 3,460,112 |
| [32b-32r-30i-Virginia-Lucia · 1024 B](#cpu-21) | dedicated | 32 | iterative32 | 50,884 | 22,197 | 2,253 | 68 | 3,460,112 |
| [32b-30r-32i-Zoe-Lucia · 1024 B](#cpu-23) | shared | 32 | iterative32 | 51,322 | 17,710 | 1,229 | 68 | 3,489,896 |
| [32b-28r-32i-Zoe-Lucia · 1024 B](#cpu-22) | shared | 32 | iterative32 | 51,322 | 17,722 | 1,229 | 68 | 3,489,896 |
| [32b-30r-32i-Zoe-Lucia · 1024 B](#cpu-23) | dedicated | 32 | iterative32 | 51,322 | 18,147 | 1,229 | 68 | 3,489,896 |
| [32b-28r-32i-Zoe-Lucia · 1024 B](#cpu-22) | dedicated | 32 | iterative32 | 51,322 | 18,159 | 1,229 | 68 | 3,489,896 |
| [32b-32r-32i-Zoe-Lucia · 1024 B](#cpu-24) | shared | 32 | iterative32 | 51,322 | 22,191 | 2,253 | 68 | 3,489,896 |
| [32b-32r-32i-Zoe-Lucia · 1024 B](#cpu-24) | dedicated | 32 | iterative32 | 51,322 | 22,318 | 2,253 | 68 | 3,489,896 |
| [32b-30r-30i-Virginia-Clara · 1024 B](#cpu-5) | shared | 32 | iterative32 | 49,643 | 18,174 | 1,460 | 72 | 3,574,296 |
| [32b-28r-30i-Virginia-Clara · 1024 B](#cpu-4) | shared | 32 | iterative32 | 49,643 | 18,331 | 1,460 | 72 | 3,574,296 |
| [32b-28r-30i-Virginia-Clara · 1024 B](#cpu-4) | dedicated | 32 | iterative32 | 49,643 | 19,058 | 1,460 | 72 | 3,574,296 |
| [32b-30r-30i-Virginia-Clara · 1024 B](#cpu-5) | dedicated | 32 | iterative32 | 49,643 | 19,253 | 1,460 | 72 | 3,574,296 |
| [32b-32r-30i-Virginia-Clara · 1024 B](#cpu-6) | shared | 32 | iterative32 | 49,643 | 22,715 | 2,484 | 72 | 3,574,296 |
| [32b-32r-30i-Virginia-Clara · 1024 B](#cpu-6) | dedicated | 32 | iterative32 | 49,643 | 23,134 | 2,484 | 72 | 3,574,296 |
| [32b-28r-32i-Zoe-Clara · 1024 B](#cpu-10) | dedicated | 32 | iterative32 | 50,081 | 18,502 | 1,460 | 72 | 3,605,832 |
| [32b-28r-32i-Zoe-Clara · 1024 B](#cpu-10) | shared | 32 | iterative32 | 50,081 | 18,716 | 1,460 | 72 | 3,605,832 |
| [32b-30r-32i-Zoe-Clara · 1024 B](#cpu-11) | shared | 32 | iterative32 | 50,081 | 18,768 | 1,460 | 72 | 3,605,832 |
| [32b-30r-32i-Zoe-Clara · 1024 B](#cpu-11) | dedicated | 32 | iterative32 | 50,081 | 19,539 | 1,460 | 72 | 3,605,832 |
| [32b-32r-32i-Zoe-Clara · 1024 B](#cpu-12) | shared | 32 | iterative32 | 50,081 | 22,795 | 2,484 | 72 | 3,605,832 |
| [32b-32r-32i-Zoe-Clara · 1024 B](#cpu-12) | dedicated | 32 | iterative32 | 50,081 | 23,181 | 2,484 | 72 | 3,605,832 |
| [32b-28r-24i-Valeria · 1024 B](#cpu-25) | shared | 32 | iterative32 | 67,719 | 14,192 | 1,124 | 56 | 3,792,264 |
| [32b-30r-24i-Valeria · 1024 B](#cpu-26) | shared | 32 | iterative32 | 67,719 | 14,194 | 1,124 | 56 | 3,792,264 |
| [32b-28r-24i-Valeria · 1024 B](#cpu-25) | dedicated | 32 | iterative32 | 67,719 | 14,412 | 1,124 | 56 | 3,792,264 |
| [32b-30r-24i-Valeria · 1024 B](#cpu-26) | dedicated | 32 | iterative32 | 67,719 | 14,414 | 1,124 | 56 | 3,792,264 |
| [32b-28r-26i-Vera · 1024 B](#cpu-31) | shared | 32 | iterative32 | 68,157 | 14,312 | 1,124 | 56 | 3,816,792 |
| [32b-30r-26i-Vera · 1024 B](#cpu-32) | shared | 32 | iterative32 | 68,157 | 14,314 | 1,124 | 56 | 3,816,792 |
| [32b-28r-26i-Vera · 1024 B](#cpu-31) | dedicated | 32 | iterative32 | 68,157 | 14,532 | 1,124 | 56 | 3,816,792 |
| [32b-30r-26i-Vera · 1024 B](#cpu-32) | dedicated | 32 | iterative32 | 68,157 | 14,534 | 1,124 | 56 | 3,816,792 |
| [32b-28r-25i-Valeria-Elena · 1024 B](#cpu-37) | shared | 32 | iterative32 | 68,486 | 14,880 | 1,157 | 56 | 3,835,216 |
| [32b-30r-25i-Valeria-Elena · 1024 B](#cpu-38) | shared | 32 | iterative32 | 68,486 | 14,882 | 1,157 | 56 | 3,835,216 |
| [32b-28r-25i-Valeria-Elena · 1024 B](#cpu-37) | dedicated | 32 | iterative32 | 68,486 | 15,100 | 1,157 | 56 | 3,835,216 |
| [32b-30r-25i-Valeria-Elena · 1024 B](#cpu-38) | dedicated | 32 | iterative32 | 68,486 | 15,102 | 1,157 | 56 | 3,835,216 |
| [32b-28r-27i-Vera-Elena · 1024 B](#cpu-40) | shared | 32 | iterative32 | 68,924 | 15,000 | 1,157 | 56 | 3,859,744 |
| [32b-30r-27i-Vera-Elena · 1024 B](#cpu-41) | shared | 32 | iterative32 | 68,924 | 15,002 | 1,157 | 56 | 3,859,744 |
| [32b-28r-27i-Vera-Elena · 1024 B](#cpu-40) | dedicated | 32 | iterative32 | 68,924 | 15,220 | 1,157 | 56 | 3,859,744 |
| [32b-30r-27i-Vera-Elena · 1024 B](#cpu-41) | dedicated | 32 | iterative32 | 68,924 | 15,222 | 1,157 | 56 | 3,859,744 |
| [32b-32r-24i-Valeria · 1024 B](#cpu-27) | shared | 32 | iterative32 | 67,719 | 18,365 | 2,148 | 57 | 3,859,983 |
| [32b-32r-24i-Valeria · 1024 B](#cpu-27) | dedicated | 32 | iterative32 | 67,719 | 18,585 | 2,148 | 57 | 3,859,983 |
| [32b-32r-26i-Vera · 1024 B](#cpu-33) | shared | 32 | iterative32 | 68,157 | 18,485 | 2,148 | 57 | 3,884,949 |
| [32b-32r-26i-Vera · 1024 B](#cpu-33) | dedicated | 32 | iterative32 | 68,157 | 18,705 | 2,148 | 57 | 3,884,949 |
| [32b-32r-25i-Valeria-Elena · 1024 B](#cpu-39) | shared | 32 | iterative32 | 68,486 | 19,053 | 2,181 | 57 | 3,903,702 |
| [32b-32r-25i-Valeria-Elena · 1024 B](#cpu-39) | dedicated | 32 | iterative32 | 68,486 | 19,273 | 2,181 | 57 | 3,903,702 |
| [32b-32r-27i-Vera-Elena · 1024 B](#cpu-42) | shared | 32 | iterative32 | 68,924 | 19,173 | 2,181 | 57 | 3,928,668 |
| [32b-32r-27i-Vera-Elena · 1024 B](#cpu-42) | dedicated | 32 | iterative32 | 68,924 | 19,393 | 2,181 | 57 | 3,928,668 |
| [32b-28r-26i-Virginia-Elena · 1024 B](#cpu-13) | dedicated | 8 | iterative32 | 74,034 | 16,802 | 1,192 | 56 | 4,145,904 |
| [32b-30r-26i-Virginia-Elena · 1024 B](#cpu-14) | dedicated | 8 | iterative32 | 74,034 | 16,804 | 1,192 | 56 | 4,145,904 |
| [32b-32r-26i-Virginia-Elena · 1024 B](#cpu-15) | dedicated | 8 | iterative32 | 74,034 | 20,975 | 2,216 | 57 | 4,219,938 |
| [32b-28r-28i-Zoe-Elena · 1024 B](#cpu-16) | dedicated | 8 | iterative32 | 75,786 | 16,922 | 1,192 | 56 | 4,244,016 |
| [32b-30r-28i-Zoe-Elena · 1024 B](#cpu-17) | dedicated | 8 | iterative32 | 75,786 | 16,924 | 1,192 | 56 | 4,244,016 |
| [32b-32r-28i-Zoe-Elena · 1024 B](#cpu-18) | dedicated | 8 | iterative32 | 75,786 | 21,095 | 2,216 | 57 | 4,319,802 |
| [32b-28r-25i-Virginia · 1024 B](#cpu-1) | dedicated | 8 | iterative32 | 78,412 | 14,662 | 1,159 | 56 | 4,391,072 |
| [32b-30r-25i-Virginia · 1024 B](#cpu-2) | dedicated | 8 | iterative32 | 78,412 | 14,664 | 1,159 | 56 | 4,391,072 |
| [32b-32r-25i-Virginia · 1024 B](#cpu-3) | dedicated | 8 | iterative32 | 78,412 | 18,835 | 2,183 | 57 | 4,469,484 |
| [32b-28r-27i-Zoe · 1024 B](#cpu-7) | dedicated | 8 | iterative32 | 80,164 | 14,782 | 1,159 | 56 | 4,489,184 |
| [32b-30r-27i-Zoe · 1024 B](#cpu-8) | dedicated | 8 | iterative32 | 80,164 | 14,784 | 1,159 | 56 | 4,489,184 |
| [32b-32r-27i-Zoe · 1024 B](#cpu-9) | dedicated | 8 | iterative32 | 80,164 | 18,955 | 2,183 | 57 | 4,569,348 |
| [32b-28r-29i-Valeria-Lucia · 1024 B](#cpu-43) | shared | 32 | iterative32 | 68,988 | 15,605 | 1,229 | 68 | 4,691,184 |
| [32b-30r-29i-Valeria-Lucia · 1024 B](#cpu-44) | shared | 32 | iterative32 | 68,988 | 15,607 | 1,229 | 68 | 4,691,184 |
| [32b-28r-29i-Valeria-Lucia · 1024 B](#cpu-43) | dedicated | 32 | iterative32 | 68,988 | 15,825 | 1,229 | 68 | 4,691,184 |
| [32b-30r-29i-Valeria-Lucia · 1024 B](#cpu-44) | dedicated | 32 | iterative32 | 68,988 | 15,827 | 1,229 | 68 | 4,691,184 |
| [32b-32r-29i-Valeria-Lucia · 1024 B](#cpu-45) | shared | 32 | iterative32 | 68,988 | 19,778 | 2,253 | 68 | 4,691,184 |
| [32b-32r-29i-Valeria-Lucia · 1024 B](#cpu-45) | dedicated | 32 | iterative32 | 68,988 | 19,998 | 2,253 | 68 | 4,691,184 |
| [32b-30r-31i-Vera-Lucia · 1024 B](#cpu-47) | shared | 32 | iterative32 | 69,426 | 15,722 | 1,229 | 68 | 4,720,968 |
| [32b-28r-31i-Vera-Lucia · 1024 B](#cpu-46) | shared | 32 | iterative32 | 69,426 | 15,735 | 1,229 | 68 | 4,720,968 |
| [32b-30r-31i-Vera-Lucia · 1024 B](#cpu-47) | dedicated | 32 | iterative32 | 69,426 | 15,942 | 1,229 | 68 | 4,720,968 |
| [32b-28r-31i-Vera-Lucia · 1024 B](#cpu-46) | dedicated | 32 | iterative32 | 69,426 | 15,947 | 1,229 | 68 | 4,720,968 |
| [32b-32r-31i-Vera-Lucia · 1024 B](#cpu-48) | dedicated | 32 | iterative32 | 69,426 | 20,113 | 2,253 | 68 | 4,720,968 |
| [32b-32r-31i-Vera-Lucia · 1024 B](#cpu-48) | shared | 32 | iterative32 | 69,426 | 20,167 | 2,253 | 68 | 4,720,968 |
| [32b-28r-25i-Virginia · 1024 B](#cpu-1) | shared | 8 | iterative32 | 85,813 | 14,443 | 1,159 | 56 | 4,805,528 |
| [32b-30r-25i-Virginia · 1024 B](#cpu-2) | shared | 8 | iterative32 | 85,813 | 14,445 | 1,159 | 56 | 4,805,528 |
| [32b-28r-27i-Zoe · 1024 B](#cpu-7) | shared | 8 | iterative32 | 86,908 | 14,563 | 1,159 | 56 | 4,866,848 |
| [32b-30r-27i-Zoe · 1024 B](#cpu-8) | shared | 8 | iterative32 | 86,908 | 14,565 | 1,159 | 56 | 4,866,848 |
| [32b-28r-29i-Valeria-Clara · 1024 B](#cpu-28) | shared | 32 | iterative32 | 67,747 | 16,417 | 1,460 | 72 | 4,877,784 |
| [32b-30r-29i-Valeria-Clara · 1024 B](#cpu-29) | shared | 32 | iterative32 | 67,747 | 16,575 | 1,460 | 72 | 4,877,784 |
| [32b-28r-29i-Valeria-Clara · 1024 B](#cpu-28) | dedicated | 32 | iterative32 | 67,747 | 16,684 | 1,460 | 72 | 4,877,784 |
| [32b-30r-29i-Valeria-Clara · 1024 B](#cpu-29) | dedicated | 32 | iterative32 | 67,747 | 16,687 | 1,460 | 72 | 4,877,784 |
| [32b-32r-29i-Valeria-Clara · 1024 B](#cpu-30) | shared | 32 | iterative32 | 67,747 | 20,768 | 2,484 | 72 | 4,877,784 |
| [32b-32r-29i-Valeria-Clara · 1024 B](#cpu-30) | dedicated | 32 | iterative32 | 67,747 | 20,988 | 2,484 | 72 | 4,877,784 |
| [32b-32r-25i-Virginia · 1024 B](#cpu-3) | shared | 8 | iterative32 | 85,813 | 18,616 | 2,183 | 57 | 4,891,341 |
| [32b-28r-31i-Vera-Clara · 1024 B](#cpu-34) | shared | 32 | iterative32 | 68,185 | 16,598 | 1,460 | 72 | 4,909,320 |
| [32b-28r-31i-Vera-Clara · 1024 B](#cpu-34) | dedicated | 32 | iterative32 | 68,185 | 16,857 | 1,460 | 72 | 4,909,320 |
| [32b-30r-31i-Vera-Clara · 1024 B](#cpu-35) | shared | 32 | iterative32 | 68,185 | 16,945 | 1,460 | 72 | 4,909,320 |
| [32b-30r-31i-Vera-Clara · 1024 B](#cpu-35) | dedicated | 32 | iterative32 | 68,185 | 17,211 | 1,460 | 72 | 4,909,320 |
| [32b-32r-31i-Vera-Clara · 1024 B](#cpu-36) | shared | 32 | iterative32 | 68,185 | 20,829 | 2,484 | 72 | 4,909,320 |
| [32b-32r-31i-Vera-Clara · 1024 B](#cpu-36) | dedicated | 32 | iterative32 | 68,185 | 21,025 | 2,484 | 72 | 4,909,320 |
| [32b-28r-26i-Virginia-Elena · 1024 B](#cpu-13) | shared | 8 | iterative32 | 83,640 | 16,583 | 1,192 | 59 | 4,934,760 |
| [32b-30r-26i-Virginia-Elena · 1024 B](#cpu-14) | shared | 8 | iterative32 | 83,640 | 16,585 | 1,192 | 59 | 4,934,760 |
| [32b-32r-27i-Zoe · 1024 B](#cpu-9) | shared | 8 | iterative32 | 86,908 | 18,736 | 2,183 | 57 | 4,953,756 |
| [32b-28r-28i-Zoe-Elena · 1024 B](#cpu-16) | shared | 8 | iterative32 | 84,735 | 16,703 | 1,192 | 59 | 4,999,365 |
| [32b-30r-28i-Zoe-Elena · 1024 B](#cpu-17) | shared | 8 | iterative32 | 84,735 | 16,705 | 1,192 | 59 | 4,999,365 |
| [32b-32r-26i-Virginia-Elena · 1024 B](#cpu-15) | shared | 8 | iterative32 | 83,640 | 20,756 | 2,216 | 60 | 5,018,400 |
| [32b-32r-28i-Zoe-Elena · 1024 B](#cpu-18) | shared | 8 | iterative32 | 84,735 | 20,876 | 2,216 | 60 | 5,084,100 |
| [32b-28r-30i-Virginia-Lucia · 1024 B](#cpu-19) | dedicated | 8 | iterative32 | 75,037 | 15,766 | 1,264 | 69 | 5,177,553 |
| [32b-30r-30i-Virginia-Lucia · 1024 B](#cpu-20) | dedicated | 8 | iterative32 | 75,037 | 15,768 | 1,264 | 69 | 5,177,553 |
| [32b-32r-30i-Virginia-Lucia · 1024 B](#cpu-21) | dedicated | 8 | iterative32 | 75,037 | 19,939 | 2,288 | 69 | 5,177,553 |
| [32b-28r-32i-Zoe-Lucia · 1024 B](#cpu-22) | dedicated | 8 | iterative32 | 76,789 | 15,889 | 1,264 | 69 | 5,298,441 |
| [32b-30r-32i-Zoe-Lucia · 1024 B](#cpu-23) | dedicated | 8 | iterative32 | 76,789 | 15,890 | 1,264 | 69 | 5,298,441 |
| [32b-32r-32i-Zoe-Lucia · 1024 B](#cpu-24) | dedicated | 8 | iterative32 | 76,789 | 20,067 | 2,288 | 69 | 5,298,441 |
| [32b-28r-30i-Virginia-Clara · 1024 B](#cpu-4) | dedicated | 8 | iterative32 | 73,796 | 16,696 | 1,495 | 73 | 5,387,108 |
| [32b-30r-30i-Virginia-Clara · 1024 B](#cpu-5) | dedicated | 8 | iterative32 | 73,796 | 16,698 | 1,495 | 73 | 5,387,108 |
| [32b-32r-30i-Virginia-Clara · 1024 B](#cpu-6) | dedicated | 8 | iterative32 | 73,796 | 20,869 | 2,519 | 73 | 5,387,108 |
| [32b-28r-32i-Zoe-Clara · 1024 B](#cpu-10) | dedicated | 8 | iterative32 | 75,548 | 16,878 | 1,495 | 73 | 5,515,004 |
| [32b-30r-32i-Zoe-Clara · 1024 B](#cpu-11) | dedicated | 8 | iterative32 | 75,548 | 18,953 | 1,495 | 73 | 5,515,004 |
| [32b-32r-32i-Zoe-Clara · 1024 B](#cpu-12) | dedicated | 8 | iterative32 | 75,548 | 21,053 | 2,519 | 73 | 5,515,004 |
| [32b-28r-30i-Virginia-Lucia · 1024 B](#cpu-19) | shared | 8 | iterative32 | 80,428 | 15,547 | 1,264 | 70 | 5,629,960 |
| [32b-30r-30i-Virginia-Lucia · 1024 B](#cpu-20) | shared | 8 | iterative32 | 80,428 | 15,549 | 1,264 | 70 | 5,629,960 |
| [32b-32r-30i-Virginia-Lucia · 1024 B](#cpu-21) | shared | 8 | iterative32 | 80,428 | 19,720 | 2,288 | 70 | 5,629,960 |
| [32b-28r-32i-Zoe-Lucia · 1024 B](#cpu-22) | shared | 8 | iterative32 | 81,523 | 15,670 | 1,264 | 70 | 5,706,610 |
| [32b-30r-32i-Zoe-Lucia · 1024 B](#cpu-23) | shared | 8 | iterative32 | 81,523 | 15,671 | 1,264 | 70 | 5,706,610 |
| [32b-32r-32i-Zoe-Lucia · 1024 B](#cpu-24) | shared | 8 | iterative32 | 81,523 | 19,842 | 2,288 | 70 | 5,706,610 |
| [32b-28r-30i-Virginia-Clara · 1024 B](#cpu-4) | shared | 8 | iterative32 | 79,187 | 16,477 | 1,495 | 74 | 5,859,838 |
| [32b-30r-30i-Virginia-Clara · 1024 B](#cpu-5) | shared | 8 | iterative32 | 79,187 | 16,479 | 1,495 | 74 | 5,859,838 |
| [32b-32r-30i-Virginia-Clara · 1024 B](#cpu-6) | shared | 8 | iterative32 | 79,187 | 20,650 | 2,519 | 74 | 5,859,838 |
| [32b-28r-32i-Zoe-Clara · 1024 B](#cpu-10) | shared | 8 | iterative32 | 80,282 | 16,659 | 1,495 | 74 | 5,940,868 |
| [32b-30r-32i-Zoe-Clara · 1024 B](#cpu-11) | shared | 8 | iterative32 | 80,282 | 16,660 | 1,495 | 74 | 5,940,868 |
| [32b-32r-32i-Zoe-Clara · 1024 B](#cpu-12) | shared | 8 | iterative32 | 80,282 | 20,831 | 2,519 | 74 | 5,940,868 |
| [32b-28r-25i-Valeria-Elena · 1024 B](#cpu-37) | dedicated | 8 | iterative32 | 108,245 | 15,145 | 1,192 | 56 | 6,061,720 |
| [32b-30r-25i-Valeria-Elena · 1024 B](#cpu-38) | dedicated | 8 | iterative32 | 108,245 | 15,147 | 1,192 | 56 | 6,061,720 |
| [32b-28r-27i-Vera-Elena · 1024 B](#cpu-40) | dedicated | 8 | iterative32 | 109,997 | 15,265 | 1,192 | 56 | 6,159,832 |
| [32b-30r-27i-Vera-Elena · 1024 B](#cpu-41) | dedicated | 8 | iterative32 | 109,997 | 15,267 | 1,192 | 56 | 6,159,832 |
| [32b-32r-25i-Valeria-Elena · 1024 B](#cpu-39) | dedicated | 8 | iterative32 | 108,245 | 19,318 | 2,216 | 57 | 6,169,965 |
| [32b-32r-27i-Vera-Elena · 1024 B](#cpu-42) | dedicated | 8 | iterative32 | 109,997 | 19,438 | 2,216 | 57 | 6,269,829 |
| [32b-28r-24i-Valeria · 1024 B](#cpu-25) | dedicated | 8 | iterative32 | 112,623 | 14,457 | 1,159 | 56 | 6,306,888 |
| [32b-30r-24i-Valeria · 1024 B](#cpu-26) | dedicated | 8 | iterative32 | 112,623 | 14,459 | 1,159 | 56 | 6,306,888 |
| [32b-28r-26i-Vera · 1024 B](#cpu-31) | dedicated | 8 | iterative32 | 114,375 | 14,577 | 1,159 | 56 | 6,405,000 |
| [32b-30r-26i-Vera · 1024 B](#cpu-32) | dedicated | 8 | iterative32 | 114,375 | 14,579 | 1,159 | 56 | 6,405,000 |
| [32b-32r-24i-Valeria · 1024 B](#cpu-27) | dedicated | 8 | iterative32 | 112,623 | 18,630 | 2,183 | 57 | 6,419,511 |
| [32b-32r-26i-Vera · 1024 B](#cpu-33) | dedicated | 8 | iterative32 | 114,375 | 18,750 | 2,183 | 57 | 6,519,375 |
| [32b-28r-24i-Valeria · 1024 B](#cpu-25) | shared | 8 | iterative32 | 120,024 | 14,238 | 1,159 | 56 | 6,721,344 |
| [32b-30r-24i-Valeria · 1024 B](#cpu-26) | shared | 8 | iterative32 | 120,024 | 14,240 | 1,159 | 56 | 6,721,344 |
| [32b-28r-26i-Vera · 1024 B](#cpu-31) | shared | 8 | iterative32 | 121,119 | 14,358 | 1,159 | 56 | 6,782,664 |
| [32b-30r-26i-Vera · 1024 B](#cpu-32) | shared | 8 | iterative32 | 121,119 | 14,360 | 1,159 | 56 | 6,782,664 |
| [32b-32r-24i-Valeria · 1024 B](#cpu-27) | shared | 8 | iterative32 | 120,024 | 18,411 | 2,183 | 57 | 6,841,368 |
| [32b-32r-26i-Vera · 1024 B](#cpu-33) | shared | 8 | iterative32 | 121,119 | 18,531 | 2,183 | 57 | 6,903,783 |
| [32b-28r-25i-Valeria-Elena · 1024 B](#cpu-37) | shared | 8 | iterative32 | 117,851 | 14,926 | 1,192 | 59 | 6,953,209 |
| [32b-30r-25i-Valeria-Elena · 1024 B](#cpu-38) | shared | 8 | iterative32 | 117,851 | 14,928 | 1,192 | 59 | 6,953,209 |
| [32b-28r-27i-Vera-Elena · 1024 B](#cpu-40) | shared | 8 | iterative32 | 118,946 | 15,046 | 1,192 | 59 | 7,017,814 |
| [32b-30r-27i-Vera-Elena · 1024 B](#cpu-41) | shared | 8 | iterative32 | 118,946 | 15,048 | 1,192 | 59 | 7,017,814 |
| [32b-32r-25i-Valeria-Elena · 1024 B](#cpu-39) | shared | 8 | iterative32 | 117,851 | 19,099 | 2,216 | 60 | 7,071,060 |
| [32b-32r-27i-Vera-Elena · 1024 B](#cpu-42) | shared | 8 | iterative32 | 118,946 | 19,219 | 2,216 | 60 | 7,136,760 |
| [32b-30r-29i-Valeria-Lucia · 1024 B](#cpu-44) | dedicated | 8 | iterative32 | 109,248 | 15,570 | 1,264 | 69 | 7,538,112 |
| [32b-28r-29i-Valeria-Lucia · 1024 B](#cpu-43) | dedicated | 8 | iterative32 | 109,248 | 15,580 | 1,264 | 69 | 7,538,112 |
| [32b-32r-29i-Valeria-Lucia · 1024 B](#cpu-45) | dedicated | 8 | iterative32 | 109,248 | 19,741 | 2,288 | 69 | 7,538,112 |
| [32b-28r-31i-Vera-Lucia · 1024 B](#cpu-46) | dedicated | 8 | iterative32 | 111,000 | 15,689 | 1,264 | 69 | 7,659,000 |
| [32b-30r-31i-Vera-Lucia · 1024 B](#cpu-47) | dedicated | 8 | iterative32 | 111,000 | 15,692 | 1,264 | 69 | 7,659,000 |
| [32b-32r-31i-Vera-Lucia · 1024 B](#cpu-48) | dedicated | 8 | iterative32 | 111,000 | 19,863 | 2,288 | 69 | 7,659,000 |
| [32b-28r-29i-Valeria-Clara · 1024 B](#cpu-28) | dedicated | 8 | iterative32 | 108,007 | 16,510 | 1,495 | 73 | 7,884,511 |
| [32b-30r-29i-Valeria-Clara · 1024 B](#cpu-29) | dedicated | 8 | iterative32 | 108,007 | 17,038 | 1,495 | 73 | 7,884,511 |
| [32b-32r-29i-Valeria-Clara · 1024 B](#cpu-30) | dedicated | 8 | iterative32 | 108,007 | 20,671 | 2,519 | 73 | 7,884,511 |
| [32b-28r-31i-Vera-Clara · 1024 B](#cpu-34) | dedicated | 8 | iterative32 | 109,759 | 16,675 | 1,495 | 73 | 8,012,407 |
| [32b-30r-31i-Vera-Clara · 1024 B](#cpu-35) | dedicated | 8 | iterative32 | 109,759 | 16,678 | 1,495 | 73 | 8,012,407 |
| [32b-32r-31i-Vera-Clara · 1024 B](#cpu-36) | dedicated | 8 | iterative32 | 109,759 | 20,849 | 2,519 | 73 | 8,012,407 |
| [32b-30r-29i-Valeria-Lucia · 1024 B](#cpu-44) | shared | 8 | iterative32 | 114,639 | 15,351 | 1,264 | 70 | 8,024,730 |
| [32b-28r-29i-Valeria-Lucia · 1024 B](#cpu-43) | shared | 8 | iterative32 | 114,639 | 15,360 | 1,264 | 70 | 8,024,730 |
| [32b-32r-29i-Valeria-Lucia · 1024 B](#cpu-45) | shared | 8 | iterative32 | 114,639 | 19,522 | 2,288 | 70 | 8,024,730 |
| [32b-28r-31i-Vera-Lucia · 1024 B](#cpu-46) | shared | 8 | iterative32 | 115,734 | 15,470 | 1,264 | 70 | 8,101,380 |
| [32b-30r-31i-Vera-Lucia · 1024 B](#cpu-47) | shared | 8 | iterative32 | 115,734 | 15,473 | 1,264 | 70 | 8,101,380 |
| [32b-32r-31i-Vera-Lucia · 1024 B](#cpu-48) | shared | 8 | iterative32 | 115,734 | 19,644 | 2,288 | 70 | 8,101,380 |
| [32b-30r-29i-Valeria-Clara · 1024 B](#cpu-29) | shared | 8 | iterative32 | 113,398 | 16,281 | 1,495 | 74 | 8,391,452 |
| [32b-28r-29i-Valeria-Clara · 1024 B](#cpu-28) | shared | 8 | iterative32 | 113,398 | 16,290 | 1,495 | 74 | 8,391,452 |
| [32b-32r-29i-Valeria-Clara · 1024 B](#cpu-30) | shared | 8 | iterative32 | 113,398 | 20,452 | 2,519 | 74 | 8,391,452 |
| [32b-28r-31i-Vera-Clara · 1024 B](#cpu-34) | shared | 8 | iterative32 | 114,493 | 16,456 | 1,495 | 74 | 8,472,482 |
| [32b-30r-31i-Vera-Clara · 1024 B](#cpu-35) | shared | 8 | iterative32 | 114,493 | 16,459 | 1,495 | 74 | 8,472,482 |
| [32b-32r-31i-Vera-Clara · 1024 B](#cpu-36) | shared | 8 | iterative32 | 114,493 | 20,630 | 2,519 | 74 | 8,472,482 |
| [32b-28r-26i-Virginia-Elena · 1024 B](#cpu-13) | dedicated | 1 | iterative32 | 294,786 | 16,802 | 1,195 | 56 | 16,508,016 |
| [32b-30r-26i-Virginia-Elena · 1024 B](#cpu-14) | dedicated | 1 | iterative32 | 294,786 | 16,804 | 1,195 | 56 | 16,508,016 |
| [32b-32r-26i-Virginia-Elena · 1024 B](#cpu-15) | dedicated | 1 | iterative32 | 294,786 | 20,975 | 2,219 | 57 | 16,802,802 |
| [32b-28r-28i-Zoe-Elena · 1024 B](#cpu-16) | dedicated | 1 | iterative32 | 308,802 | 16,922 | 1,195 | 56 | 17,292,912 |
| [32b-30r-28i-Zoe-Elena · 1024 B](#cpu-17) | dedicated | 1 | iterative32 | 308,802 | 16,924 | 1,195 | 56 | 17,292,912 |
| [32b-32r-28i-Zoe-Elena · 1024 B](#cpu-18) | dedicated | 1 | iterative32 | 308,802 | 21,095 | 2,219 | 57 | 17,601,714 |
| [32b-28r-25i-Virginia · 1024 B](#cpu-1) | dedicated | 1 | iterative32 | 347,184 | 14,662 | 1,162 | 56 | 19,442,304 |
| [32b-30r-25i-Virginia · 1024 B](#cpu-2) | dedicated | 1 | iterative32 | 347,184 | 14,664 | 1,162 | 56 | 19,442,304 |
| [32b-32r-25i-Virginia · 1024 B](#cpu-3) | dedicated | 1 | iterative32 | 347,184 | 18,835 | 2,186 | 57 | 19,789,488 |
| [32b-28r-27i-Zoe · 1024 B](#cpu-7) | dedicated | 1 | iterative32 | 361,200 | 14,782 | 1,162 | 56 | 20,227,200 |
| [32b-30r-27i-Zoe · 1024 B](#cpu-8) | dedicated | 1 | iterative32 | 361,200 | 14,784 | 1,162 | 56 | 20,227,200 |
| [32b-32r-27i-Zoe · 1024 B](#cpu-9) | dedicated | 1 | iterative32 | 361,200 | 18,955 | 2,186 | 57 | 20,588,400 |
| [32b-28r-30i-Virginia-Lucia · 1024 B](#cpu-19) | dedicated | 1 | iterative32 | 300,465 | 15,766 | 1,267 | 69 | 20,732,085 |
| [32b-30r-30i-Virginia-Lucia · 1024 B](#cpu-20) | dedicated | 1 | iterative32 | 300,465 | 15,768 | 1,267 | 69 | 20,732,085 |
| [32b-32r-30i-Virginia-Lucia · 1024 B](#cpu-21) | dedicated | 1 | iterative32 | 300,465 | 19,939 | 2,291 | 69 | 20,732,085 |
| [32b-28r-32i-Zoe-Lucia · 1024 B](#cpu-22) | dedicated | 1 | iterative32 | 314,481 | 15,889 | 1,267 | 69 | 21,699,189 |
| [32b-30r-32i-Zoe-Lucia · 1024 B](#cpu-23) | dedicated | 1 | iterative32 | 314,481 | 15,890 | 1,267 | 69 | 21,699,189 |
| [32b-32r-32i-Zoe-Lucia · 1024 B](#cpu-24) | dedicated | 1 | iterative32 | 314,481 | 20,067 | 2,291 | 69 | 21,699,189 |
| [32b-28r-30i-Virginia-Clara · 1024 B](#cpu-4) | dedicated | 1 | iterative32 | 299,224 | 18,852 | 1,498 | 73 | 21,843,352 |
| [32b-30r-30i-Virginia-Clara · 1024 B](#cpu-5) | dedicated | 1 | iterative32 | 299,224 | 18,875 | 1,498 | 73 | 21,843,352 |
| [32b-32r-30i-Virginia-Clara · 1024 B](#cpu-6) | dedicated | 1 | iterative32 | 299,224 | 22,876 | 2,522 | 73 | 21,843,352 |
| [32b-28r-26i-Virginia-Elena · 1024 B](#cpu-13) | shared | 1 | iterative32 | 394,048 | 16,583 | 1,195 | 56 | 22,066,688 |
| [32b-30r-26i-Virginia-Elena · 1024 B](#cpu-14) | shared | 1 | iterative32 | 394,048 | 16,585 | 1,195 | 56 | 22,066,688 |
| [32b-32r-26i-Virginia-Elena · 1024 B](#cpu-15) | shared | 1 | iterative32 | 394,048 | 20,756 | 2,219 | 57 | 22,460,736 |
| [32b-28r-28i-Zoe-Elena · 1024 B](#cpu-16) | shared | 1 | iterative32 | 401,275 | 16,703 | 1,195 | 56 | 22,471,400 |
| [32b-30r-28i-Zoe-Elena · 1024 B](#cpu-17) | shared | 1 | iterative32 | 401,275 | 16,705 | 1,195 | 56 | 22,471,400 |
| [32b-28r-32i-Zoe-Clara · 1024 B](#cpu-10) | dedicated | 1 | iterative32 | 313,240 | 19,093 | 1,498 | 73 | 22,866,520 |
| [32b-30r-32i-Zoe-Clara · 1024 B](#cpu-11) | dedicated | 1 | iterative32 | 313,240 | 19,125 | 1,498 | 73 | 22,866,520 |
| [32b-32r-32i-Zoe-Clara · 1024 B](#cpu-12) | dedicated | 1 | iterative32 | 313,240 | 23,130 | 2,522 | 73 | 22,866,520 |
| [32b-32r-28i-Zoe-Elena · 1024 B](#cpu-18) | shared | 1 | iterative32 | 401,275 | 20,876 | 2,219 | 57 | 22,872,675 |
| [32b-28r-25i-Virginia · 1024 B](#cpu-1) | shared | 1 | iterative32 | 423,661 | 14,443 | 1,162 | 56 | 23,725,016 |
| [32b-30r-25i-Virginia · 1024 B](#cpu-2) | shared | 1 | iterative32 | 423,661 | 14,445 | 1,162 | 56 | 23,725,016 |
| [32b-28r-27i-Zoe · 1024 B](#cpu-7) | shared | 1 | iterative32 | 430,888 | 14,563 | 1,162 | 56 | 24,129,728 |
| [32b-30r-27i-Zoe · 1024 B](#cpu-8) | shared | 1 | iterative32 | 430,888 | 14,565 | 1,162 | 56 | 24,129,728 |
| [32b-32r-25i-Virginia · 1024 B](#cpu-3) | shared | 1 | iterative32 | 423,661 | 18,616 | 2,186 | 57 | 24,148,677 |
| [32b-32r-27i-Zoe · 1024 B](#cpu-9) | shared | 1 | iterative32 | 430,888 | 18,736 | 2,186 | 57 | 24,560,616 |
| [32b-28r-30i-Virginia-Lucia · 1024 B](#cpu-19) | shared | 1 | iterative32 | 356,172 | 15,547 | 1,267 | 70 | 24,932,040 |
| [32b-30r-30i-Virginia-Lucia · 1024 B](#cpu-20) | shared | 1 | iterative32 | 356,172 | 15,549 | 1,267 | 70 | 24,932,040 |
| [32b-32r-30i-Virginia-Lucia · 1024 B](#cpu-21) | shared | 1 | iterative32 | 356,172 | 19,720 | 2,291 | 70 | 24,932,040 |
| [32b-28r-32i-Zoe-Lucia · 1024 B](#cpu-22) | shared | 1 | iterative32 | 363,399 | 15,670 | 1,267 | 70 | 25,437,930 |
| [32b-30r-32i-Zoe-Lucia · 1024 B](#cpu-23) | shared | 1 | iterative32 | 363,399 | 15,671 | 1,267 | 70 | 25,437,930 |
| [32b-32r-32i-Zoe-Lucia · 1024 B](#cpu-24) | shared | 1 | iterative32 | 363,399 | 19,842 | 2,291 | 70 | 25,437,930 |
| [32b-28r-30i-Virginia-Clara · 1024 B](#cpu-4) | shared | 1 | iterative32 | 354,931 | 16,477 | 1,498 | 74 | 26,264,894 |
| [32b-30r-30i-Virginia-Clara · 1024 B](#cpu-5) | shared | 1 | iterative32 | 354,931 | 16,479 | 1,498 | 74 | 26,264,894 |
| [32b-32r-30i-Virginia-Clara · 1024 B](#cpu-6) | shared | 1 | iterative32 | 354,931 | 20,650 | 2,522 | 74 | 26,264,894 |
| [32b-28r-32i-Zoe-Clara · 1024 B](#cpu-10) | shared | 1 | iterative32 | 362,158 | 16,659 | 1,498 | 74 | 26,799,692 |
| [32b-30r-32i-Zoe-Clara · 1024 B](#cpu-11) | shared | 1 | iterative32 | 362,158 | 16,660 | 1,498 | 74 | 26,799,692 |
| [32b-32r-32i-Zoe-Clara · 1024 B](#cpu-12) | shared | 1 | iterative32 | 362,158 | 20,831 | 2,522 | 74 | 26,799,692 |
| [32b-28r-25i-Valeria-Elena · 1024 B](#cpu-37) | dedicated | 1 | iterative32 | 479,329 | 15,145 | 1,195 | 56 | 26,842,424 |
| [32b-30r-25i-Valeria-Elena · 1024 B](#cpu-38) | dedicated | 1 | iterative32 | 479,329 | 15,147 | 1,195 | 56 | 26,842,424 |
| [32b-32r-25i-Valeria-Elena · 1024 B](#cpu-39) | dedicated | 1 | iterative32 | 479,329 | 19,318 | 2,219 | 57 | 27,321,753 |
| [32b-28r-27i-Vera-Elena · 1024 B](#cpu-40) | dedicated | 1 | iterative32 | 493,345 | 15,265 | 1,195 | 56 | 27,627,320 |
| [32b-30r-27i-Vera-Elena · 1024 B](#cpu-41) | dedicated | 1 | iterative32 | 493,345 | 15,267 | 1,195 | 56 | 27,627,320 |
| [32b-28r-25i-Virginia · 1024 B](#cpu-1) | shared | 32 | combinational | 48,406 | 21,900 | 1,056 | 577 | 27,930,262 |
| [32b-30r-25i-Virginia · 1024 B](#cpu-2) | shared | 32 | combinational | 48,406 | 21,902 | 1,056 | 577 | 27,930,262 |
| [32b-28r-25i-Virginia · 1024 B](#cpu-1) | dedicated | 32 | combinational | 48,406 | 22,120 | 1,056 | 577 | 27,930,262 |
| [32b-30r-25i-Virginia · 1024 B](#cpu-2) | dedicated | 32 | combinational | 48,406 | 22,122 | 1,056 | 577 | 27,930,262 |
| [32b-28r-30i-Virginia-Clara · 1024 B](#cpu-4) | shared | 32 | combinational | 48,434 | 26,247 | 1,392 | 577 | 27,946,418 |
| [32b-30r-30i-Virginia-Clara · 1024 B](#cpu-5) | shared | 32 | combinational | 48,434 | 26,249 | 1,392 | 577 | 27,946,418 |
| [32b-28r-30i-Virginia-Clara · 1024 B](#cpu-4) | dedicated | 32 | combinational | 48,434 | 26,250 | 1,392 | 577 | 27,946,418 |
| [32b-30r-30i-Virginia-Clara · 1024 B](#cpu-5) | dedicated | 32 | combinational | 48,434 | 26,252 | 1,392 | 577 | 27,946,418 |
| [32b-32r-25i-Virginia · 1024 B](#cpu-3) | shared | 32 | combinational | 48,406 | 26,073 | 2,080 | 578 | 27,978,668 |
| [32b-32r-25i-Virginia · 1024 B](#cpu-3) | dedicated | 32 | combinational | 48,406 | 26,293 | 2,080 | 578 | 27,978,668 |
| [32b-32r-30i-Virginia-Clara · 1024 B](#cpu-6) | dedicated | 32 | combinational | 48,434 | 30,415 | 2,416 | 578 | 27,994,852 |
| [32b-32r-30i-Virginia-Clara · 1024 B](#cpu-6) | shared | 32 | combinational | 48,434 | 30,849 | 2,416 | 578 | 27,994,852 |
| [32b-32r-27i-Vera-Elena · 1024 B](#cpu-42) | dedicated | 1 | iterative32 | 493,345 | 19,438 | 2,219 | 57 | 28,120,665 |
| [32b-28r-27i-Zoe · 1024 B](#cpu-7) | shared | 32 | combinational | 48,844 | 22,021 | 1,056 | 577 | 28,182,988 |
| [32b-30r-27i-Zoe · 1024 B](#cpu-8) | shared | 32 | combinational | 48,844 | 22,023 | 1,056 | 577 | 28,182,988 |
| [32b-28r-27i-Zoe · 1024 B](#cpu-7) | dedicated | 32 | combinational | 48,844 | 22,241 | 1,056 | 577 | 28,182,988 |
| [32b-30r-27i-Zoe · 1024 B](#cpu-8) | dedicated | 32 | combinational | 48,844 | 22,243 | 1,056 | 577 | 28,182,988 |
| [32b-32r-27i-Zoe · 1024 B](#cpu-9) | shared | 32 | combinational | 48,844 | 26,194 | 2,080 | 578 | 28,231,832 |
| [32b-32r-27i-Zoe · 1024 B](#cpu-9) | dedicated | 32 | combinational | 48,844 | 26,414 | 2,080 | 578 | 28,231,832 |
| [32b-28r-32i-Zoe-Clara · 1024 B](#cpu-10) | shared | 32 | combinational | 48,872 | 26,417 | 1,392 | 578 | 28,248,016 |
| [32b-28r-32i-Zoe-Clara · 1024 B](#cpu-10) | dedicated | 32 | combinational | 48,872 | 26,421 | 1,392 | 578 | 28,248,016 |
| [32b-30r-32i-Zoe-Clara · 1024 B](#cpu-11) | shared | 32 | combinational | 48,872 | 26,426 | 1,392 | 578 | 28,248,016 |
| [32b-30r-32i-Zoe-Clara · 1024 B](#cpu-11) | dedicated | 32 | combinational | 48,872 | 26,429 | 1,392 | 578 | 28,248,016 |
| [32b-32r-32i-Zoe-Clara · 1024 B](#cpu-12) | dedicated | 32 | combinational | 48,872 | 29,847 | 2,416 | 579 | 28,296,888 |
| [32b-32r-32i-Zoe-Clara · 1024 B](#cpu-12) | shared | 32 | combinational | 48,872 | 30,577 | 2,416 | 579 | 28,296,888 |
| [32b-28r-26i-Virginia-Elena · 1024 B](#cpu-13) | shared | 32 | combinational | 49,173 | 24,026 | 1,089 | 577 | 28,372,821 |
| [32b-30r-26i-Virginia-Elena · 1024 B](#cpu-14) | shared | 32 | combinational | 49,173 | 24,028 | 1,089 | 577 | 28,372,821 |
| [32b-28r-26i-Virginia-Elena · 1024 B](#cpu-13) | dedicated | 32 | combinational | 49,173 | 24,246 | 1,089 | 577 | 28,372,821 |
| [32b-30r-26i-Virginia-Elena · 1024 B](#cpu-14) | dedicated | 32 | combinational | 49,173 | 24,248 | 1,089 | 577 | 28,372,821 |
| [32b-32r-26i-Virginia-Elena · 1024 B](#cpu-15) | shared | 32 | combinational | 49,173 | 28,199 | 2,113 | 578 | 28,421,994 |
| [32b-32r-26i-Virginia-Elena · 1024 B](#cpu-15) | dedicated | 32 | combinational | 49,173 | 28,419 | 2,113 | 578 | 28,421,994 |
| [32b-28r-28i-Zoe-Elena · 1024 B](#cpu-16) | shared | 32 | combinational | 49,611 | 24,146 | 1,089 | 577 | 28,625,547 |
| [32b-30r-28i-Zoe-Elena · 1024 B](#cpu-17) | shared | 32 | combinational | 49,611 | 24,148 | 1,089 | 577 | 28,625,547 |
| [32b-28r-28i-Zoe-Elena · 1024 B](#cpu-16) | dedicated | 32 | combinational | 49,611 | 24,366 | 1,089 | 577 | 28,625,547 |
| [32b-30r-28i-Zoe-Elena · 1024 B](#cpu-17) | dedicated | 32 | combinational | 49,611 | 24,368 | 1,089 | 577 | 28,625,547 |
| [32b-30r-30i-Virginia-Lucia · 1024 B](#cpu-20) | shared | 32 | combinational | 49,675 | 25,320 | 1,161 | 577 | 28,662,475 |
| [32b-30r-30i-Virginia-Lucia · 1024 B](#cpu-20) | dedicated | 32 | combinational | 49,675 | 25,501 | 1,161 | 577 | 28,662,475 |
| [32b-28r-30i-Virginia-Lucia · 1024 B](#cpu-19) | dedicated | 32 | combinational | 49,675 | 25,680 | 1,161 | 577 | 28,662,475 |
| [32b-28r-30i-Virginia-Lucia · 1024 B](#cpu-19) | shared | 32 | combinational | 49,675 | 25,755 | 1,161 | 577 | 28,662,475 |
| [32b-32r-28i-Zoe-Elena · 1024 B](#cpu-18) | shared | 32 | combinational | 49,611 | 28,319 | 2,113 | 578 | 28,675,158 |
| [32b-32r-28i-Zoe-Elena · 1024 B](#cpu-18) | dedicated | 32 | combinational | 49,611 | 28,539 | 2,113 | 578 | 28,675,158 |
| [32b-32r-30i-Virginia-Lucia · 1024 B](#cpu-21) | dedicated | 32 | combinational | 49,675 | 29,486 | 2,185 | 578 | 28,712,150 |
| [32b-32r-30i-Virginia-Lucia · 1024 B](#cpu-21) | shared | 32 | combinational | 49,675 | 29,762 | 2,185 | 578 | 28,712,150 |
| [32b-30r-32i-Zoe-Lucia · 1024 B](#cpu-23) | shared | 32 | combinational | 50,113 | 25,438 | 1,161 | 577 | 28,915,201 |
| [32b-28r-32i-Zoe-Lucia · 1024 B](#cpu-22) | dedicated | 32 | combinational | 50,113 | 25,697 | 1,161 | 577 | 28,915,201 |
| [32b-30r-32i-Zoe-Lucia · 1024 B](#cpu-23) | dedicated | 32 | combinational | 50,113 | 25,754 | 1,161 | 577 | 28,915,201 |
| [32b-28r-32i-Zoe-Lucia · 1024 B](#cpu-22) | shared | 32 | combinational | 50,113 | 25,965 | 1,161 | 577 | 28,915,201 |
| [32b-32r-32i-Zoe-Lucia · 1024 B](#cpu-24) | dedicated | 32 | combinational | 50,113 | 29,612 | 2,185 | 578 | 28,965,314 |
| [32b-32r-32i-Zoe-Lucia · 1024 B](#cpu-24) | shared | 32 | combinational | 50,113 | 29,814 | 2,185 | 578 | 28,965,314 |
| [32b-28r-24i-Valeria · 1024 B](#cpu-25) | dedicated | 1 | iterative32 | 531,727 | 14,457 | 1,162 | 56 | 29,776,712 |
| [32b-30r-24i-Valeria · 1024 B](#cpu-26) | dedicated | 1 | iterative32 | 531,727 | 14,459 | 1,162 | 56 | 29,776,712 |
| [32b-32r-24i-Valeria · 1024 B](#cpu-27) | dedicated | 1 | iterative32 | 531,727 | 18,630 | 2,186 | 57 | 30,308,439 |
| [32b-28r-26i-Vera · 1024 B](#cpu-31) | dedicated | 1 | iterative32 | 545,743 | 14,577 | 1,162 | 56 | 30,561,608 |
| [32b-30r-26i-Vera · 1024 B](#cpu-32) | dedicated | 1 | iterative32 | 545,743 | 14,579 | 1,162 | 56 | 30,561,608 |
| [32b-32r-26i-Vera · 1024 B](#cpu-33) | dedicated | 1 | iterative32 | 545,743 | 18,750 | 2,186 | 57 | 31,107,351 |
| [32b-28r-25i-Valeria-Elena · 1024 B](#cpu-37) | shared | 1 | iterative32 | 578,591 | 14,926 | 1,195 | 56 | 32,401,096 |
| [32b-30r-25i-Valeria-Elena · 1024 B](#cpu-38) | shared | 1 | iterative32 | 578,591 | 14,928 | 1,195 | 56 | 32,401,096 |
| [32b-28r-27i-Vera-Elena · 1024 B](#cpu-40) | shared | 1 | iterative32 | 585,818 | 15,046 | 1,195 | 56 | 32,805,808 |
| [32b-30r-27i-Vera-Elena · 1024 B](#cpu-41) | shared | 1 | iterative32 | 585,818 | 15,048 | 1,195 | 56 | 32,805,808 |
| [32b-32r-25i-Valeria-Elena · 1024 B](#cpu-39) | shared | 1 | iterative32 | 578,591 | 19,099 | 2,219 | 57 | 32,979,687 |
| [32b-32r-27i-Vera-Elena · 1024 B](#cpu-42) | shared | 1 | iterative32 | 585,818 | 19,219 | 2,219 | 57 | 33,391,626 |
| [32b-30r-29i-Valeria-Lucia · 1024 B](#cpu-44) | dedicated | 1 | iterative32 | 485,008 | 15,570 | 1,267 | 69 | 33,465,552 |
| [32b-28r-29i-Valeria-Lucia · 1024 B](#cpu-43) | dedicated | 1 | iterative32 | 485,008 | 15,580 | 1,267 | 69 | 33,465,552 |
| [32b-32r-29i-Valeria-Lucia · 1024 B](#cpu-45) | dedicated | 1 | iterative32 | 485,008 | 19,741 | 2,291 | 69 | 33,465,552 |
| [32b-28r-24i-Valeria · 1024 B](#cpu-25) | shared | 1 | iterative32 | 608,204 | 14,238 | 1,162 | 56 | 34,059,424 |
| [32b-30r-24i-Valeria · 1024 B](#cpu-26) | shared | 1 | iterative32 | 608,204 | 14,240 | 1,162 | 56 | 34,059,424 |
| [32b-28r-31i-Vera-Lucia · 1024 B](#cpu-46) | dedicated | 1 | iterative32 | 499,024 | 15,689 | 1,267 | 69 | 34,432,656 |
| [32b-30r-31i-Vera-Lucia · 1024 B](#cpu-47) | dedicated | 1 | iterative32 | 499,024 | 15,692 | 1,267 | 69 | 34,432,656 |
| [32b-32r-31i-Vera-Lucia · 1024 B](#cpu-48) | dedicated | 1 | iterative32 | 499,024 | 19,863 | 2,291 | 69 | 34,432,656 |
| [32b-28r-26i-Vera · 1024 B](#cpu-31) | shared | 1 | iterative32 | 615,431 | 14,358 | 1,162 | 56 | 34,464,136 |
| [32b-30r-26i-Vera · 1024 B](#cpu-32) | shared | 1 | iterative32 | 615,431 | 14,360 | 1,162 | 56 | 34,464,136 |
| [32b-32r-24i-Valeria · 1024 B](#cpu-27) | shared | 1 | iterative32 | 608,204 | 18,411 | 2,186 | 57 | 34,667,628 |
| [32b-32r-26i-Vera · 1024 B](#cpu-33) | shared | 1 | iterative32 | 615,431 | 18,531 | 2,186 | 57 | 35,079,567 |
| [32b-28r-29i-Valeria-Clara · 1024 B](#cpu-28) | dedicated | 1 | iterative32 | 483,767 | 16,953 | 1,498 | 73 | 35,314,991 |
| [32b-30r-29i-Valeria-Clara · 1024 B](#cpu-29) | dedicated | 1 | iterative32 | 483,767 | 16,965 | 1,498 | 73 | 35,314,991 |
| [32b-32r-29i-Valeria-Clara · 1024 B](#cpu-30) | dedicated | 1 | iterative32 | 483,767 | 20,884 | 2,522 | 73 | 35,314,991 |
| [32b-28r-31i-Vera-Clara · 1024 B](#cpu-34) | dedicated | 1 | iterative32 | 497,783 | 17,277 | 1,498 | 73 | 36,338,159 |
| [32b-30r-31i-Vera-Clara · 1024 B](#cpu-35) | dedicated | 1 | iterative32 | 497,783 | 17,301 | 1,498 | 73 | 36,338,159 |
| [32b-32r-31i-Vera-Clara · 1024 B](#cpu-36) | dedicated | 1 | iterative32 | 497,783 | 21,165 | 2,522 | 73 | 36,338,159 |
| [32b-30r-29i-Valeria-Lucia · 1024 B](#cpu-44) | shared | 1 | iterative32 | 540,715 | 15,351 | 1,267 | 70 | 37,850,050 |
| [32b-28r-29i-Valeria-Lucia · 1024 B](#cpu-43) | shared | 1 | iterative32 | 540,715 | 15,360 | 1,267 | 70 | 37,850,050 |
| [32b-32r-29i-Valeria-Lucia · 1024 B](#cpu-45) | shared | 1 | iterative32 | 540,715 | 19,522 | 2,291 | 70 | 37,850,050 |
| [32b-28r-31i-Vera-Lucia · 1024 B](#cpu-46) | shared | 1 | iterative32 | 547,942 | 15,470 | 1,267 | 70 | 38,355,940 |
| [32b-30r-31i-Vera-Lucia · 1024 B](#cpu-47) | shared | 1 | iterative32 | 547,942 | 15,473 | 1,267 | 70 | 38,355,940 |
| [32b-32r-31i-Vera-Lucia · 1024 B](#cpu-48) | shared | 1 | iterative32 | 547,942 | 19,644 | 2,291 | 70 | 38,355,940 |
| [32b-28r-24i-Valeria · 1024 B](#cpu-25) | shared | 32 | combinational | 66,510 | 21,700 | 1,056 | 577 | 38,376,270 |
| [32b-30r-24i-Valeria · 1024 B](#cpu-26) | shared | 32 | combinational | 66,510 | 21,702 | 1,056 | 577 | 38,376,270 |
| [32b-28r-24i-Valeria · 1024 B](#cpu-25) | dedicated | 32 | combinational | 66,510 | 21,920 | 1,056 | 577 | 38,376,270 |
| [32b-30r-24i-Valeria · 1024 B](#cpu-26) | dedicated | 32 | combinational | 66,510 | 21,922 | 1,056 | 577 | 38,376,270 |
| [32b-28r-29i-Valeria-Clara · 1024 B](#cpu-28) | shared | 32 | combinational | 66,538 | 24,037 | 1,392 | 577 | 38,392,426 |
| [32b-30r-29i-Valeria-Clara · 1024 B](#cpu-29) | shared | 32 | combinational | 66,538 | 24,039 | 1,392 | 577 | 38,392,426 |
| [32b-28r-29i-Valeria-Clara · 1024 B](#cpu-28) | dedicated | 32 | combinational | 66,538 | 24,257 | 1,392 | 577 | 38,392,426 |
| [32b-30r-29i-Valeria-Clara · 1024 B](#cpu-29) | dedicated | 32 | combinational | 66,538 | 24,259 | 1,392 | 577 | 38,392,426 |
| [32b-32r-24i-Valeria · 1024 B](#cpu-27) | shared | 32 | combinational | 66,510 | 25,873 | 2,080 | 578 | 38,442,780 |
| [32b-32r-24i-Valeria · 1024 B](#cpu-27) | dedicated | 32 | combinational | 66,510 | 26,093 | 2,080 | 578 | 38,442,780 |
| [32b-32r-29i-Valeria-Clara · 1024 B](#cpu-30) | dedicated | 32 | combinational | 66,538 | 28,430 | 2,416 | 578 | 38,458,964 |
| [32b-32r-29i-Valeria-Clara · 1024 B](#cpu-30) | shared | 32 | combinational | 66,538 | 28,440 | 2,416 | 578 | 38,458,964 |
| [32b-28r-26i-Vera · 1024 B](#cpu-31) | shared | 32 | combinational | 66,948 | 21,818 | 1,056 | 577 | 38,628,996 |
| [32b-30r-26i-Vera · 1024 B](#cpu-32) | shared | 32 | combinational | 66,948 | 21,820 | 1,056 | 577 | 38,628,996 |
| [32b-28r-26i-Vera · 1024 B](#cpu-31) | dedicated | 32 | combinational | 66,948 | 22,038 | 1,056 | 577 | 38,628,996 |
| [32b-30r-26i-Vera · 1024 B](#cpu-32) | dedicated | 32 | combinational | 66,948 | 22,040 | 1,056 | 577 | 38,628,996 |
| [32b-28r-31i-Vera-Clara · 1024 B](#cpu-34) | shared | 32 | combinational | 66,976 | 24,209 | 1,392 | 577 | 38,645,152 |
| [32b-30r-31i-Vera-Clara · 1024 B](#cpu-35) | shared | 32 | combinational | 66,976 | 24,217 | 1,392 | 577 | 38,645,152 |
| [32b-28r-31i-Vera-Clara · 1024 B](#cpu-34) | dedicated | 32 | combinational | 66,976 | 24,429 | 1,392 | 577 | 38,645,152 |
| [32b-30r-31i-Vera-Clara · 1024 B](#cpu-35) | dedicated | 32 | combinational | 66,976 | 24,437 | 1,392 | 577 | 38,645,152 |
| [32b-32r-26i-Vera · 1024 B](#cpu-33) | shared | 32 | combinational | 66,948 | 25,991 | 2,080 | 578 | 38,695,944 |
| [32b-32r-26i-Vera · 1024 B](#cpu-33) | dedicated | 32 | combinational | 66,948 | 26,211 | 2,080 | 578 | 38,695,944 |
| [32b-32r-31i-Vera-Clara · 1024 B](#cpu-36) | shared | 32 | combinational | 66,976 | 28,388 | 2,416 | 578 | 38,712,128 |
| [32b-32r-31i-Vera-Clara · 1024 B](#cpu-36) | dedicated | 32 | combinational | 66,976 | 28,733 | 2,416 | 578 | 38,712,128 |
| [32b-28r-25i-Valeria-Elena · 1024 B](#cpu-37) | shared | 32 | combinational | 67,277 | 22,404 | 1,089 | 577 | 38,818,829 |
| [32b-30r-25i-Valeria-Elena · 1024 B](#cpu-38) | shared | 32 | combinational | 67,277 | 22,406 | 1,089 | 577 | 38,818,829 |
| [32b-28r-25i-Valeria-Elena · 1024 B](#cpu-37) | dedicated | 32 | combinational | 67,277 | 22,624 | 1,089 | 577 | 38,818,829 |
| [32b-30r-25i-Valeria-Elena · 1024 B](#cpu-38) | dedicated | 32 | combinational | 67,277 | 22,626 | 1,089 | 577 | 38,818,829 |
| [32b-32r-25i-Valeria-Elena · 1024 B](#cpu-39) | shared | 32 | combinational | 67,277 | 26,577 | 2,113 | 578 | 38,886,106 |
| [32b-32r-25i-Valeria-Elena · 1024 B](#cpu-39) | dedicated | 32 | combinational | 67,277 | 26,797 | 2,113 | 578 | 38,886,106 |
| [32b-28r-27i-Vera-Elena · 1024 B](#cpu-40) | shared | 32 | combinational | 67,715 | 22,521 | 1,089 | 577 | 39,071,555 |
| [32b-30r-27i-Vera-Elena · 1024 B](#cpu-41) | shared | 32 | combinational | 67,715 | 22,523 | 1,089 | 577 | 39,071,555 |
| [32b-28r-27i-Vera-Elena · 1024 B](#cpu-40) | dedicated | 32 | combinational | 67,715 | 22,741 | 1,089 | 577 | 39,071,555 |
| [32b-30r-27i-Vera-Elena · 1024 B](#cpu-41) | dedicated | 32 | combinational | 67,715 | 22,743 | 1,089 | 577 | 39,071,555 |
| [32b-30r-29i-Valeria-Lucia · 1024 B](#cpu-44) | shared | 32 | combinational | 67,779 | 23,110 | 1,161 | 577 | 39,108,483 |
| [32b-30r-29i-Valeria-Lucia · 1024 B](#cpu-44) | dedicated | 32 | combinational | 67,779 | 23,511 | 1,161 | 577 | 39,108,483 |
| [32b-28r-29i-Valeria-Lucia · 1024 B](#cpu-43) | dedicated | 32 | combinational | 67,779 | 23,627 | 1,161 | 577 | 39,108,483 |
| [32b-28r-29i-Valeria-Lucia · 1024 B](#cpu-43) | shared | 32 | combinational | 67,779 | 23,823 | 1,161 | 577 | 39,108,483 |
| [32b-32r-27i-Vera-Elena · 1024 B](#cpu-42) | shared | 32 | combinational | 67,715 | 26,694 | 2,113 | 578 | 39,139,270 |
| [32b-32r-27i-Vera-Elena · 1024 B](#cpu-42) | dedicated | 32 | combinational | 67,715 | 26,914 | 2,113 | 578 | 39,139,270 |
| [32b-32r-29i-Valeria-Lucia · 1024 B](#cpu-45) | shared | 32 | combinational | 67,779 | 27,397 | 2,185 | 578 | 39,176,262 |
| [32b-32r-29i-Valeria-Lucia · 1024 B](#cpu-45) | dedicated | 32 | combinational | 67,779 | 27,501 | 2,185 | 578 | 39,176,262 |
| [32b-30r-31i-Vera-Lucia · 1024 B](#cpu-47) | shared | 32 | combinational | 68,217 | 23,228 | 1,161 | 577 | 39,361,209 |
| [32b-30r-31i-Vera-Lucia · 1024 B](#cpu-47) | dedicated | 32 | combinational | 68,217 | 23,876 | 1,161 | 577 | 39,361,209 |
| [32b-28r-31i-Vera-Lucia · 1024 B](#cpu-46) | shared | 32 | combinational | 68,217 | 24,037 | 1,161 | 577 | 39,361,209 |
| [32b-28r-31i-Vera-Lucia · 1024 B](#cpu-46) | dedicated | 32 | combinational | 68,217 | 24,257 | 1,161 | 577 | 39,361,209 |
| [32b-32r-31i-Vera-Lucia · 1024 B](#cpu-48) | dedicated | 32 | combinational | 68,217 | 27,618 | 2,185 | 578 | 39,429,426 |
| [32b-32r-31i-Vera-Lucia · 1024 B](#cpu-48) | shared | 32 | combinational | 68,217 | 27,712 | 2,185 | 578 | 39,429,426 |
| [32b-30r-29i-Valeria-Clara · 1024 B](#cpu-29) | shared | 1 | iterative32 | 539,474 | 16,281 | 1,498 | 74 | 39,921,076 |
| [32b-28r-29i-Valeria-Clara · 1024 B](#cpu-28) | shared | 1 | iterative32 | 539,474 | 16,290 | 1,498 | 74 | 39,921,076 |
| [32b-32r-29i-Valeria-Clara · 1024 B](#cpu-30) | shared | 1 | iterative32 | 539,474 | 20,452 | 2,522 | 74 | 39,921,076 |
| [32b-28r-31i-Vera-Clara · 1024 B](#cpu-34) | shared | 1 | iterative32 | 546,701 | 16,456 | 1,498 | 74 | 40,455,874 |
| [32b-30r-31i-Vera-Clara · 1024 B](#cpu-35) | shared | 1 | iterative32 | 546,701 | 16,459 | 1,498 | 74 | 40,455,874 |
| [32b-32r-31i-Vera-Clara · 1024 B](#cpu-36) | shared | 1 | iterative32 | 546,701 | 20,630 | 2,522 | 74 | 40,455,874 |
| [32b-28r-30i-Virginia-Clara · 1024 B](#cpu-4) | dedicated | 8 | combinational | 72,587 | 24,306 | 1,427 | 577 | 41,882,699 |
| [32b-30r-30i-Virginia-Clara · 1024 B](#cpu-5) | dedicated | 8 | combinational | 72,587 | 24,308 | 1,427 | 577 | 41,882,699 |
| [32b-32r-30i-Virginia-Clara · 1024 B](#cpu-6) | dedicated | 8 | combinational | 72,587 | 28,484 | 2,451 | 578 | 41,955,286 |
| [32b-28r-26i-Virginia-Elena · 1024 B](#cpu-13) | dedicated | 8 | combinational | 72,825 | 22,944 | 1,124 | 577 | 42,020,025 |
| [32b-30r-26i-Virginia-Elena · 1024 B](#cpu-14) | dedicated | 8 | combinational | 72,825 | 22,946 | 1,124 | 577 | 42,020,025 |
| [32b-32r-26i-Virginia-Elena · 1024 B](#cpu-15) | dedicated | 8 | combinational | 72,825 | 27,117 | 2,148 | 578 | 42,092,850 |
| [32b-28r-30i-Virginia-Lucia · 1024 B](#cpu-19) | dedicated | 8 | combinational | 73,828 | 25,461 | 1,196 | 577 | 42,598,756 |
| [32b-30r-30i-Virginia-Lucia · 1024 B](#cpu-20) | dedicated | 8 | combinational | 73,828 | 25,463 | 1,196 | 577 | 42,598,756 |
| [32b-32r-30i-Virginia-Lucia · 1024 B](#cpu-21) | dedicated | 8 | combinational | 73,828 | 29,476 | 2,220 | 578 | 42,672,584 |
| [32b-30r-32i-Zoe-Clara · 1024 B](#cpu-11) | dedicated | 8 | combinational | 74,339 | 24,473 | 1,427 | 578 | 42,967,942 |
| [32b-28r-32i-Zoe-Clara · 1024 B](#cpu-10) | dedicated | 8 | combinational | 74,339 | 24,485 | 1,427 | 578 | 42,967,942 |
| [32b-28r-28i-Zoe-Elena · 1024 B](#cpu-16) | dedicated | 8 | combinational | 74,577 | 23,067 | 1,124 | 577 | 43,030,929 |
| [32b-30r-28i-Zoe-Elena · 1024 B](#cpu-17) | dedicated | 8 | combinational | 74,577 | 23,069 | 1,124 | 577 | 43,030,929 |
| [32b-32r-32i-Zoe-Clara · 1024 B](#cpu-12) | dedicated | 8 | combinational | 74,339 | 28,644 | 2,451 | 579 | 43,042,281 |
| [32b-32r-28i-Zoe-Elena · 1024 B](#cpu-18) | dedicated | 8 | combinational | 74,577 | 27,240 | 2,148 | 578 | 43,105,506 |
| [32b-30r-32i-Zoe-Lucia · 1024 B](#cpu-23) | dedicated | 8 | combinational | 75,580 | 25,574 | 1,196 | 577 | 43,609,660 |
| [32b-28r-32i-Zoe-Lucia · 1024 B](#cpu-22) | dedicated | 8 | combinational | 75,580 | 25,581 | 1,196 | 577 | 43,609,660 |
| [32b-32r-32i-Zoe-Lucia · 1024 B](#cpu-24) | dedicated | 8 | combinational | 75,580 | 29,477 | 2,220 | 578 | 43,685,240 |
| [32b-28r-25i-Virginia · 1024 B](#cpu-1) | dedicated | 8 | combinational | 77,203 | 22,255 | 1,091 | 577 | 44,546,131 |
| [32b-30r-25i-Virginia · 1024 B](#cpu-2) | dedicated | 8 | combinational | 77,203 | 22,257 | 1,091 | 577 | 44,546,131 |
| [32b-32r-25i-Virginia · 1024 B](#cpu-3) | dedicated | 8 | combinational | 77,203 | 26,428 | 2,115 | 578 | 44,623,334 |
| [32b-28r-30i-Virginia-Clara · 1024 B](#cpu-4) | shared | 8 | combinational | 77,978 | 24,087 | 1,427 | 577 | 44,993,306 |
| [32b-30r-30i-Virginia-Clara · 1024 B](#cpu-5) | shared | 8 | combinational | 77,978 | 24,089 | 1,427 | 577 | 44,993,306 |
| [32b-32r-30i-Virginia-Clara · 1024 B](#cpu-6) | shared | 8 | combinational | 77,978 | 28,260 | 2,451 | 578 | 45,071,284 |
| [32b-28r-27i-Zoe · 1024 B](#cpu-7) | dedicated | 8 | combinational | 78,955 | 22,379 | 1,091 | 577 | 45,557,035 |
| [32b-30r-27i-Zoe · 1024 B](#cpu-8) | dedicated | 8 | combinational | 78,955 | 22,381 | 1,091 | 577 | 45,557,035 |
| [32b-32r-27i-Zoe · 1024 B](#cpu-9) | dedicated | 8 | combinational | 78,955 | 26,552 | 2,115 | 578 | 45,635,990 |
| [32b-30r-32i-Zoe-Clara · 1024 B](#cpu-11) | shared | 8 | combinational | 79,073 | 24,254 | 1,427 | 578 | 45,704,194 |
| [32b-28r-32i-Zoe-Clara · 1024 B](#cpu-10) | shared | 8 | combinational | 79,073 | 24,266 | 1,427 | 578 | 45,704,194 |
| [32b-28r-30i-Virginia-Lucia · 1024 B](#cpu-19) | shared | 8 | combinational | 79,219 | 23,156 | 1,196 | 577 | 45,709,363 |
| [32b-30r-30i-Virginia-Lucia · 1024 B](#cpu-20) | shared | 8 | combinational | 79,219 | 23,158 | 1,196 | 577 | 45,709,363 |
| [32b-32r-32i-Zoe-Clara · 1024 B](#cpu-12) | shared | 8 | combinational | 79,073 | 28,425 | 2,451 | 579 | 45,783,267 |
| [32b-32r-30i-Virginia-Lucia · 1024 B](#cpu-21) | shared | 8 | combinational | 79,219 | 27,329 | 2,220 | 578 | 45,788,582 |
| [32b-30r-32i-Zoe-Lucia · 1024 B](#cpu-23) | shared | 8 | combinational | 80,314 | 23,269 | 1,196 | 577 | 46,341,178 |
| [32b-28r-32i-Zoe-Lucia · 1024 B](#cpu-22) | shared | 8 | combinational | 80,314 | 23,276 | 1,196 | 577 | 46,341,178 |
| [32b-32r-32i-Zoe-Lucia · 1024 B](#cpu-24) | shared | 8 | combinational | 80,314 | 27,440 | 2,220 | 578 | 46,421,492 |
| [32b-28r-26i-Virginia-Elena · 1024 B](#cpu-13) | shared | 8 | combinational | 82,431 | 22,725 | 1,124 | 577 | 47,562,687 |
| [32b-30r-26i-Virginia-Elena · 1024 B](#cpu-14) | shared | 8 | combinational | 82,431 | 22,727 | 1,124 | 577 | 47,562,687 |
| [32b-32r-26i-Virginia-Elena · 1024 B](#cpu-15) | shared | 8 | combinational | 82,431 | 26,898 | 2,148 | 578 | 47,645,118 |
| [32b-28r-28i-Zoe-Elena · 1024 B](#cpu-16) | shared | 8 | combinational | 83,526 | 22,848 | 1,124 | 577 | 48,194,502 |
| [32b-30r-28i-Zoe-Elena · 1024 B](#cpu-17) | shared | 8 | combinational | 83,526 | 22,850 | 1,124 | 577 | 48,194,502 |
| [32b-32r-28i-Zoe-Elena · 1024 B](#cpu-18) | shared | 8 | combinational | 83,526 | 27,021 | 2,148 | 578 | 48,278,028 |
| [32b-28r-25i-Virginia · 1024 B](#cpu-1) | shared | 8 | combinational | 84,604 | 22,036 | 1,091 | 577 | 48,816,508 |
| [32b-30r-25i-Virginia · 1024 B](#cpu-2) | shared | 8 | combinational | 84,604 | 22,038 | 1,091 | 577 | 48,816,508 |
| [32b-32r-25i-Virginia · 1024 B](#cpu-3) | shared | 8 | combinational | 84,604 | 26,209 | 2,115 | 578 | 48,901,112 |
| [32b-28r-27i-Zoe · 1024 B](#cpu-7) | shared | 8 | combinational | 85,699 | 22,160 | 1,091 | 577 | 49,448,323 |
| [32b-30r-27i-Zoe · 1024 B](#cpu-8) | shared | 8 | combinational | 85,699 | 22,162 | 1,091 | 577 | 49,448,323 |
| [32b-32r-27i-Zoe · 1024 B](#cpu-9) | shared | 8 | combinational | 85,699 | 26,333 | 2,115 | 578 | 49,534,022 |
| [32b-30r-29i-Valeria-Clara · 1024 B](#cpu-29) | dedicated | 8 | combinational | 106,798 | 24,107 | 1,427 | 577 | 61,622,446 |
| [32b-28r-29i-Valeria-Clara · 1024 B](#cpu-28) | dedicated | 8 | combinational | 106,798 | 24,110 | 1,427 | 577 | 61,622,446 |
| [32b-32r-29i-Valeria-Clara · 1024 B](#cpu-30) | dedicated | 8 | combinational | 106,798 | 28,278 | 2,451 | 578 | 61,729,244 |
| [32b-28r-25i-Valeria-Elena · 1024 B](#cpu-37) | dedicated | 8 | combinational | 107,036 | 22,744 | 1,124 | 577 | 61,759,772 |
| [32b-30r-25i-Valeria-Elena · 1024 B](#cpu-38) | dedicated | 8 | combinational | 107,036 | 22,746 | 1,124 | 577 | 61,759,772 |
| [32b-32r-25i-Valeria-Elena · 1024 B](#cpu-39) | dedicated | 8 | combinational | 107,036 | 26,917 | 2,148 | 578 | 61,866,808 |
| [32b-30r-29i-Valeria-Lucia · 1024 B](#cpu-44) | dedicated | 8 | combinational | 108,039 | 23,472 | 1,196 | 577 | 62,338,503 |
| [32b-28r-29i-Valeria-Lucia · 1024 B](#cpu-43) | dedicated | 8 | combinational | 108,039 | 23,475 | 1,196 | 577 | 62,338,503 |
| [32b-32r-29i-Valeria-Lucia · 1024 B](#cpu-45) | dedicated | 8 | combinational | 108,039 | 28,083 | 2,220 | 578 | 62,446,542 |
| [32b-28r-31i-Vera-Clara · 1024 B](#cpu-34) | dedicated | 8 | combinational | 108,550 | 24,289 | 1,427 | 577 | 62,633,350 |
| [32b-30r-31i-Vera-Clara · 1024 B](#cpu-35) | dedicated | 8 | combinational | 108,550 | 24,290 | 1,427 | 577 | 62,633,350 |
| [32b-32r-31i-Vera-Clara · 1024 B](#cpu-36) | dedicated | 8 | combinational | 108,550 | 28,448 | 2,451 | 578 | 62,741,900 |
| [32b-28r-27i-Vera-Elena · 1024 B](#cpu-40) | dedicated | 8 | combinational | 108,788 | 22,864 | 1,124 | 577 | 62,770,676 |
| [32b-30r-27i-Vera-Elena · 1024 B](#cpu-41) | dedicated | 8 | combinational | 108,788 | 22,866 | 1,124 | 577 | 62,770,676 |
| [32b-32r-27i-Vera-Elena · 1024 B](#cpu-42) | dedicated | 8 | combinational | 108,788 | 27,037 | 2,148 | 578 | 62,879,464 |
| [32b-28r-31i-Vera-Lucia · 1024 B](#cpu-46) | dedicated | 8 | combinational | 109,791 | 23,598 | 1,196 | 577 | 63,349,407 |
| [32b-30r-31i-Vera-Lucia · 1024 B](#cpu-47) | dedicated | 8 | combinational | 109,791 | 23,598 | 1,196 | 577 | 63,349,407 |
| [32b-32r-31i-Vera-Lucia · 1024 B](#cpu-48) | dedicated | 8 | combinational | 109,791 | 28,044 | 2,220 | 578 | 63,459,198 |
| [32b-28r-24i-Valeria · 1024 B](#cpu-25) | dedicated | 8 | combinational | 111,414 | 22,057 | 1,091 | 577 | 64,285,878 |
| [32b-30r-24i-Valeria · 1024 B](#cpu-26) | dedicated | 8 | combinational | 111,414 | 22,059 | 1,091 | 577 | 64,285,878 |
| [32b-32r-24i-Valeria · 1024 B](#cpu-27) | dedicated | 8 | combinational | 111,414 | 26,230 | 2,115 | 578 | 64,397,292 |
| [32b-30r-29i-Valeria-Clara · 1024 B](#cpu-29) | shared | 8 | combinational | 112,189 | 23,888 | 1,427 | 577 | 64,733,053 |
| [32b-28r-29i-Valeria-Clara · 1024 B](#cpu-28) | shared | 8 | combinational | 112,189 | 23,892 | 1,427 | 577 | 64,733,053 |
| [32b-32r-29i-Valeria-Clara · 1024 B](#cpu-30) | shared | 8 | combinational | 112,189 | 28,059 | 2,451 | 578 | 64,845,242 |
| [32b-28r-26i-Vera · 1024 B](#cpu-31) | dedicated | 8 | combinational | 113,166 | 22,176 | 1,091 | 577 | 65,296,782 |
| [32b-30r-26i-Vera · 1024 B](#cpu-32) | dedicated | 8 | combinational | 113,166 | 22,178 | 1,091 | 577 | 65,296,782 |
| [32b-28r-31i-Vera-Clara · 1024 B](#cpu-34) | shared | 8 | combinational | 113,284 | 24,070 | 1,427 | 577 | 65,364,868 |
| [32b-30r-31i-Vera-Clara · 1024 B](#cpu-35) | shared | 8 | combinational | 113,284 | 24,071 | 1,427 | 577 | 65,364,868 |
| [32b-32r-26i-Vera · 1024 B](#cpu-33) | dedicated | 8 | combinational | 113,166 | 26,349 | 2,115 | 578 | 65,409,948 |
| [32b-30r-29i-Valeria-Lucia · 1024 B](#cpu-44) | shared | 8 | combinational | 113,430 | 22,957 | 1,196 | 577 | 65,449,110 |
| [32b-28r-29i-Valeria-Lucia · 1024 B](#cpu-43) | shared | 8 | combinational | 113,430 | 22,961 | 1,196 | 577 | 65,449,110 |
| [32b-32r-31i-Vera-Clara · 1024 B](#cpu-36) | shared | 8 | combinational | 113,284 | 28,229 | 2,451 | 578 | 65,478,152 |
| [32b-32r-29i-Valeria-Lucia · 1024 B](#cpu-45) | shared | 8 | combinational | 113,430 | 27,128 | 2,220 | 578 | 65,562,540 |
| [32b-28r-31i-Vera-Lucia · 1024 B](#cpu-46) | shared | 8 | combinational | 114,525 | 23,083 | 1,196 | 577 | 66,080,925 |
| [32b-30r-31i-Vera-Lucia · 1024 B](#cpu-47) | shared | 8 | combinational | 114,525 | 23,083 | 1,196 | 577 | 66,080,925 |
| [32b-32r-31i-Vera-Lucia · 1024 B](#cpu-48) | shared | 8 | combinational | 114,525 | 27,239 | 2,220 | 578 | 66,195,450 |
| [32b-28r-25i-Valeria-Elena · 1024 B](#cpu-37) | shared | 8 | combinational | 116,642 | 22,525 | 1,124 | 577 | 67,302,434 |
| [32b-30r-25i-Valeria-Elena · 1024 B](#cpu-38) | shared | 8 | combinational | 116,642 | 22,527 | 1,124 | 577 | 67,302,434 |
| [32b-32r-25i-Valeria-Elena · 1024 B](#cpu-39) | shared | 8 | combinational | 116,642 | 26,698 | 2,148 | 578 | 67,419,076 |
| [32b-28r-27i-Vera-Elena · 1024 B](#cpu-40) | shared | 8 | combinational | 117,737 | 22,645 | 1,124 | 577 | 67,934,249 |
| [32b-30r-27i-Vera-Elena · 1024 B](#cpu-41) | shared | 8 | combinational | 117,737 | 22,647 | 1,124 | 577 | 67,934,249 |
| [32b-32r-27i-Vera-Elena · 1024 B](#cpu-42) | shared | 8 | combinational | 117,737 | 26,818 | 2,148 | 578 | 68,051,986 |
| [32b-28r-24i-Valeria · 1024 B](#cpu-25) | shared | 8 | combinational | 118,815 | 21,838 | 1,091 | 577 | 68,556,255 |
| [32b-30r-24i-Valeria · 1024 B](#cpu-26) | shared | 8 | combinational | 118,815 | 21,840 | 1,091 | 577 | 68,556,255 |
| [32b-32r-24i-Valeria · 1024 B](#cpu-27) | shared | 8 | combinational | 118,815 | 26,011 | 2,115 | 578 | 68,675,070 |
| [32b-28r-26i-Vera · 1024 B](#cpu-31) | shared | 8 | combinational | 119,910 | 21,957 | 1,091 | 577 | 69,188,070 |
| [32b-30r-26i-Vera · 1024 B](#cpu-32) | shared | 8 | combinational | 119,910 | 21,959 | 1,091 | 577 | 69,188,070 |
| [32b-32r-26i-Vera · 1024 B](#cpu-33) | shared | 8 | combinational | 119,910 | 26,130 | 2,115 | 578 | 69,307,980 |
| [32b-28r-26i-Virginia-Elena · 1024 B](#cpu-13) | dedicated | 1 | combinational | 293,577 | 22,944 | 1,127 | 577 | 169,393,929 |
| [32b-30r-26i-Virginia-Elena · 1024 B](#cpu-14) | dedicated | 1 | combinational | 293,577 | 22,946 | 1,127 | 577 | 169,393,929 |
| [32b-32r-26i-Virginia-Elena · 1024 B](#cpu-15) | dedicated | 1 | combinational | 293,577 | 27,117 | 2,151 | 578 | 169,687,506 |
| [32b-28r-30i-Virginia-Clara · 1024 B](#cpu-4) | dedicated | 1 | combinational | 298,015 | 24,306 | 1,430 | 577 | 171,954,655 |
| [32b-30r-30i-Virginia-Clara · 1024 B](#cpu-5) | dedicated | 1 | combinational | 298,015 | 24,308 | 1,430 | 577 | 171,954,655 |
| [32b-32r-30i-Virginia-Clara · 1024 B](#cpu-6) | dedicated | 1 | combinational | 298,015 | 28,484 | 2,454 | 578 | 172,252,670 |
| [32b-28r-30i-Virginia-Lucia · 1024 B](#cpu-19) | dedicated | 1 | combinational | 299,256 | 25,461 | 1,199 | 577 | 172,670,712 |
| [32b-30r-30i-Virginia-Lucia · 1024 B](#cpu-20) | dedicated | 1 | combinational | 299,256 | 25,463 | 1,199 | 577 | 172,670,712 |
| [32b-32r-30i-Virginia-Lucia · 1024 B](#cpu-21) | dedicated | 1 | combinational | 299,256 | 29,983 | 2,223 | 578 | 172,969,968 |
| [32b-28r-28i-Zoe-Elena · 1024 B](#cpu-16) | dedicated | 1 | combinational | 307,593 | 23,067 | 1,127 | 577 | 177,481,161 |
| [32b-30r-28i-Zoe-Elena · 1024 B](#cpu-17) | dedicated | 1 | combinational | 307,593 | 23,069 | 1,127 | 577 | 177,481,161 |
| [32b-32r-28i-Zoe-Elena · 1024 B](#cpu-18) | dedicated | 1 | combinational | 307,593 | 27,240 | 2,151 | 578 | 177,788,754 |
| [32b-30r-32i-Zoe-Clara · 1024 B](#cpu-11) | dedicated | 1 | combinational | 312,031 | 24,473 | 1,430 | 578 | 180,353,918 |
| [32b-28r-32i-Zoe-Clara · 1024 B](#cpu-10) | dedicated | 1 | combinational | 312,031 | 24,485 | 1,430 | 578 | 180,353,918 |
| [32b-32r-32i-Zoe-Clara · 1024 B](#cpu-12) | dedicated | 1 | combinational | 312,031 | 28,644 | 2,454 | 579 | 180,665,949 |
| [32b-30r-32i-Zoe-Lucia · 1024 B](#cpu-23) | dedicated | 1 | combinational | 313,272 | 25,574 | 1,199 | 577 | 180,757,944 |
| [32b-28r-32i-Zoe-Lucia · 1024 B](#cpu-22) | dedicated | 1 | combinational | 313,272 | 25,581 | 1,199 | 577 | 180,757,944 |
| [32b-32r-32i-Zoe-Lucia · 1024 B](#cpu-24) | dedicated | 1 | combinational | 313,272 | 29,979 | 2,223 | 578 | 181,071,216 |
| [32b-28r-25i-Virginia · 1024 B](#cpu-1) | dedicated | 1 | combinational | 345,975 | 22,255 | 1,094 | 577 | 199,627,575 |
| [32b-30r-25i-Virginia · 1024 B](#cpu-2) | dedicated | 1 | combinational | 345,975 | 22,257 | 1,094 | 577 | 199,627,575 |
| [32b-32r-25i-Virginia · 1024 B](#cpu-3) | dedicated | 1 | combinational | 345,975 | 26,428 | 2,118 | 578 | 199,973,550 |
| [32b-28r-30i-Virginia-Clara · 1024 B](#cpu-4) | shared | 1 | combinational | 353,722 | 24,087 | 1,430 | 577 | 204,097,594 |
| [32b-30r-30i-Virginia-Clara · 1024 B](#cpu-5) | shared | 1 | combinational | 353,722 | 24,089 | 1,430 | 577 | 204,097,594 |
| [32b-32r-30i-Virginia-Clara · 1024 B](#cpu-6) | shared | 1 | combinational | 353,722 | 28,260 | 2,454 | 578 | 204,451,316 |
| [32b-28r-30i-Virginia-Lucia · 1024 B](#cpu-19) | shared | 1 | combinational | 354,963 | 23,156 | 1,199 | 577 | 204,813,651 |
| [32b-30r-30i-Virginia-Lucia · 1024 B](#cpu-20) | shared | 1 | combinational | 354,963 | 23,158 | 1,199 | 577 | 204,813,651 |
| [32b-32r-30i-Virginia-Lucia · 1024 B](#cpu-21) | shared | 1 | combinational | 354,963 | 27,329 | 2,223 | 578 | 205,168,614 |
| [32b-28r-27i-Zoe · 1024 B](#cpu-7) | dedicated | 1 | combinational | 359,991 | 22,379 | 1,094 | 577 | 207,714,807 |
| [32b-30r-27i-Zoe · 1024 B](#cpu-8) | dedicated | 1 | combinational | 359,991 | 22,381 | 1,094 | 577 | 207,714,807 |
| [32b-32r-27i-Zoe · 1024 B](#cpu-9) | dedicated | 1 | combinational | 359,991 | 26,552 | 2,118 | 578 | 208,074,798 |
| [32b-30r-32i-Zoe-Clara · 1024 B](#cpu-11) | shared | 1 | combinational | 360,949 | 24,254 | 1,430 | 578 | 208,628,522 |
| [32b-28r-32i-Zoe-Clara · 1024 B](#cpu-10) | shared | 1 | combinational | 360,949 | 24,266 | 1,430 | 578 | 208,628,522 |
| [32b-30r-32i-Zoe-Lucia · 1024 B](#cpu-23) | shared | 1 | combinational | 362,190 | 23,269 | 1,199 | 577 | 208,983,630 |
| [32b-28r-32i-Zoe-Lucia · 1024 B](#cpu-22) | shared | 1 | combinational | 362,190 | 23,276 | 1,199 | 577 | 208,983,630 |
| [32b-32r-32i-Zoe-Clara · 1024 B](#cpu-12) | shared | 1 | combinational | 360,949 | 28,425 | 2,454 | 579 | 208,989,471 |
| [32b-32r-32i-Zoe-Lucia · 1024 B](#cpu-24) | shared | 1 | combinational | 362,190 | 27,440 | 2,223 | 578 | 209,345,820 |
| [32b-28r-26i-Virginia-Elena · 1024 B](#cpu-13) | shared | 1 | combinational | 392,839 | 22,725 | 1,127 | 577 | 226,668,103 |
| [32b-30r-26i-Virginia-Elena · 1024 B](#cpu-14) | shared | 1 | combinational | 392,839 | 22,727 | 1,127 | 577 | 226,668,103 |
| [32b-32r-26i-Virginia-Elena · 1024 B](#cpu-15) | shared | 1 | combinational | 392,839 | 26,898 | 2,151 | 578 | 227,060,942 |
| [32b-28r-28i-Zoe-Elena · 1024 B](#cpu-16) | shared | 1 | combinational | 400,066 | 22,848 | 1,127 | 577 | 230,838,082 |
| [32b-30r-28i-Zoe-Elena · 1024 B](#cpu-17) | shared | 1 | combinational | 400,066 | 22,850 | 1,127 | 577 | 230,838,082 |
| [32b-32r-28i-Zoe-Elena · 1024 B](#cpu-18) | shared | 1 | combinational | 400,066 | 27,021 | 2,151 | 578 | 231,238,148 |
| [32b-28r-25i-Virginia · 1024 B](#cpu-1) | shared | 1 | combinational | 422,452 | 22,036 | 1,094 | 577 | 243,754,804 |
| [32b-30r-25i-Virginia · 1024 B](#cpu-2) | shared | 1 | combinational | 422,452 | 22,038 | 1,094 | 577 | 243,754,804 |
| [32b-32r-25i-Virginia · 1024 B](#cpu-3) | shared | 1 | combinational | 422,452 | 26,209 | 2,118 | 578 | 244,177,256 |
| [32b-28r-27i-Zoe · 1024 B](#cpu-7) | shared | 1 | combinational | 429,679 | 22,160 | 1,094 | 577 | 247,924,783 |
| [32b-30r-27i-Zoe · 1024 B](#cpu-8) | shared | 1 | combinational | 429,679 | 22,162 | 1,094 | 577 | 247,924,783 |
| [32b-32r-27i-Zoe · 1024 B](#cpu-9) | shared | 1 | combinational | 429,679 | 26,333 | 2,118 | 578 | 248,354,462 |
| [32b-28r-25i-Valeria-Elena · 1024 B](#cpu-37) | dedicated | 1 | combinational | 478,120 | 22,744 | 1,127 | 577 | 275,875,240 |
| [32b-30r-25i-Valeria-Elena · 1024 B](#cpu-38) | dedicated | 1 | combinational | 478,120 | 22,746 | 1,127 | 577 | 275,875,240 |
| [32b-32r-25i-Valeria-Elena · 1024 B](#cpu-39) | dedicated | 1 | combinational | 478,120 | 26,917 | 2,151 | 578 | 276,353,360 |
| [32b-30r-29i-Valeria-Clara · 1024 B](#cpu-29) | dedicated | 1 | combinational | 482,558 | 24,107 | 1,430 | 577 | 278,435,966 |
| [32b-28r-29i-Valeria-Clara · 1024 B](#cpu-28) | dedicated | 1 | combinational | 482,558 | 24,110 | 1,430 | 577 | 278,435,966 |
| [32b-32r-29i-Valeria-Clara · 1024 B](#cpu-30) | dedicated | 1 | combinational | 482,558 | 28,278 | 2,454 | 578 | 278,918,524 |
| [32b-30r-29i-Valeria-Lucia · 1024 B](#cpu-44) | dedicated | 1 | combinational | 483,799 | 23,472 | 1,199 | 577 | 279,152,023 |
| [32b-28r-29i-Valeria-Lucia · 1024 B](#cpu-43) | dedicated | 1 | combinational | 483,799 | 23,475 | 1,199 | 577 | 279,152,023 |
| [32b-32r-29i-Valeria-Lucia · 1024 B](#cpu-45) | dedicated | 1 | combinational | 483,799 | 27,643 | 2,223 | 578 | 279,635,822 |
| [32b-28r-27i-Vera-Elena · 1024 B](#cpu-40) | dedicated | 1 | combinational | 492,136 | 22,864 | 1,127 | 577 | 283,962,472 |
| [32b-30r-27i-Vera-Elena · 1024 B](#cpu-41) | dedicated | 1 | combinational | 492,136 | 22,866 | 1,127 | 577 | 283,962,472 |
| [32b-32r-27i-Vera-Elena · 1024 B](#cpu-42) | dedicated | 1 | combinational | 492,136 | 27,037 | 2,151 | 578 | 284,454,608 |
| [32b-28r-31i-Vera-Clara · 1024 B](#cpu-34) | dedicated | 1 | combinational | 496,574 | 24,289 | 1,430 | 577 | 286,523,198 |
| [32b-30r-31i-Vera-Clara · 1024 B](#cpu-35) | dedicated | 1 | combinational | 496,574 | 24,290 | 1,430 | 577 | 286,523,198 |
| [32b-32r-31i-Vera-Clara · 1024 B](#cpu-36) | dedicated | 1 | combinational | 496,574 | 28,448 | 2,454 | 578 | 287,019,772 |
| [32b-28r-31i-Vera-Lucia · 1024 B](#cpu-46) | dedicated | 1 | combinational | 497,815 | 23,598 | 1,199 | 577 | 287,239,255 |
| [32b-30r-31i-Vera-Lucia · 1024 B](#cpu-47) | dedicated | 1 | combinational | 497,815 | 23,598 | 1,199 | 577 | 287,239,255 |
| [32b-32r-31i-Vera-Lucia · 1024 B](#cpu-48) | dedicated | 1 | combinational | 497,815 | 27,754 | 2,223 | 578 | 287,737,070 |
| [32b-28r-24i-Valeria · 1024 B](#cpu-25) | dedicated | 1 | combinational | 530,518 | 22,057 | 1,094 | 577 | 306,108,886 |
| [32b-30r-24i-Valeria · 1024 B](#cpu-26) | dedicated | 1 | combinational | 530,518 | 22,059 | 1,094 | 577 | 306,108,886 |
| [32b-32r-24i-Valeria · 1024 B](#cpu-27) | dedicated | 1 | combinational | 530,518 | 26,230 | 2,118 | 578 | 306,639,404 |
| [32b-30r-29i-Valeria-Clara · 1024 B](#cpu-29) | shared | 1 | combinational | 538,265 | 23,888 | 1,430 | 577 | 310,578,905 |
| [32b-28r-29i-Valeria-Clara · 1024 B](#cpu-28) | shared | 1 | combinational | 538,265 | 23,892 | 1,430 | 577 | 310,578,905 |
| [32b-32r-29i-Valeria-Clara · 1024 B](#cpu-30) | shared | 1 | combinational | 538,265 | 28,059 | 2,454 | 578 | 311,117,170 |
| [32b-30r-29i-Valeria-Lucia · 1024 B](#cpu-44) | shared | 1 | combinational | 539,506 | 22,957 | 1,199 | 577 | 311,294,962 |
| [32b-28r-29i-Valeria-Lucia · 1024 B](#cpu-43) | shared | 1 | combinational | 539,506 | 22,961 | 1,199 | 577 | 311,294,962 |
| [32b-32r-29i-Valeria-Lucia · 1024 B](#cpu-45) | shared | 1 | combinational | 539,506 | 27,128 | 2,223 | 578 | 311,834,468 |
| [32b-28r-26i-Vera · 1024 B](#cpu-31) | dedicated | 1 | combinational | 544,534 | 22,176 | 1,094 | 577 | 314,196,118 |
| [32b-30r-26i-Vera · 1024 B](#cpu-32) | dedicated | 1 | combinational | 544,534 | 22,178 | 1,094 | 577 | 314,196,118 |
| [32b-32r-26i-Vera · 1024 B](#cpu-33) | dedicated | 1 | combinational | 544,534 | 26,349 | 2,118 | 578 | 314,740,652 |
| [32b-28r-31i-Vera-Clara · 1024 B](#cpu-34) | shared | 1 | combinational | 545,492 | 24,070 | 1,430 | 577 | 314,748,884 |
| [32b-30r-31i-Vera-Clara · 1024 B](#cpu-35) | shared | 1 | combinational | 545,492 | 24,071 | 1,430 | 577 | 314,748,884 |
| [32b-32r-31i-Vera-Clara · 1024 B](#cpu-36) | shared | 1 | combinational | 545,492 | 28,229 | 2,454 | 578 | 315,294,376 |
| [32b-28r-31i-Vera-Lucia · 1024 B](#cpu-46) | shared | 1 | combinational | 546,733 | 23,083 | 1,199 | 577 | 315,464,941 |
| [32b-30r-31i-Vera-Lucia · 1024 B](#cpu-47) | shared | 1 | combinational | 546,733 | 23,083 | 1,199 | 577 | 315,464,941 |
| [32b-32r-31i-Vera-Lucia · 1024 B](#cpu-48) | shared | 1 | combinational | 546,733 | 27,239 | 2,223 | 578 | 316,011,674 |
| [32b-28r-25i-Valeria-Elena · 1024 B](#cpu-37) | shared | 1 | combinational | 577,382 | 22,525 | 1,127 | 577 | 333,149,414 |
| [32b-30r-25i-Valeria-Elena · 1024 B](#cpu-38) | shared | 1 | combinational | 577,382 | 22,527 | 1,127 | 577 | 333,149,414 |
| [32b-32r-25i-Valeria-Elena · 1024 B](#cpu-39) | shared | 1 | combinational | 577,382 | 26,698 | 2,151 | 578 | 333,726,796 |
| [32b-28r-27i-Vera-Elena · 1024 B](#cpu-40) | shared | 1 | combinational | 584,609 | 22,645 | 1,127 | 577 | 337,319,393 |
| [32b-30r-27i-Vera-Elena · 1024 B](#cpu-41) | shared | 1 | combinational | 584,609 | 22,647 | 1,127 | 577 | 337,319,393 |
| [32b-32r-27i-Vera-Elena · 1024 B](#cpu-42) | shared | 1 | combinational | 584,609 | 26,818 | 2,151 | 578 | 337,904,002 |
| [32b-28r-24i-Valeria · 1024 B](#cpu-25) | shared | 1 | combinational | 606,995 | 21,838 | 1,094 | 577 | 350,236,115 |
| [32b-30r-24i-Valeria · 1024 B](#cpu-26) | shared | 1 | combinational | 606,995 | 21,840 | 1,094 | 577 | 350,236,115 |
| [32b-32r-24i-Valeria · 1024 B](#cpu-27) | shared | 1 | combinational | 606,995 | 26,011 | 2,118 | 578 | 350,843,110 |
| [32b-28r-26i-Vera · 1024 B](#cpu-31) | shared | 1 | combinational | 614,222 | 21,957 | 1,094 | 577 | 354,406,094 |
| [32b-30r-26i-Vera · 1024 B](#cpu-32) | shared | 1 | combinational | 614,222 | 21,959 | 1,094 | 577 | 354,406,094 |
| [32b-32r-26i-Vera · 1024 B](#cpu-33) | shared | 1 | combinational | 614,222 | 26,130 | 2,118 | 578 | 355,020,316 |

## Timing assumptions

One tick per unspecified opcode. Device waits are charged per transfer. Bound-word transfers use the configured load and store latencies. All counts assume serial issue.

- single_cycle: `{}`
- sequential: `{"ADDM": 4, "DIVU": 32, "LW": 2, "MUL": 32, "MULH": 32, "REMU": 32, "SW": 2, "io_wait": 2}`
- slow_ram: `{"ADDM": 8, "DIVU": 32, "LW": 4, "MUL": 32, "MULH": 32, "REMU": 32, "SW": 4, "io_wait": 2}`

## Rejection reasons

Counts below refer to failed compilations or individual failed executions.

- 7,376 × `No lowering for ADD with this ISA and register budget`
- 4,608 × `Invalid bus access: SW at 0xffffff60`
- 2,096 × `No lowering for MUL with this ISA and register budget`
- 1,280 × `No lowering for DIVU with this ISA and register budget`
- 1,008 × `ADDI requires R12, exceeding budget R8`
- 1,008 × `ADDI requires R12, exceeding budget R11`
- 576 × `XOR requires R12, exceeding budget R8`
- 576 × `SW requires R22, exceeding budget R8`
- 576 × `XOR requires R12, exceeding budget R11`
- 576 × `SW requires R22, exceeding budget R11`
- 512 × `XORI requires R17, exceeding budget R16`
- 512 × `SW requires R22, exceeding budget R16`
- 512 × `SW requires R22, exceeding budget R21`
- 512 × `SW requires R25, exceeding budget R24`
- 512 × `No lowering for XOR with this ISA and register budget`
- 400 × `No lowering for SLLI with this ISA and register budget`
- 384 × `No lowering for MULH with this ISA and register budget`
- 384 × `No lowering for AND with this ISA and register budget`
- 320 × `No lowering for REMU with this ISA and register budget`
- 256 × `No lowering for OR with this ISA and register budget`
- 192 × `SLLI requires R17, exceeding budget R16`
- 144 × `LW requires R16, exceeding budget R8`
- 144 × `LW requires R16, exceeding budget R11`

<a id="work-0"></a>
### examples/power.c

[C source](../examples/power.c)

Peripheral input pairs and required output, in execution order:

```text
3 5 243
2 10 1024
7 0 1
0 5 0
2 32 0
4294967295 3 4294967295
```

<a id="work-1"></a>
### examples/operators.c

[C source](../examples/operators.c)

Peripheral input pairs and required output, in execution order:

```text
0 0 24
0 1 7
1 0 22
1 1 28
3 5 112
5 3 79
31 32 45
65535 65535 2147745794
4294967295 0 2
0 4294967295 4294901781
4294967295 4294967295 2147549185
2147483648 31 2078209208
1234567 89 3973266903
```

<a id="work-2"></a>
### examples/numeric.c

[C source](../examples/numeric.c)

Peripheral input pairs and required output, in execution order:

```text
0 0 4294934546
0 1 4294934539
1 0 4294934551
1 1 4294934541
3 5 4294934529
5 3 4294934530
31 32 4294934609
65535 65535 32818
4294967295 0 33297
0 4294967295 4294869009
4294967295 4294967295 32818
2147483648 31 4294934513
1234567 89 22150
```

<a id="work-3"></a>
### accumulator-register

[C source](../examples/accumulate.c)

Peripheral input pairs and required output, in execution order:

```text
0 0 0
7 1 7
7 10 5664
4294967295 32 3009636032
2882400001 128 4189494016
```

<a id="work-4"></a>
### accumulator-ram

[C source](../examples/accumulate.c)

Peripheral input pairs and required output, in execution order:

```text
0 0 0
7 1 7
7 10 5664
4294967295 32 3009636032
2882400001 128 4189494016
```

<a id="work-5"></a>
### stream-and-reuse

[C source](../examples/bound_words.c)

Peripheral input pairs and required output, in execution order:

```text
1 0 438973528
7 0 1316920600
4294967295 0 438973512
1 1 1167066102
7 1 1133562978
4294967295 1 1606038114
```

<a id="work-6"></a>
### eight-operands

[C source](../examples/bound_words.c)

Peripheral input pairs and required output, in execution order:

```text
7 1 672
7 10 204324
7 100 164501764
4294967295 11 52656
```

<a id="work-7"></a>
### boolean/intersection

```c
#include <stdint.h>
static uint32_t compute(uint32_t a, uint32_t b) { return (a & b); }
#ifdef EXPLICIT_PORT_IO
extern uint32_t input_word(uint32_t);
extern void output_word(uint32_t, uint32_t);
void power_ports(void) { uint32_t a=input_word(0), b=input_word(1); output_word(2,compute(a,b)); }
#else
void power_device(volatile uint32_t *p) { uint32_t a=p[0], b=p[1]; p[2]=compute(a,b); }
#endif
```

Peripheral input pairs and required output, in execution order:

```text
0 0 0
0 1 0
1 0 0
1 1 1
85 170 0
165 60 36
255 127 127
```

<a id="work-8"></a>
### boolean/union

```c
#include <stdint.h>
static uint32_t compute(uint32_t a, uint32_t b) { return (a & ~b) | (~a & b) | (a & b); }
#ifdef EXPLICIT_PORT_IO
extern uint32_t input_word(uint32_t);
extern void output_word(uint32_t, uint32_t);
void power_ports(void) { uint32_t a=input_word(0), b=input_word(1); output_word(2,compute(a,b)); }
#else
void power_device(volatile uint32_t *p) { uint32_t a=p[0], b=p[1]; p[2]=compute(a,b); }
#endif
```

Peripheral input pairs and required output, in execution order:

```text
0 0 0
0 1 1
1 0 1
1 1 1
85 170 255
165 60 189
255 127 255
```

<a id="work-9"></a>
### boolean/difference_bits

```c
#include <stdint.h>
static uint32_t compute(uint32_t a, uint32_t b) { return (a & ~b) | (~a & b); }
#ifdef EXPLICIT_PORT_IO
extern uint32_t input_word(uint32_t);
extern void output_word(uint32_t, uint32_t);
void power_ports(void) { uint32_t a=input_word(0), b=input_word(1); output_word(2,compute(a,b)); }
#else
void power_device(volatile uint32_t *p) { uint32_t a=p[0], b=p[1]; p[2]=compute(a,b); }
#endif
```

Peripheral input pairs and required output, in execution order:

```text
0 0 0
0 1 1
1 0 1
1 1 0
85 170 255
165 60 153
255 127 128
```

<a id="cpu-25"></a>
### 32b-28r-24i-Valeria · 1024 bytes · register

28 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: mmio. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MULH](instructions.md#op-mulh), 22 [DIVU](instructions.md#op-divu), 23 [REMU](instructions.md#op-remu)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-1) | 34 | 46 | 1,374 | 1,374 | 1,452 | 1,536 |
| [examples/operators.c](#listing-2) | 0 | 114 | 3,974 | 3,974 | 5,404 | 5,690 |
| [examples/numeric.c](#listing-3) | 0 | 598 | 34,865 | 34,865 | 35,649 | 36,255 |
| [accumulator-register](#listing-4) | 0 | 21 | 935 | 935 | 1,000 | 1,070 |
| [accumulator-ram](#listing-5) | 0 | 25 | 1,287 | 1,287 | 1,704 | 2,478 |
| [stream-and-reuse](#listing-6) | 0 | 61 | 21,237 | 21,237 | 22,527 | 25,035 |
| [eight-operands](#listing-7) | 0 | 79 | 2,544 | 2,544 | 2,724 | 3,036 |
| [boolean/intersection](#listing-8) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/union](#listing-9) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/difference_bits](#listing-10) | 0 | 14 | 98 | 98 | 189 | 287 |
| All programs | — | 986 | 66,510 | 66,510 | 71,027 | 75,961 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 178 instructions.

<a id="cpu-37"></a>
### 32b-28r-25i-Valeria-Elena · 1024 bytes · direct

28 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: mmio. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MULH](instructions.md#op-mulh), 22 [DIVU](instructions.md#op-divu), 23 [REMU](instructions.md#op-remu), 24 [ADDM](instructions.md#op-addm)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-1) | 34 | 46 | 1,374 | 1,374 | 1,452 | 1,536 |
| [examples/operators.c](#listing-2) | 0 | 114 | 3,974 | 3,974 | 5,404 | 5,690 |
| [examples/numeric.c](#listing-3) | 0 | 598 | 34,865 | 34,865 | 35,649 | 36,255 |
| [accumulator-register](#listing-4) | 0 | 21 | 935 | 935 | 1,000 | 1,070 |
| [accumulator-ram](#listing-11) | 0 | 23 | 945 | 1,116 | 1,533 | 2,307 |
| [stream-and-reuse](#listing-12) | 0 | 59 | 20,631 | 21,231 | 23,115 | 26,811 |
| [eight-operands](#listing-13) | 0 | 71 | 2,512 | 3,488 | 5,556 | 9,644 |
| [boolean/intersection](#listing-8) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/union](#listing-9) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/difference_bits](#listing-10) | 0 | 14 | 98 | 98 | 189 | 287 |
| All programs | — | 974 | 65,530 | 67,277 | 74,276 | 84,174 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 178 instructions.

<a id="cpu-43"></a>
### 32b-28r-29i-Valeria-Lucia · 1024 bytes · address

28 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: mmio. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MULH](instructions.md#op-mulh), 22 [DIVU](instructions.md#op-divu), 23 [REMU](instructions.md#op-remu), 24 [MBIND](instructions.md#op-mbind), 25 [MGET](instructions.md#op-mget), 26 [MPUT](instructions.md#op-mput), 27 [MADD](instructions.md#op-madd), 28 [MFLUSH](instructions.md#op-mflush)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-1) | 34 | 46 | 1,374 | 1,374 | 1,452 | 1,536 |
| [examples/operators.c](#listing-2) | 0 | 114 | 3,974 | 3,974 | 5,404 | 5,690 |
| [examples/numeric.c](#listing-3) | 0 | 598 | 34,865 | 34,865 | 35,649 | 36,255 |
| [accumulator-register](#listing-4) | 0 | 21 | 935 | 935 | 1,000 | 1,070 |
| [accumulator-ram](#listing-5) | 0 | 25 | 1,287 | 1,287 | 1,704 | 2,478 |
| [stream-and-reuse](#listing-14) | 0 | 60 | 20,934 | 21,534 | 23,418 | 27,114 |
| [eight-operands](#listing-15) | 0 | 78 | 2,540 | 3,516 | 5,584 | 9,672 |
| [boolean/intersection](#listing-8) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/union](#listing-9) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/difference_bits](#listing-10) | 0 | 14 | 98 | 98 | 189 | 287 |
| All programs | — | 984 | 66,203 | 67,779 | 74,778 | 84,676 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 178 instructions.

<a id="cpu-28"></a>
### 32b-28r-29i-Valeria-Clara · 1024 bytes · retained

28 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: mmio. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MULH](instructions.md#op-mulh), 22 [DIVU](instructions.md#op-divu), 23 [REMU](instructions.md#op-remu), 24 [MBIND](instructions.md#op-mbind), 25 [MGET](instructions.md#op-mget), 26 [MPUT](instructions.md#op-mput), 27 [MADD](instructions.md#op-madd), 28 [MFLUSH](instructions.md#op-mflush)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-1) | 34 | 46 | 1,374 | 1,374 | 1,452 | 1,536 |
| [examples/operators.c](#listing-2) | 0 | 114 | 3,974 | 3,974 | 5,404 | 5,690 |
| [examples/numeric.c](#listing-3) | 0 | 598 | 34,865 | 34,865 | 35,649 | 36,255 |
| [accumulator-register](#listing-4) | 0 | 21 | 935 | 935 | 1,000 | 1,070 |
| [accumulator-ram](#listing-5) | 0 | 25 | 1,287 | 1,287 | 1,704 | 2,478 |
| [stream-and-reuse](#listing-16) | 0 | 61 | 21,237 | 21,237 | 22,527 | 25,035 |
| [eight-operands](#listing-17) | 0 | 86 | 2,572 | 2,572 | 2,752 | 3,064 |
| [boolean/intersection](#listing-8) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/union](#listing-9) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/difference_bits](#listing-10) | 0 | 14 | 98 | 98 | 189 | 287 |
| All programs | — | 993 | 66,538 | 66,538 | 71,055 | 75,989 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 178 instructions.

<a id="cpu-31"></a>
### 32b-28r-26i-Vera · 1024 bytes · register

28 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: ports. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MULH](instructions.md#op-mulh), 22 [DIVU](instructions.md#op-divu), 23 [REMU](instructions.md#op-remu), 24 [IN](instructions.md#op-in), 25 [OUT](instructions.md#op-out)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-18) | 34 | 52 | 1,410 | 1,410 | 1,470 | 1,518 |
| [examples/operators.c](#listing-19) | 0 | 120 | 4,052 | 4,052 | 5,443 | 5,651 |
| [examples/numeric.c](#listing-20) | 0 | 604 | 34,943 | 34,943 | 35,688 | 36,216 |
| [accumulator-register](#listing-21) | 0 | 27 | 965 | 965 | 1,015 | 1,055 |
| [accumulator-ram](#listing-22) | 0 | 31 | 1,317 | 1,317 | 1,719 | 2,463 |
| [stream-and-reuse](#listing-23) | 0 | 67 | 21,273 | 21,273 | 22,545 | 25,017 |
| [eight-operands](#listing-24) | 0 | 85 | 2,568 | 2,568 | 2,736 | 3,024 |
| [boolean/intersection](#listing-25) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/union](#listing-26) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/difference_bits](#listing-27) | 0 | 20 | 140 | 140 | 210 | 266 |
| All programs | — | 1,046 | 66,948 | 66,948 | 71,246 | 75,742 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 184 instructions.

<a id="cpu-40"></a>
### 32b-28r-27i-Vera-Elena · 1024 bytes · direct

28 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: ports. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MULH](instructions.md#op-mulh), 22 [DIVU](instructions.md#op-divu), 23 [REMU](instructions.md#op-remu), 24 [IN](instructions.md#op-in), 25 [OUT](instructions.md#op-out), 26 [ADDM](instructions.md#op-addm)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-18) | 34 | 52 | 1,410 | 1,410 | 1,470 | 1,518 |
| [examples/operators.c](#listing-19) | 0 | 120 | 4,052 | 4,052 | 5,443 | 5,651 |
| [examples/numeric.c](#listing-20) | 0 | 604 | 34,943 | 34,943 | 35,688 | 36,216 |
| [accumulator-register](#listing-21) | 0 | 27 | 965 | 965 | 1,015 | 1,055 |
| [accumulator-ram](#listing-28) | 0 | 29 | 975 | 1,146 | 1,548 | 2,292 |
| [stream-and-reuse](#listing-29) | 0 | 65 | 20,667 | 21,267 | 23,133 | 26,793 |
| [eight-operands](#listing-30) | 0 | 77 | 2,536 | 3,512 | 5,568 | 9,632 |
| [boolean/intersection](#listing-25) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/union](#listing-26) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/difference_bits](#listing-27) | 0 | 20 | 140 | 140 | 210 | 266 |
| All programs | — | 1,034 | 65,968 | 67,715 | 74,495 | 83,955 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 184 instructions.

<a id="cpu-46"></a>
### 32b-28r-31i-Vera-Lucia · 1024 bytes · address

28 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: ports. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MULH](instructions.md#op-mulh), 22 [DIVU](instructions.md#op-divu), 23 [REMU](instructions.md#op-remu), 24 [IN](instructions.md#op-in), 25 [OUT](instructions.md#op-out), 26 [MBIND](instructions.md#op-mbind), 27 [MGET](instructions.md#op-mget), 28 [MPUT](instructions.md#op-mput), 29 [MADD](instructions.md#op-madd), 30 [MFLUSH](instructions.md#op-mflush)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-18) | 34 | 52 | 1,410 | 1,410 | 1,470 | 1,518 |
| [examples/operators.c](#listing-19) | 0 | 120 | 4,052 | 4,052 | 5,443 | 5,651 |
| [examples/numeric.c](#listing-20) | 0 | 604 | 34,943 | 34,943 | 35,688 | 36,216 |
| [accumulator-register](#listing-21) | 0 | 27 | 965 | 965 | 1,015 | 1,055 |
| [accumulator-ram](#listing-22) | 0 | 31 | 1,317 | 1,317 | 1,719 | 2,463 |
| [stream-and-reuse](#listing-31) | 0 | 66 | 20,970 | 21,570 | 23,436 | 27,096 |
| [eight-operands](#listing-32) | 0 | 84 | 2,564 | 3,540 | 5,596 | 9,660 |
| [boolean/intersection](#listing-25) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/union](#listing-26) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/difference_bits](#listing-27) | 0 | 20 | 140 | 140 | 210 | 266 |
| All programs | — | 1,044 | 66,641 | 68,217 | 74,997 | 84,457 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 184 instructions.

<a id="cpu-34"></a>
### 32b-28r-31i-Vera-Clara · 1024 bytes · retained

28 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: ports. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MULH](instructions.md#op-mulh), 22 [DIVU](instructions.md#op-divu), 23 [REMU](instructions.md#op-remu), 24 [IN](instructions.md#op-in), 25 [OUT](instructions.md#op-out), 26 [MBIND](instructions.md#op-mbind), 27 [MGET](instructions.md#op-mget), 28 [MPUT](instructions.md#op-mput), 29 [MADD](instructions.md#op-madd), 30 [MFLUSH](instructions.md#op-mflush)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-18) | 34 | 52 | 1,410 | 1,410 | 1,470 | 1,518 |
| [examples/operators.c](#listing-19) | 0 | 120 | 4,052 | 4,052 | 5,443 | 5,651 |
| [examples/numeric.c](#listing-20) | 0 | 604 | 34,943 | 34,943 | 35,688 | 36,216 |
| [accumulator-register](#listing-21) | 0 | 27 | 965 | 965 | 1,015 | 1,055 |
| [accumulator-ram](#listing-22) | 0 | 31 | 1,317 | 1,317 | 1,719 | 2,463 |
| [stream-and-reuse](#listing-33) | 0 | 67 | 21,273 | 21,273 | 22,545 | 25,017 |
| [eight-operands](#listing-34) | 0 | 92 | 2,596 | 2,596 | 2,764 | 3,052 |
| [boolean/intersection](#listing-25) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/union](#listing-26) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/difference_bits](#listing-27) | 0 | 20 | 140 | 140 | 210 | 266 |
| All programs | — | 1,053 | 66,976 | 66,976 | 71,274 | 75,770 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 184 instructions.

<a id="cpu-26"></a>
### 32b-30r-24i-Valeria · 1024 bytes · register

30 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: mmio. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MULH](instructions.md#op-mulh), 22 [DIVU](instructions.md#op-divu), 23 [REMU](instructions.md#op-remu)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-1) | 34 | 46 | 1,374 | 1,374 | 1,452 | 1,536 |
| [examples/operators.c](#listing-2) | 0 | 114 | 3,974 | 3,974 | 5,404 | 5,690 |
| [examples/numeric.c](#listing-3) | 0 | 598 | 34,865 | 34,865 | 35,649 | 36,255 |
| [accumulator-register](#listing-4) | 0 | 21 | 935 | 935 | 1,000 | 1,070 |
| [accumulator-ram](#listing-5) | 0 | 25 | 1,287 | 1,287 | 1,704 | 2,478 |
| [stream-and-reuse](#listing-6) | 0 | 61 | 21,237 | 21,237 | 22,527 | 25,035 |
| [eight-operands](#listing-7) | 0 | 79 | 2,544 | 2,544 | 2,724 | 3,036 |
| [boolean/intersection](#listing-8) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/union](#listing-9) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/difference_bits](#listing-10) | 0 | 14 | 98 | 98 | 189 | 287 |
| All programs | — | 986 | 66,510 | 66,510 | 71,027 | 75,961 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 178 instructions.

<a id="cpu-38"></a>
### 32b-30r-25i-Valeria-Elena · 1024 bytes · direct

30 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: mmio. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MULH](instructions.md#op-mulh), 22 [DIVU](instructions.md#op-divu), 23 [REMU](instructions.md#op-remu), 24 [ADDM](instructions.md#op-addm)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-1) | 34 | 46 | 1,374 | 1,374 | 1,452 | 1,536 |
| [examples/operators.c](#listing-2) | 0 | 114 | 3,974 | 3,974 | 5,404 | 5,690 |
| [examples/numeric.c](#listing-3) | 0 | 598 | 34,865 | 34,865 | 35,649 | 36,255 |
| [accumulator-register](#listing-4) | 0 | 21 | 935 | 935 | 1,000 | 1,070 |
| [accumulator-ram](#listing-11) | 0 | 23 | 945 | 1,116 | 1,533 | 2,307 |
| [stream-and-reuse](#listing-12) | 0 | 59 | 20,631 | 21,231 | 23,115 | 26,811 |
| [eight-operands](#listing-13) | 0 | 71 | 2,512 | 3,488 | 5,556 | 9,644 |
| [boolean/intersection](#listing-8) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/union](#listing-9) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/difference_bits](#listing-10) | 0 | 14 | 98 | 98 | 189 | 287 |
| All programs | — | 974 | 65,530 | 67,277 | 74,276 | 84,174 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 178 instructions.

<a id="cpu-44"></a>
### 32b-30r-29i-Valeria-Lucia · 1024 bytes · address

30 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: mmio. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MULH](instructions.md#op-mulh), 22 [DIVU](instructions.md#op-divu), 23 [REMU](instructions.md#op-remu), 24 [MBIND](instructions.md#op-mbind), 25 [MGET](instructions.md#op-mget), 26 [MPUT](instructions.md#op-mput), 27 [MADD](instructions.md#op-madd), 28 [MFLUSH](instructions.md#op-mflush)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-1) | 34 | 46 | 1,374 | 1,374 | 1,452 | 1,536 |
| [examples/operators.c](#listing-2) | 0 | 114 | 3,974 | 3,974 | 5,404 | 5,690 |
| [examples/numeric.c](#listing-3) | 0 | 598 | 34,865 | 34,865 | 35,649 | 36,255 |
| [accumulator-register](#listing-4) | 0 | 21 | 935 | 935 | 1,000 | 1,070 |
| [accumulator-ram](#listing-5) | 0 | 25 | 1,287 | 1,287 | 1,704 | 2,478 |
| [stream-and-reuse](#listing-14) | 0 | 60 | 20,934 | 21,534 | 23,418 | 27,114 |
| [eight-operands](#listing-15) | 0 | 78 | 2,540 | 3,516 | 5,584 | 9,672 |
| [boolean/intersection](#listing-8) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/union](#listing-9) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/difference_bits](#listing-10) | 0 | 14 | 98 | 98 | 189 | 287 |
| All programs | — | 984 | 66,203 | 67,779 | 74,778 | 84,676 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 178 instructions.

<a id="cpu-29"></a>
### 32b-30r-29i-Valeria-Clara · 1024 bytes · retained

30 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: mmio. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MULH](instructions.md#op-mulh), 22 [DIVU](instructions.md#op-divu), 23 [REMU](instructions.md#op-remu), 24 [MBIND](instructions.md#op-mbind), 25 [MGET](instructions.md#op-mget), 26 [MPUT](instructions.md#op-mput), 27 [MADD](instructions.md#op-madd), 28 [MFLUSH](instructions.md#op-mflush)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-1) | 34 | 46 | 1,374 | 1,374 | 1,452 | 1,536 |
| [examples/operators.c](#listing-2) | 0 | 114 | 3,974 | 3,974 | 5,404 | 5,690 |
| [examples/numeric.c](#listing-3) | 0 | 598 | 34,865 | 34,865 | 35,649 | 36,255 |
| [accumulator-register](#listing-4) | 0 | 21 | 935 | 935 | 1,000 | 1,070 |
| [accumulator-ram](#listing-5) | 0 | 25 | 1,287 | 1,287 | 1,704 | 2,478 |
| [stream-and-reuse](#listing-16) | 0 | 61 | 21,237 | 21,237 | 22,527 | 25,035 |
| [eight-operands](#listing-17) | 0 | 86 | 2,572 | 2,572 | 2,752 | 3,064 |
| [boolean/intersection](#listing-8) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/union](#listing-9) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/difference_bits](#listing-10) | 0 | 14 | 98 | 98 | 189 | 287 |
| All programs | — | 993 | 66,538 | 66,538 | 71,055 | 75,989 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 178 instructions.

<a id="cpu-32"></a>
### 32b-30r-26i-Vera · 1024 bytes · register

30 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: ports. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MULH](instructions.md#op-mulh), 22 [DIVU](instructions.md#op-divu), 23 [REMU](instructions.md#op-remu), 24 [IN](instructions.md#op-in), 25 [OUT](instructions.md#op-out)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-18) | 34 | 52 | 1,410 | 1,410 | 1,470 | 1,518 |
| [examples/operators.c](#listing-19) | 0 | 120 | 4,052 | 4,052 | 5,443 | 5,651 |
| [examples/numeric.c](#listing-20) | 0 | 604 | 34,943 | 34,943 | 35,688 | 36,216 |
| [accumulator-register](#listing-21) | 0 | 27 | 965 | 965 | 1,015 | 1,055 |
| [accumulator-ram](#listing-22) | 0 | 31 | 1,317 | 1,317 | 1,719 | 2,463 |
| [stream-and-reuse](#listing-23) | 0 | 67 | 21,273 | 21,273 | 22,545 | 25,017 |
| [eight-operands](#listing-24) | 0 | 85 | 2,568 | 2,568 | 2,736 | 3,024 |
| [boolean/intersection](#listing-25) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/union](#listing-26) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/difference_bits](#listing-27) | 0 | 20 | 140 | 140 | 210 | 266 |
| All programs | — | 1,046 | 66,948 | 66,948 | 71,246 | 75,742 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 184 instructions.

<a id="cpu-41"></a>
### 32b-30r-27i-Vera-Elena · 1024 bytes · direct

30 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: ports. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MULH](instructions.md#op-mulh), 22 [DIVU](instructions.md#op-divu), 23 [REMU](instructions.md#op-remu), 24 [IN](instructions.md#op-in), 25 [OUT](instructions.md#op-out), 26 [ADDM](instructions.md#op-addm)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-18) | 34 | 52 | 1,410 | 1,410 | 1,470 | 1,518 |
| [examples/operators.c](#listing-19) | 0 | 120 | 4,052 | 4,052 | 5,443 | 5,651 |
| [examples/numeric.c](#listing-20) | 0 | 604 | 34,943 | 34,943 | 35,688 | 36,216 |
| [accumulator-register](#listing-21) | 0 | 27 | 965 | 965 | 1,015 | 1,055 |
| [accumulator-ram](#listing-28) | 0 | 29 | 975 | 1,146 | 1,548 | 2,292 |
| [stream-and-reuse](#listing-29) | 0 | 65 | 20,667 | 21,267 | 23,133 | 26,793 |
| [eight-operands](#listing-30) | 0 | 77 | 2,536 | 3,512 | 5,568 | 9,632 |
| [boolean/intersection](#listing-25) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/union](#listing-26) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/difference_bits](#listing-27) | 0 | 20 | 140 | 140 | 210 | 266 |
| All programs | — | 1,034 | 65,968 | 67,715 | 74,495 | 83,955 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 184 instructions.

<a id="cpu-47"></a>
### 32b-30r-31i-Vera-Lucia · 1024 bytes · address

30 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: ports. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MULH](instructions.md#op-mulh), 22 [DIVU](instructions.md#op-divu), 23 [REMU](instructions.md#op-remu), 24 [IN](instructions.md#op-in), 25 [OUT](instructions.md#op-out), 26 [MBIND](instructions.md#op-mbind), 27 [MGET](instructions.md#op-mget), 28 [MPUT](instructions.md#op-mput), 29 [MADD](instructions.md#op-madd), 30 [MFLUSH](instructions.md#op-mflush)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-18) | 34 | 52 | 1,410 | 1,410 | 1,470 | 1,518 |
| [examples/operators.c](#listing-19) | 0 | 120 | 4,052 | 4,052 | 5,443 | 5,651 |
| [examples/numeric.c](#listing-20) | 0 | 604 | 34,943 | 34,943 | 35,688 | 36,216 |
| [accumulator-register](#listing-21) | 0 | 27 | 965 | 965 | 1,015 | 1,055 |
| [accumulator-ram](#listing-22) | 0 | 31 | 1,317 | 1,317 | 1,719 | 2,463 |
| [stream-and-reuse](#listing-31) | 0 | 66 | 20,970 | 21,570 | 23,436 | 27,096 |
| [eight-operands](#listing-32) | 0 | 84 | 2,564 | 3,540 | 5,596 | 9,660 |
| [boolean/intersection](#listing-25) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/union](#listing-26) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/difference_bits](#listing-27) | 0 | 20 | 140 | 140 | 210 | 266 |
| All programs | — | 1,044 | 66,641 | 68,217 | 74,997 | 84,457 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 184 instructions.

<a id="cpu-35"></a>
### 32b-30r-31i-Vera-Clara · 1024 bytes · retained

30 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: ports. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MULH](instructions.md#op-mulh), 22 [DIVU](instructions.md#op-divu), 23 [REMU](instructions.md#op-remu), 24 [IN](instructions.md#op-in), 25 [OUT](instructions.md#op-out), 26 [MBIND](instructions.md#op-mbind), 27 [MGET](instructions.md#op-mget), 28 [MPUT](instructions.md#op-mput), 29 [MADD](instructions.md#op-madd), 30 [MFLUSH](instructions.md#op-mflush)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-18) | 34 | 52 | 1,410 | 1,410 | 1,470 | 1,518 |
| [examples/operators.c](#listing-19) | 0 | 120 | 4,052 | 4,052 | 5,443 | 5,651 |
| [examples/numeric.c](#listing-20) | 0 | 604 | 34,943 | 34,943 | 35,688 | 36,216 |
| [accumulator-register](#listing-21) | 0 | 27 | 965 | 965 | 1,015 | 1,055 |
| [accumulator-ram](#listing-22) | 0 | 31 | 1,317 | 1,317 | 1,719 | 2,463 |
| [stream-and-reuse](#listing-33) | 0 | 67 | 21,273 | 21,273 | 22,545 | 25,017 |
| [eight-operands](#listing-34) | 0 | 92 | 2,596 | 2,596 | 2,764 | 3,052 |
| [boolean/intersection](#listing-25) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/union](#listing-26) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/difference_bits](#listing-27) | 0 | 20 | 140 | 140 | 210 | 266 |
| All programs | — | 1,053 | 66,976 | 66,976 | 71,274 | 75,770 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 184 instructions.

<a id="cpu-27"></a>
### 32b-32r-24i-Valeria · 1024 bytes · register

32 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: mmio. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MULH](instructions.md#op-mulh), 22 [DIVU](instructions.md#op-divu), 23 [REMU](instructions.md#op-remu)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-1) | 34 | 46 | 1,374 | 1,374 | 1,452 | 1,536 |
| [examples/operators.c](#listing-2) | 0 | 114 | 3,974 | 3,974 | 5,404 | 5,690 |
| [examples/numeric.c](#listing-3) | 0 | 598 | 34,865 | 34,865 | 35,649 | 36,255 |
| [accumulator-register](#listing-4) | 0 | 21 | 935 | 935 | 1,000 | 1,070 |
| [accumulator-ram](#listing-5) | 0 | 25 | 1,287 | 1,287 | 1,704 | 2,478 |
| [stream-and-reuse](#listing-6) | 0 | 61 | 21,237 | 21,237 | 22,527 | 25,035 |
| [eight-operands](#listing-7) | 0 | 79 | 2,544 | 2,544 | 2,724 | 3,036 |
| [boolean/intersection](#listing-8) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/union](#listing-9) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/difference_bits](#listing-10) | 0 | 14 | 98 | 98 | 189 | 287 |
| All programs | — | 986 | 66,510 | 66,510 | 71,027 | 75,961 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 178 instructions.

<a id="cpu-39"></a>
### 32b-32r-25i-Valeria-Elena · 1024 bytes · direct

32 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: mmio. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MULH](instructions.md#op-mulh), 22 [DIVU](instructions.md#op-divu), 23 [REMU](instructions.md#op-remu), 24 [ADDM](instructions.md#op-addm)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-1) | 34 | 46 | 1,374 | 1,374 | 1,452 | 1,536 |
| [examples/operators.c](#listing-2) | 0 | 114 | 3,974 | 3,974 | 5,404 | 5,690 |
| [examples/numeric.c](#listing-3) | 0 | 598 | 34,865 | 34,865 | 35,649 | 36,255 |
| [accumulator-register](#listing-4) | 0 | 21 | 935 | 935 | 1,000 | 1,070 |
| [accumulator-ram](#listing-11) | 0 | 23 | 945 | 1,116 | 1,533 | 2,307 |
| [stream-and-reuse](#listing-12) | 0 | 59 | 20,631 | 21,231 | 23,115 | 26,811 |
| [eight-operands](#listing-13) | 0 | 71 | 2,512 | 3,488 | 5,556 | 9,644 |
| [boolean/intersection](#listing-8) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/union](#listing-9) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/difference_bits](#listing-10) | 0 | 14 | 98 | 98 | 189 | 287 |
| All programs | — | 974 | 65,530 | 67,277 | 74,276 | 84,174 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 178 instructions.

<a id="cpu-45"></a>
### 32b-32r-29i-Valeria-Lucia · 1024 bytes · address

32 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: mmio. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MULH](instructions.md#op-mulh), 22 [DIVU](instructions.md#op-divu), 23 [REMU](instructions.md#op-remu), 24 [MBIND](instructions.md#op-mbind), 25 [MGET](instructions.md#op-mget), 26 [MPUT](instructions.md#op-mput), 27 [MADD](instructions.md#op-madd), 28 [MFLUSH](instructions.md#op-mflush)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-1) | 34 | 46 | 1,374 | 1,374 | 1,452 | 1,536 |
| [examples/operators.c](#listing-2) | 0 | 114 | 3,974 | 3,974 | 5,404 | 5,690 |
| [examples/numeric.c](#listing-3) | 0 | 598 | 34,865 | 34,865 | 35,649 | 36,255 |
| [accumulator-register](#listing-4) | 0 | 21 | 935 | 935 | 1,000 | 1,070 |
| [accumulator-ram](#listing-5) | 0 | 25 | 1,287 | 1,287 | 1,704 | 2,478 |
| [stream-and-reuse](#listing-14) | 0 | 60 | 20,934 | 21,534 | 23,418 | 27,114 |
| [eight-operands](#listing-15) | 0 | 78 | 2,540 | 3,516 | 5,584 | 9,672 |
| [boolean/intersection](#listing-8) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/union](#listing-9) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/difference_bits](#listing-10) | 0 | 14 | 98 | 98 | 189 | 287 |
| All programs | — | 984 | 66,203 | 67,779 | 74,778 | 84,676 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 178 instructions.

<a id="cpu-30"></a>
### 32b-32r-29i-Valeria-Clara · 1024 bytes · retained

32 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: mmio. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MULH](instructions.md#op-mulh), 22 [DIVU](instructions.md#op-divu), 23 [REMU](instructions.md#op-remu), 24 [MBIND](instructions.md#op-mbind), 25 [MGET](instructions.md#op-mget), 26 [MPUT](instructions.md#op-mput), 27 [MADD](instructions.md#op-madd), 28 [MFLUSH](instructions.md#op-mflush)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-1) | 34 | 46 | 1,374 | 1,374 | 1,452 | 1,536 |
| [examples/operators.c](#listing-2) | 0 | 114 | 3,974 | 3,974 | 5,404 | 5,690 |
| [examples/numeric.c](#listing-3) | 0 | 598 | 34,865 | 34,865 | 35,649 | 36,255 |
| [accumulator-register](#listing-4) | 0 | 21 | 935 | 935 | 1,000 | 1,070 |
| [accumulator-ram](#listing-5) | 0 | 25 | 1,287 | 1,287 | 1,704 | 2,478 |
| [stream-and-reuse](#listing-16) | 0 | 61 | 21,237 | 21,237 | 22,527 | 25,035 |
| [eight-operands](#listing-17) | 0 | 86 | 2,572 | 2,572 | 2,752 | 3,064 |
| [boolean/intersection](#listing-8) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/union](#listing-9) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/difference_bits](#listing-10) | 0 | 14 | 98 | 98 | 189 | 287 |
| All programs | — | 993 | 66,538 | 66,538 | 71,055 | 75,989 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 178 instructions.

<a id="cpu-33"></a>
### 32b-32r-26i-Vera · 1024 bytes · register

32 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: ports. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MULH](instructions.md#op-mulh), 22 [DIVU](instructions.md#op-divu), 23 [REMU](instructions.md#op-remu), 24 [IN](instructions.md#op-in), 25 [OUT](instructions.md#op-out)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-18) | 34 | 52 | 1,410 | 1,410 | 1,470 | 1,518 |
| [examples/operators.c](#listing-19) | 0 | 120 | 4,052 | 4,052 | 5,443 | 5,651 |
| [examples/numeric.c](#listing-20) | 0 | 604 | 34,943 | 34,943 | 35,688 | 36,216 |
| [accumulator-register](#listing-21) | 0 | 27 | 965 | 965 | 1,015 | 1,055 |
| [accumulator-ram](#listing-22) | 0 | 31 | 1,317 | 1,317 | 1,719 | 2,463 |
| [stream-and-reuse](#listing-23) | 0 | 67 | 21,273 | 21,273 | 22,545 | 25,017 |
| [eight-operands](#listing-24) | 0 | 85 | 2,568 | 2,568 | 2,736 | 3,024 |
| [boolean/intersection](#listing-25) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/union](#listing-26) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/difference_bits](#listing-27) | 0 | 20 | 140 | 140 | 210 | 266 |
| All programs | — | 1,046 | 66,948 | 66,948 | 71,246 | 75,742 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 184 instructions.

<a id="cpu-42"></a>
### 32b-32r-27i-Vera-Elena · 1024 bytes · direct

32 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: ports. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MULH](instructions.md#op-mulh), 22 [DIVU](instructions.md#op-divu), 23 [REMU](instructions.md#op-remu), 24 [IN](instructions.md#op-in), 25 [OUT](instructions.md#op-out), 26 [ADDM](instructions.md#op-addm)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-18) | 34 | 52 | 1,410 | 1,410 | 1,470 | 1,518 |
| [examples/operators.c](#listing-19) | 0 | 120 | 4,052 | 4,052 | 5,443 | 5,651 |
| [examples/numeric.c](#listing-20) | 0 | 604 | 34,943 | 34,943 | 35,688 | 36,216 |
| [accumulator-register](#listing-21) | 0 | 27 | 965 | 965 | 1,015 | 1,055 |
| [accumulator-ram](#listing-28) | 0 | 29 | 975 | 1,146 | 1,548 | 2,292 |
| [stream-and-reuse](#listing-29) | 0 | 65 | 20,667 | 21,267 | 23,133 | 26,793 |
| [eight-operands](#listing-30) | 0 | 77 | 2,536 | 3,512 | 5,568 | 9,632 |
| [boolean/intersection](#listing-25) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/union](#listing-26) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/difference_bits](#listing-27) | 0 | 20 | 140 | 140 | 210 | 266 |
| All programs | — | 1,034 | 65,968 | 67,715 | 74,495 | 83,955 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 184 instructions.

<a id="cpu-48"></a>
### 32b-32r-31i-Vera-Lucia · 1024 bytes · address

32 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: ports. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MULH](instructions.md#op-mulh), 22 [DIVU](instructions.md#op-divu), 23 [REMU](instructions.md#op-remu), 24 [IN](instructions.md#op-in), 25 [OUT](instructions.md#op-out), 26 [MBIND](instructions.md#op-mbind), 27 [MGET](instructions.md#op-mget), 28 [MPUT](instructions.md#op-mput), 29 [MADD](instructions.md#op-madd), 30 [MFLUSH](instructions.md#op-mflush)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-18) | 34 | 52 | 1,410 | 1,410 | 1,470 | 1,518 |
| [examples/operators.c](#listing-19) | 0 | 120 | 4,052 | 4,052 | 5,443 | 5,651 |
| [examples/numeric.c](#listing-20) | 0 | 604 | 34,943 | 34,943 | 35,688 | 36,216 |
| [accumulator-register](#listing-21) | 0 | 27 | 965 | 965 | 1,015 | 1,055 |
| [accumulator-ram](#listing-22) | 0 | 31 | 1,317 | 1,317 | 1,719 | 2,463 |
| [stream-and-reuse](#listing-31) | 0 | 66 | 20,970 | 21,570 | 23,436 | 27,096 |
| [eight-operands](#listing-32) | 0 | 84 | 2,564 | 3,540 | 5,596 | 9,660 |
| [boolean/intersection](#listing-25) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/union](#listing-26) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/difference_bits](#listing-27) | 0 | 20 | 140 | 140 | 210 | 266 |
| All programs | — | 1,044 | 66,641 | 68,217 | 74,997 | 84,457 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 184 instructions.

<a id="cpu-36"></a>
### 32b-32r-31i-Vera-Clara · 1024 bytes · retained

32 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: ports. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MULH](instructions.md#op-mulh), 22 [DIVU](instructions.md#op-divu), 23 [REMU](instructions.md#op-remu), 24 [IN](instructions.md#op-in), 25 [OUT](instructions.md#op-out), 26 [MBIND](instructions.md#op-mbind), 27 [MGET](instructions.md#op-mget), 28 [MPUT](instructions.md#op-mput), 29 [MADD](instructions.md#op-madd), 30 [MFLUSH](instructions.md#op-mflush)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-18) | 34 | 52 | 1,410 | 1,410 | 1,470 | 1,518 |
| [examples/operators.c](#listing-19) | 0 | 120 | 4,052 | 4,052 | 5,443 | 5,651 |
| [examples/numeric.c](#listing-20) | 0 | 604 | 34,943 | 34,943 | 35,688 | 36,216 |
| [accumulator-register](#listing-21) | 0 | 27 | 965 | 965 | 1,015 | 1,055 |
| [accumulator-ram](#listing-22) | 0 | 31 | 1,317 | 1,317 | 1,719 | 2,463 |
| [stream-and-reuse](#listing-33) | 0 | 67 | 21,273 | 21,273 | 22,545 | 25,017 |
| [eight-operands](#listing-34) | 0 | 92 | 2,596 | 2,596 | 2,764 | 3,052 |
| [boolean/intersection](#listing-25) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/union](#listing-26) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/difference_bits](#listing-27) | 0 | 20 | 140 | 140 | 210 | 266 |
| All programs | — | 1,053 | 66,976 | 66,976 | 71,274 | 75,770 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 184 instructions.

<a id="cpu-1"></a>
### 32b-28r-25i-Virginia · 1024 bytes · register

28 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: mmio. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MUL](instructions.md#op-mul), 22 [MULH](instructions.md#op-mulh), 23 [DIVU](instructions.md#op-divu), 24 [REMU](instructions.md#op-remu)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-35) | 16 | 28 | 244 | 244 | 1,438 | 1,522 |
| [examples/operators.c](#listing-36) | 0 | 87 | 1,089 | 1,089 | 3,728 | 4,014 |
| [examples/numeric.c](#listing-37) | 0 | 580 | 33,755 | 33,755 | 35,345 | 35,951 |
| [accumulator-register](#listing-4) | 0 | 21 | 935 | 935 | 1,000 | 1,070 |
| [accumulator-ram](#listing-5) | 0 | 25 | 1,287 | 1,287 | 1,704 | 2,478 |
| [stream-and-reuse](#listing-38) | 0 | 52 | 8,910 | 8,910 | 19,593 | 22,101 |
| [eight-operands](#listing-39) | 0 | 70 | 1,892 | 1,892 | 3,064 | 3,376 |
| [boolean/intersection](#listing-8) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/union](#listing-9) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/difference_bits](#listing-10) | 0 | 14 | 98 | 98 | 189 | 287 |
| All programs | — | 905 | 48,406 | 48,406 | 66,439 | 71,373 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 40 instructions.

<a id="cpu-13"></a>
### 32b-28r-26i-Virginia-Elena · 1024 bytes · direct

28 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: mmio. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MUL](instructions.md#op-mul), 22 [MULH](instructions.md#op-mulh), 23 [DIVU](instructions.md#op-divu), 24 [REMU](instructions.md#op-remu), 25 [ADDM](instructions.md#op-addm)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-35) | 16 | 28 | 244 | 244 | 1,438 | 1,522 |
| [examples/operators.c](#listing-36) | 0 | 87 | 1,089 | 1,089 | 3,728 | 4,014 |
| [examples/numeric.c](#listing-37) | 0 | 580 | 33,755 | 33,755 | 35,345 | 35,951 |
| [accumulator-register](#listing-4) | 0 | 21 | 935 | 935 | 1,000 | 1,070 |
| [accumulator-ram](#listing-40) | 0 | 23 | 945 | 1,116 | 1,533 | 2,307 |
| [stream-and-reuse](#listing-41) | 0 | 50 | 8,304 | 8,904 | 20,181 | 23,877 |
| [eight-operands](#listing-42) | 0 | 62 | 1,860 | 2,836 | 5,896 | 9,984 |
| [boolean/intersection](#listing-8) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/union](#listing-9) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/difference_bits](#listing-10) | 0 | 14 | 98 | 98 | 189 | 287 |
| All programs | — | 893 | 47,426 | 49,173 | 69,688 | 79,586 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 40 instructions.

<a id="cpu-19"></a>
### 32b-28r-30i-Virginia-Lucia · 1024 bytes · address

28 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: mmio. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MUL](instructions.md#op-mul), 22 [MULH](instructions.md#op-mulh), 23 [DIVU](instructions.md#op-divu), 24 [REMU](instructions.md#op-remu), 25 [MBIND](instructions.md#op-mbind), 26 [MGET](instructions.md#op-mget), 27 [MPUT](instructions.md#op-mput), 28 [MADD](instructions.md#op-madd), 29 [MFLUSH](instructions.md#op-mflush)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-35) | 16 | 28 | 244 | 244 | 1,438 | 1,522 |
| [examples/operators.c](#listing-36) | 0 | 87 | 1,089 | 1,089 | 3,728 | 4,014 |
| [examples/numeric.c](#listing-37) | 0 | 580 | 33,755 | 33,755 | 35,345 | 35,951 |
| [accumulator-register](#listing-4) | 0 | 21 | 935 | 935 | 1,000 | 1,070 |
| [accumulator-ram](#listing-5) | 0 | 25 | 1,287 | 1,287 | 1,704 | 2,478 |
| [stream-and-reuse](#listing-43) | 0 | 51 | 8,607 | 9,207 | 20,484 | 24,180 |
| [eight-operands](#listing-44) | 0 | 69 | 1,888 | 2,864 | 5,924 | 10,012 |
| [boolean/intersection](#listing-8) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/union](#listing-9) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/difference_bits](#listing-10) | 0 | 14 | 98 | 98 | 189 | 287 |
| All programs | — | 903 | 48,099 | 49,675 | 70,190 | 80,088 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 40 instructions.

<a id="cpu-4"></a>
### 32b-28r-30i-Virginia-Clara · 1024 bytes · retained

28 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: mmio. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MUL](instructions.md#op-mul), 22 [MULH](instructions.md#op-mulh), 23 [DIVU](instructions.md#op-divu), 24 [REMU](instructions.md#op-remu), 25 [MBIND](instructions.md#op-mbind), 26 [MGET](instructions.md#op-mget), 27 [MPUT](instructions.md#op-mput), 28 [MADD](instructions.md#op-madd), 29 [MFLUSH](instructions.md#op-mflush)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-35) | 16 | 28 | 244 | 244 | 1,438 | 1,522 |
| [examples/operators.c](#listing-36) | 0 | 87 | 1,089 | 1,089 | 3,728 | 4,014 |
| [examples/numeric.c](#listing-37) | 0 | 580 | 33,755 | 33,755 | 35,345 | 35,951 |
| [accumulator-register](#listing-4) | 0 | 21 | 935 | 935 | 1,000 | 1,070 |
| [accumulator-ram](#listing-5) | 0 | 25 | 1,287 | 1,287 | 1,704 | 2,478 |
| [stream-and-reuse](#listing-45) | 0 | 52 | 8,910 | 8,910 | 19,593 | 22,101 |
| [eight-operands](#listing-46) | 0 | 77 | 1,920 | 1,920 | 3,092 | 3,404 |
| [boolean/intersection](#listing-8) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/union](#listing-9) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/difference_bits](#listing-10) | 0 | 14 | 98 | 98 | 189 | 287 |
| All programs | — | 912 | 48,434 | 48,434 | 66,467 | 71,401 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 40 instructions.

<a id="cpu-7"></a>
### 32b-28r-27i-Zoe · 1024 bytes · register

28 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: ports. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MUL](instructions.md#op-mul), 22 [MULH](instructions.md#op-mulh), 23 [DIVU](instructions.md#op-divu), 24 [REMU](instructions.md#op-remu), 25 [IN](instructions.md#op-in), 26 [OUT](instructions.md#op-out)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-47) | 16 | 34 | 280 | 280 | 1,456 | 1,504 |
| [examples/operators.c](#listing-48) | 0 | 93 | 1,167 | 1,167 | 3,767 | 3,975 |
| [examples/numeric.c](#listing-49) | 0 | 586 | 33,833 | 33,833 | 35,384 | 35,912 |
| [accumulator-register](#listing-50) | 0 | 27 | 965 | 965 | 1,015 | 1,055 |
| [accumulator-ram](#listing-51) | 0 | 31 | 1,317 | 1,317 | 1,719 | 2,463 |
| [stream-and-reuse](#listing-52) | 0 | 58 | 8,946 | 8,946 | 19,611 | 22,083 |
| [eight-operands](#listing-53) | 0 | 76 | 1,916 | 1,916 | 3,076 | 3,364 |
| [boolean/intersection](#listing-54) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/union](#listing-55) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/difference_bits](#listing-56) | 0 | 20 | 140 | 140 | 210 | 266 |
| All programs | — | 965 | 48,844 | 48,844 | 66,658 | 71,154 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 46 instructions.

<a id="cpu-16"></a>
### 32b-28r-28i-Zoe-Elena · 1024 bytes · direct

28 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: ports. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MUL](instructions.md#op-mul), 22 [MULH](instructions.md#op-mulh), 23 [DIVU](instructions.md#op-divu), 24 [REMU](instructions.md#op-remu), 25 [IN](instructions.md#op-in), 26 [OUT](instructions.md#op-out), 27 [ADDM](instructions.md#op-addm)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-47) | 16 | 34 | 280 | 280 | 1,456 | 1,504 |
| [examples/operators.c](#listing-48) | 0 | 93 | 1,167 | 1,167 | 3,767 | 3,975 |
| [examples/numeric.c](#listing-49) | 0 | 586 | 33,833 | 33,833 | 35,384 | 35,912 |
| [accumulator-register](#listing-50) | 0 | 27 | 965 | 965 | 1,015 | 1,055 |
| [accumulator-ram](#listing-57) | 0 | 29 | 975 | 1,146 | 1,548 | 2,292 |
| [stream-and-reuse](#listing-58) | 0 | 56 | 8,340 | 8,940 | 20,199 | 23,859 |
| [eight-operands](#listing-59) | 0 | 68 | 1,884 | 2,860 | 5,908 | 9,972 |
| [boolean/intersection](#listing-54) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/union](#listing-55) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/difference_bits](#listing-56) | 0 | 20 | 140 | 140 | 210 | 266 |
| All programs | — | 953 | 47,864 | 49,611 | 69,907 | 79,367 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 46 instructions.

<a id="cpu-22"></a>
### 32b-28r-32i-Zoe-Lucia · 1024 bytes · address

28 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: ports. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MUL](instructions.md#op-mul), 22 [MULH](instructions.md#op-mulh), 23 [DIVU](instructions.md#op-divu), 24 [REMU](instructions.md#op-remu), 25 [IN](instructions.md#op-in), 26 [OUT](instructions.md#op-out), 27 [MBIND](instructions.md#op-mbind), 28 [MGET](instructions.md#op-mget), 29 [MPUT](instructions.md#op-mput), 30 [MADD](instructions.md#op-madd), 31 [MFLUSH](instructions.md#op-mflush)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-47) | 16 | 34 | 280 | 280 | 1,456 | 1,504 |
| [examples/operators.c](#listing-48) | 0 | 93 | 1,167 | 1,167 | 3,767 | 3,975 |
| [examples/numeric.c](#listing-49) | 0 | 586 | 33,833 | 33,833 | 35,384 | 35,912 |
| [accumulator-register](#listing-50) | 0 | 27 | 965 | 965 | 1,015 | 1,055 |
| [accumulator-ram](#listing-51) | 0 | 31 | 1,317 | 1,317 | 1,719 | 2,463 |
| [stream-and-reuse](#listing-60) | 0 | 57 | 8,643 | 9,243 | 20,502 | 24,162 |
| [eight-operands](#listing-61) | 0 | 75 | 1,912 | 2,888 | 5,936 | 10,000 |
| [boolean/intersection](#listing-54) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/union](#listing-55) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/difference_bits](#listing-56) | 0 | 20 | 140 | 140 | 210 | 266 |
| All programs | — | 963 | 48,537 | 50,113 | 70,409 | 79,869 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 46 instructions.

<a id="cpu-10"></a>
### 32b-28r-32i-Zoe-Clara · 1024 bytes · retained

28 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: ports. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MUL](instructions.md#op-mul), 22 [MULH](instructions.md#op-mulh), 23 [DIVU](instructions.md#op-divu), 24 [REMU](instructions.md#op-remu), 25 [IN](instructions.md#op-in), 26 [OUT](instructions.md#op-out), 27 [MBIND](instructions.md#op-mbind), 28 [MGET](instructions.md#op-mget), 29 [MPUT](instructions.md#op-mput), 30 [MADD](instructions.md#op-madd), 31 [MFLUSH](instructions.md#op-mflush)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-47) | 16 | 34 | 280 | 280 | 1,456 | 1,504 |
| [examples/operators.c](#listing-48) | 0 | 93 | 1,167 | 1,167 | 3,767 | 3,975 |
| [examples/numeric.c](#listing-49) | 0 | 586 | 33,833 | 33,833 | 35,384 | 35,912 |
| [accumulator-register](#listing-50) | 0 | 27 | 965 | 965 | 1,015 | 1,055 |
| [accumulator-ram](#listing-51) | 0 | 31 | 1,317 | 1,317 | 1,719 | 2,463 |
| [stream-and-reuse](#listing-62) | 0 | 58 | 8,946 | 8,946 | 19,611 | 22,083 |
| [eight-operands](#listing-63) | 0 | 83 | 1,944 | 1,944 | 3,104 | 3,392 |
| [boolean/intersection](#listing-54) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/union](#listing-55) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/difference_bits](#listing-56) | 0 | 20 | 140 | 140 | 210 | 266 |
| All programs | — | 972 | 48,872 | 48,872 | 66,686 | 71,182 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 46 instructions.

<a id="cpu-2"></a>
### 32b-30r-25i-Virginia · 1024 bytes · register

30 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: mmio. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MUL](instructions.md#op-mul), 22 [MULH](instructions.md#op-mulh), 23 [DIVU](instructions.md#op-divu), 24 [REMU](instructions.md#op-remu)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-35) | 16 | 28 | 244 | 244 | 1,438 | 1,522 |
| [examples/operators.c](#listing-36) | 0 | 87 | 1,089 | 1,089 | 3,728 | 4,014 |
| [examples/numeric.c](#listing-37) | 0 | 580 | 33,755 | 33,755 | 35,345 | 35,951 |
| [accumulator-register](#listing-4) | 0 | 21 | 935 | 935 | 1,000 | 1,070 |
| [accumulator-ram](#listing-5) | 0 | 25 | 1,287 | 1,287 | 1,704 | 2,478 |
| [stream-and-reuse](#listing-38) | 0 | 52 | 8,910 | 8,910 | 19,593 | 22,101 |
| [eight-operands](#listing-39) | 0 | 70 | 1,892 | 1,892 | 3,064 | 3,376 |
| [boolean/intersection](#listing-8) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/union](#listing-9) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/difference_bits](#listing-10) | 0 | 14 | 98 | 98 | 189 | 287 |
| All programs | — | 905 | 48,406 | 48,406 | 66,439 | 71,373 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 40 instructions.

<a id="cpu-14"></a>
### 32b-30r-26i-Virginia-Elena · 1024 bytes · direct

30 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: mmio. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MUL](instructions.md#op-mul), 22 [MULH](instructions.md#op-mulh), 23 [DIVU](instructions.md#op-divu), 24 [REMU](instructions.md#op-remu), 25 [ADDM](instructions.md#op-addm)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-35) | 16 | 28 | 244 | 244 | 1,438 | 1,522 |
| [examples/operators.c](#listing-36) | 0 | 87 | 1,089 | 1,089 | 3,728 | 4,014 |
| [examples/numeric.c](#listing-37) | 0 | 580 | 33,755 | 33,755 | 35,345 | 35,951 |
| [accumulator-register](#listing-4) | 0 | 21 | 935 | 935 | 1,000 | 1,070 |
| [accumulator-ram](#listing-40) | 0 | 23 | 945 | 1,116 | 1,533 | 2,307 |
| [stream-and-reuse](#listing-41) | 0 | 50 | 8,304 | 8,904 | 20,181 | 23,877 |
| [eight-operands](#listing-42) | 0 | 62 | 1,860 | 2,836 | 5,896 | 9,984 |
| [boolean/intersection](#listing-8) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/union](#listing-9) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/difference_bits](#listing-10) | 0 | 14 | 98 | 98 | 189 | 287 |
| All programs | — | 893 | 47,426 | 49,173 | 69,688 | 79,586 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 40 instructions.

<a id="cpu-20"></a>
### 32b-30r-30i-Virginia-Lucia · 1024 bytes · address

30 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: mmio. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MUL](instructions.md#op-mul), 22 [MULH](instructions.md#op-mulh), 23 [DIVU](instructions.md#op-divu), 24 [REMU](instructions.md#op-remu), 25 [MBIND](instructions.md#op-mbind), 26 [MGET](instructions.md#op-mget), 27 [MPUT](instructions.md#op-mput), 28 [MADD](instructions.md#op-madd), 29 [MFLUSH](instructions.md#op-mflush)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-35) | 16 | 28 | 244 | 244 | 1,438 | 1,522 |
| [examples/operators.c](#listing-36) | 0 | 87 | 1,089 | 1,089 | 3,728 | 4,014 |
| [examples/numeric.c](#listing-37) | 0 | 580 | 33,755 | 33,755 | 35,345 | 35,951 |
| [accumulator-register](#listing-4) | 0 | 21 | 935 | 935 | 1,000 | 1,070 |
| [accumulator-ram](#listing-5) | 0 | 25 | 1,287 | 1,287 | 1,704 | 2,478 |
| [stream-and-reuse](#listing-43) | 0 | 51 | 8,607 | 9,207 | 20,484 | 24,180 |
| [eight-operands](#listing-44) | 0 | 69 | 1,888 | 2,864 | 5,924 | 10,012 |
| [boolean/intersection](#listing-8) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/union](#listing-9) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/difference_bits](#listing-10) | 0 | 14 | 98 | 98 | 189 | 287 |
| All programs | — | 903 | 48,099 | 49,675 | 70,190 | 80,088 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 40 instructions.

<a id="cpu-5"></a>
### 32b-30r-30i-Virginia-Clara · 1024 bytes · retained

30 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: mmio. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MUL](instructions.md#op-mul), 22 [MULH](instructions.md#op-mulh), 23 [DIVU](instructions.md#op-divu), 24 [REMU](instructions.md#op-remu), 25 [MBIND](instructions.md#op-mbind), 26 [MGET](instructions.md#op-mget), 27 [MPUT](instructions.md#op-mput), 28 [MADD](instructions.md#op-madd), 29 [MFLUSH](instructions.md#op-mflush)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-35) | 16 | 28 | 244 | 244 | 1,438 | 1,522 |
| [examples/operators.c](#listing-36) | 0 | 87 | 1,089 | 1,089 | 3,728 | 4,014 |
| [examples/numeric.c](#listing-37) | 0 | 580 | 33,755 | 33,755 | 35,345 | 35,951 |
| [accumulator-register](#listing-4) | 0 | 21 | 935 | 935 | 1,000 | 1,070 |
| [accumulator-ram](#listing-5) | 0 | 25 | 1,287 | 1,287 | 1,704 | 2,478 |
| [stream-and-reuse](#listing-45) | 0 | 52 | 8,910 | 8,910 | 19,593 | 22,101 |
| [eight-operands](#listing-46) | 0 | 77 | 1,920 | 1,920 | 3,092 | 3,404 |
| [boolean/intersection](#listing-8) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/union](#listing-9) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/difference_bits](#listing-10) | 0 | 14 | 98 | 98 | 189 | 287 |
| All programs | — | 912 | 48,434 | 48,434 | 66,467 | 71,401 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 40 instructions.

<a id="cpu-8"></a>
### 32b-30r-27i-Zoe · 1024 bytes · register

30 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: ports. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MUL](instructions.md#op-mul), 22 [MULH](instructions.md#op-mulh), 23 [DIVU](instructions.md#op-divu), 24 [REMU](instructions.md#op-remu), 25 [IN](instructions.md#op-in), 26 [OUT](instructions.md#op-out)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-47) | 16 | 34 | 280 | 280 | 1,456 | 1,504 |
| [examples/operators.c](#listing-48) | 0 | 93 | 1,167 | 1,167 | 3,767 | 3,975 |
| [examples/numeric.c](#listing-49) | 0 | 586 | 33,833 | 33,833 | 35,384 | 35,912 |
| [accumulator-register](#listing-50) | 0 | 27 | 965 | 965 | 1,015 | 1,055 |
| [accumulator-ram](#listing-51) | 0 | 31 | 1,317 | 1,317 | 1,719 | 2,463 |
| [stream-and-reuse](#listing-52) | 0 | 58 | 8,946 | 8,946 | 19,611 | 22,083 |
| [eight-operands](#listing-53) | 0 | 76 | 1,916 | 1,916 | 3,076 | 3,364 |
| [boolean/intersection](#listing-54) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/union](#listing-55) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/difference_bits](#listing-56) | 0 | 20 | 140 | 140 | 210 | 266 |
| All programs | — | 965 | 48,844 | 48,844 | 66,658 | 71,154 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 46 instructions.

<a id="cpu-17"></a>
### 32b-30r-28i-Zoe-Elena · 1024 bytes · direct

30 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: ports. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MUL](instructions.md#op-mul), 22 [MULH](instructions.md#op-mulh), 23 [DIVU](instructions.md#op-divu), 24 [REMU](instructions.md#op-remu), 25 [IN](instructions.md#op-in), 26 [OUT](instructions.md#op-out), 27 [ADDM](instructions.md#op-addm)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-47) | 16 | 34 | 280 | 280 | 1,456 | 1,504 |
| [examples/operators.c](#listing-48) | 0 | 93 | 1,167 | 1,167 | 3,767 | 3,975 |
| [examples/numeric.c](#listing-49) | 0 | 586 | 33,833 | 33,833 | 35,384 | 35,912 |
| [accumulator-register](#listing-50) | 0 | 27 | 965 | 965 | 1,015 | 1,055 |
| [accumulator-ram](#listing-57) | 0 | 29 | 975 | 1,146 | 1,548 | 2,292 |
| [stream-and-reuse](#listing-58) | 0 | 56 | 8,340 | 8,940 | 20,199 | 23,859 |
| [eight-operands](#listing-59) | 0 | 68 | 1,884 | 2,860 | 5,908 | 9,972 |
| [boolean/intersection](#listing-54) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/union](#listing-55) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/difference_bits](#listing-56) | 0 | 20 | 140 | 140 | 210 | 266 |
| All programs | — | 953 | 47,864 | 49,611 | 69,907 | 79,367 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 46 instructions.

<a id="cpu-23"></a>
### 32b-30r-32i-Zoe-Lucia · 1024 bytes · address

30 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: ports. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MUL](instructions.md#op-mul), 22 [MULH](instructions.md#op-mulh), 23 [DIVU](instructions.md#op-divu), 24 [REMU](instructions.md#op-remu), 25 [IN](instructions.md#op-in), 26 [OUT](instructions.md#op-out), 27 [MBIND](instructions.md#op-mbind), 28 [MGET](instructions.md#op-mget), 29 [MPUT](instructions.md#op-mput), 30 [MADD](instructions.md#op-madd), 31 [MFLUSH](instructions.md#op-mflush)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-47) | 16 | 34 | 280 | 280 | 1,456 | 1,504 |
| [examples/operators.c](#listing-48) | 0 | 93 | 1,167 | 1,167 | 3,767 | 3,975 |
| [examples/numeric.c](#listing-49) | 0 | 586 | 33,833 | 33,833 | 35,384 | 35,912 |
| [accumulator-register](#listing-50) | 0 | 27 | 965 | 965 | 1,015 | 1,055 |
| [accumulator-ram](#listing-51) | 0 | 31 | 1,317 | 1,317 | 1,719 | 2,463 |
| [stream-and-reuse](#listing-60) | 0 | 57 | 8,643 | 9,243 | 20,502 | 24,162 |
| [eight-operands](#listing-61) | 0 | 75 | 1,912 | 2,888 | 5,936 | 10,000 |
| [boolean/intersection](#listing-54) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/union](#listing-55) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/difference_bits](#listing-56) | 0 | 20 | 140 | 140 | 210 | 266 |
| All programs | — | 963 | 48,537 | 50,113 | 70,409 | 79,869 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 46 instructions.

<a id="cpu-11"></a>
### 32b-30r-32i-Zoe-Clara · 1024 bytes · retained

30 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: ports. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MUL](instructions.md#op-mul), 22 [MULH](instructions.md#op-mulh), 23 [DIVU](instructions.md#op-divu), 24 [REMU](instructions.md#op-remu), 25 [IN](instructions.md#op-in), 26 [OUT](instructions.md#op-out), 27 [MBIND](instructions.md#op-mbind), 28 [MGET](instructions.md#op-mget), 29 [MPUT](instructions.md#op-mput), 30 [MADD](instructions.md#op-madd), 31 [MFLUSH](instructions.md#op-mflush)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-47) | 16 | 34 | 280 | 280 | 1,456 | 1,504 |
| [examples/operators.c](#listing-48) | 0 | 93 | 1,167 | 1,167 | 3,767 | 3,975 |
| [examples/numeric.c](#listing-49) | 0 | 586 | 33,833 | 33,833 | 35,384 | 35,912 |
| [accumulator-register](#listing-50) | 0 | 27 | 965 | 965 | 1,015 | 1,055 |
| [accumulator-ram](#listing-51) | 0 | 31 | 1,317 | 1,317 | 1,719 | 2,463 |
| [stream-and-reuse](#listing-62) | 0 | 58 | 8,946 | 8,946 | 19,611 | 22,083 |
| [eight-operands](#listing-63) | 0 | 83 | 1,944 | 1,944 | 3,104 | 3,392 |
| [boolean/intersection](#listing-54) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/union](#listing-55) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/difference_bits](#listing-56) | 0 | 20 | 140 | 140 | 210 | 266 |
| All programs | — | 972 | 48,872 | 48,872 | 66,686 | 71,182 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 46 instructions.

<a id="cpu-3"></a>
### 32b-32r-25i-Virginia · 1024 bytes · register

32 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: mmio. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MUL](instructions.md#op-mul), 22 [MULH](instructions.md#op-mulh), 23 [DIVU](instructions.md#op-divu), 24 [REMU](instructions.md#op-remu)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-35) | 16 | 28 | 244 | 244 | 1,438 | 1,522 |
| [examples/operators.c](#listing-36) | 0 | 87 | 1,089 | 1,089 | 3,728 | 4,014 |
| [examples/numeric.c](#listing-37) | 0 | 580 | 33,755 | 33,755 | 35,345 | 35,951 |
| [accumulator-register](#listing-4) | 0 | 21 | 935 | 935 | 1,000 | 1,070 |
| [accumulator-ram](#listing-5) | 0 | 25 | 1,287 | 1,287 | 1,704 | 2,478 |
| [stream-and-reuse](#listing-38) | 0 | 52 | 8,910 | 8,910 | 19,593 | 22,101 |
| [eight-operands](#listing-39) | 0 | 70 | 1,892 | 1,892 | 3,064 | 3,376 |
| [boolean/intersection](#listing-8) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/union](#listing-9) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/difference_bits](#listing-10) | 0 | 14 | 98 | 98 | 189 | 287 |
| All programs | — | 905 | 48,406 | 48,406 | 66,439 | 71,373 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 40 instructions.

<a id="cpu-15"></a>
### 32b-32r-26i-Virginia-Elena · 1024 bytes · direct

32 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: mmio. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MUL](instructions.md#op-mul), 22 [MULH](instructions.md#op-mulh), 23 [DIVU](instructions.md#op-divu), 24 [REMU](instructions.md#op-remu), 25 [ADDM](instructions.md#op-addm)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-35) | 16 | 28 | 244 | 244 | 1,438 | 1,522 |
| [examples/operators.c](#listing-36) | 0 | 87 | 1,089 | 1,089 | 3,728 | 4,014 |
| [examples/numeric.c](#listing-37) | 0 | 580 | 33,755 | 33,755 | 35,345 | 35,951 |
| [accumulator-register](#listing-4) | 0 | 21 | 935 | 935 | 1,000 | 1,070 |
| [accumulator-ram](#listing-40) | 0 | 23 | 945 | 1,116 | 1,533 | 2,307 |
| [stream-and-reuse](#listing-41) | 0 | 50 | 8,304 | 8,904 | 20,181 | 23,877 |
| [eight-operands](#listing-42) | 0 | 62 | 1,860 | 2,836 | 5,896 | 9,984 |
| [boolean/intersection](#listing-8) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/union](#listing-9) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/difference_bits](#listing-10) | 0 | 14 | 98 | 98 | 189 | 287 |
| All programs | — | 893 | 47,426 | 49,173 | 69,688 | 79,586 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 40 instructions.

<a id="cpu-21"></a>
### 32b-32r-30i-Virginia-Lucia · 1024 bytes · address

32 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: mmio. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MUL](instructions.md#op-mul), 22 [MULH](instructions.md#op-mulh), 23 [DIVU](instructions.md#op-divu), 24 [REMU](instructions.md#op-remu), 25 [MBIND](instructions.md#op-mbind), 26 [MGET](instructions.md#op-mget), 27 [MPUT](instructions.md#op-mput), 28 [MADD](instructions.md#op-madd), 29 [MFLUSH](instructions.md#op-mflush)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-35) | 16 | 28 | 244 | 244 | 1,438 | 1,522 |
| [examples/operators.c](#listing-36) | 0 | 87 | 1,089 | 1,089 | 3,728 | 4,014 |
| [examples/numeric.c](#listing-37) | 0 | 580 | 33,755 | 33,755 | 35,345 | 35,951 |
| [accumulator-register](#listing-4) | 0 | 21 | 935 | 935 | 1,000 | 1,070 |
| [accumulator-ram](#listing-5) | 0 | 25 | 1,287 | 1,287 | 1,704 | 2,478 |
| [stream-and-reuse](#listing-43) | 0 | 51 | 8,607 | 9,207 | 20,484 | 24,180 |
| [eight-operands](#listing-44) | 0 | 69 | 1,888 | 2,864 | 5,924 | 10,012 |
| [boolean/intersection](#listing-8) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/union](#listing-9) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/difference_bits](#listing-10) | 0 | 14 | 98 | 98 | 189 | 287 |
| All programs | — | 903 | 48,099 | 49,675 | 70,190 | 80,088 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 40 instructions.

<a id="cpu-6"></a>
### 32b-32r-30i-Virginia-Clara · 1024 bytes · retained

32 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: mmio. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MUL](instructions.md#op-mul), 22 [MULH](instructions.md#op-mulh), 23 [DIVU](instructions.md#op-divu), 24 [REMU](instructions.md#op-remu), 25 [MBIND](instructions.md#op-mbind), 26 [MGET](instructions.md#op-mget), 27 [MPUT](instructions.md#op-mput), 28 [MADD](instructions.md#op-madd), 29 [MFLUSH](instructions.md#op-mflush)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-35) | 16 | 28 | 244 | 244 | 1,438 | 1,522 |
| [examples/operators.c](#listing-36) | 0 | 87 | 1,089 | 1,089 | 3,728 | 4,014 |
| [examples/numeric.c](#listing-37) | 0 | 580 | 33,755 | 33,755 | 35,345 | 35,951 |
| [accumulator-register](#listing-4) | 0 | 21 | 935 | 935 | 1,000 | 1,070 |
| [accumulator-ram](#listing-5) | 0 | 25 | 1,287 | 1,287 | 1,704 | 2,478 |
| [stream-and-reuse](#listing-45) | 0 | 52 | 8,910 | 8,910 | 19,593 | 22,101 |
| [eight-operands](#listing-46) | 0 | 77 | 1,920 | 1,920 | 3,092 | 3,404 |
| [boolean/intersection](#listing-8) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/union](#listing-9) | 0 | 14 | 98 | 98 | 189 | 287 |
| [boolean/difference_bits](#listing-10) | 0 | 14 | 98 | 98 | 189 | 287 |
| All programs | — | 912 | 48,434 | 48,434 | 66,467 | 71,401 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 40 instructions.

<a id="cpu-9"></a>
### 32b-32r-27i-Zoe · 1024 bytes · register

32 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: ports. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MUL](instructions.md#op-mul), 22 [MULH](instructions.md#op-mulh), 23 [DIVU](instructions.md#op-divu), 24 [REMU](instructions.md#op-remu), 25 [IN](instructions.md#op-in), 26 [OUT](instructions.md#op-out)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-47) | 16 | 34 | 280 | 280 | 1,456 | 1,504 |
| [examples/operators.c](#listing-48) | 0 | 93 | 1,167 | 1,167 | 3,767 | 3,975 |
| [examples/numeric.c](#listing-49) | 0 | 586 | 33,833 | 33,833 | 35,384 | 35,912 |
| [accumulator-register](#listing-50) | 0 | 27 | 965 | 965 | 1,015 | 1,055 |
| [accumulator-ram](#listing-51) | 0 | 31 | 1,317 | 1,317 | 1,719 | 2,463 |
| [stream-and-reuse](#listing-52) | 0 | 58 | 8,946 | 8,946 | 19,611 | 22,083 |
| [eight-operands](#listing-53) | 0 | 76 | 1,916 | 1,916 | 3,076 | 3,364 |
| [boolean/intersection](#listing-54) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/union](#listing-55) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/difference_bits](#listing-56) | 0 | 20 | 140 | 140 | 210 | 266 |
| All programs | — | 965 | 48,844 | 48,844 | 66,658 | 71,154 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 46 instructions.

<a id="cpu-18"></a>
### 32b-32r-28i-Zoe-Elena · 1024 bytes · direct

32 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: ports. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MUL](instructions.md#op-mul), 22 [MULH](instructions.md#op-mulh), 23 [DIVU](instructions.md#op-divu), 24 [REMU](instructions.md#op-remu), 25 [IN](instructions.md#op-in), 26 [OUT](instructions.md#op-out), 27 [ADDM](instructions.md#op-addm)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-47) | 16 | 34 | 280 | 280 | 1,456 | 1,504 |
| [examples/operators.c](#listing-48) | 0 | 93 | 1,167 | 1,167 | 3,767 | 3,975 |
| [examples/numeric.c](#listing-49) | 0 | 586 | 33,833 | 33,833 | 35,384 | 35,912 |
| [accumulator-register](#listing-50) | 0 | 27 | 965 | 965 | 1,015 | 1,055 |
| [accumulator-ram](#listing-57) | 0 | 29 | 975 | 1,146 | 1,548 | 2,292 |
| [stream-and-reuse](#listing-58) | 0 | 56 | 8,340 | 8,940 | 20,199 | 23,859 |
| [eight-operands](#listing-59) | 0 | 68 | 1,884 | 2,860 | 5,908 | 9,972 |
| [boolean/intersection](#listing-54) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/union](#listing-55) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/difference_bits](#listing-56) | 0 | 20 | 140 | 140 | 210 | 266 |
| All programs | — | 953 | 47,864 | 49,611 | 69,907 | 79,367 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 46 instructions.

<a id="cpu-24"></a>
### 32b-32r-32i-Zoe-Lucia · 1024 bytes · address

32 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: ports. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MUL](instructions.md#op-mul), 22 [MULH](instructions.md#op-mulh), 23 [DIVU](instructions.md#op-divu), 24 [REMU](instructions.md#op-remu), 25 [IN](instructions.md#op-in), 26 [OUT](instructions.md#op-out), 27 [MBIND](instructions.md#op-mbind), 28 [MGET](instructions.md#op-mget), 29 [MPUT](instructions.md#op-mput), 30 [MADD](instructions.md#op-madd), 31 [MFLUSH](instructions.md#op-mflush)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-47) | 16 | 34 | 280 | 280 | 1,456 | 1,504 |
| [examples/operators.c](#listing-48) | 0 | 93 | 1,167 | 1,167 | 3,767 | 3,975 |
| [examples/numeric.c](#listing-49) | 0 | 586 | 33,833 | 33,833 | 35,384 | 35,912 |
| [accumulator-register](#listing-50) | 0 | 27 | 965 | 965 | 1,015 | 1,055 |
| [accumulator-ram](#listing-51) | 0 | 31 | 1,317 | 1,317 | 1,719 | 2,463 |
| [stream-and-reuse](#listing-60) | 0 | 57 | 8,643 | 9,243 | 20,502 | 24,162 |
| [eight-operands](#listing-61) | 0 | 75 | 1,912 | 2,888 | 5,936 | 10,000 |
| [boolean/intersection](#listing-54) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/union](#listing-55) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/difference_bits](#listing-56) | 0 | 20 | 140 | 140 | 210 | 266 |
| All programs | — | 963 | 48,537 | 50,113 | 70,409 | 79,869 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 46 instructions.

<a id="cpu-12"></a>
### 32b-32r-32i-Zoe-Clara · 1024 bytes · retained

32 writable [registers plus R0 and PC](../README.md#reading-the-results). Device interface: ports. Hardwired control. Local opcodes in decimal:

0 [ADDI](instructions.md#op-addi), 1 [ANDI](instructions.md#op-andi), 2 [SRLI](instructions.md#op-srli), 3 [BR](instructions.md#op-br), 4 [LINK](instructions.md#op-link), 5 [JREG](instructions.md#op-jreg), 6 [LW](instructions.md#op-lw), 7 [SW](instructions.md#op-sw), 8 [SUB](instructions.md#op-sub), 9 [AND](instructions.md#op-and), 10 [OR](instructions.md#op-or), 11 [XOR](instructions.md#op-xor), 12 [XORI](instructions.md#op-xori), 13 [ORI](instructions.md#op-ori), 14 [SLL](instructions.md#op-sll), 15 [SRL](instructions.md#op-srl), 16 [SLLI](instructions.md#op-slli), 17 [SLTU](instructions.md#op-sltu), 18 [SEQZ](instructions.md#op-seqz), 19 [SNEZ](instructions.md#op-snez), 20 [ADD](instructions.md#op-add), 21 [MUL](instructions.md#op-mul), 22 [MULH](instructions.md#op-mulh), 23 [DIVU](instructions.md#op-divu), 24 [REMU](instructions.md#op-remu), 25 [IN](instructions.md#op-in), 26 [OUT](instructions.md#op-out), 27 [MBIND](instructions.md#op-mbind), 28 [MGET](instructions.md#op-mget), 29 [MPUT](instructions.md#op-mput), 30 [MADD](instructions.md#op-madd), 31 [MFLUSH](instructions.md#op-mflush)

| Program | Entry PC | Stored words | Executed instructions | single_cycle | sequential | slow_ram |
|---|---:|---:|---:|---:|---:|---:|
| [examples/power.c](#listing-47) | 16 | 34 | 280 | 280 | 1,456 | 1,504 |
| [examples/operators.c](#listing-48) | 0 | 93 | 1,167 | 1,167 | 3,767 | 3,975 |
| [examples/numeric.c](#listing-49) | 0 | 586 | 33,833 | 33,833 | 35,384 | 35,912 |
| [accumulator-register](#listing-50) | 0 | 27 | 965 | 965 | 1,015 | 1,055 |
| [accumulator-ram](#listing-51) | 0 | 31 | 1,317 | 1,317 | 1,719 | 2,463 |
| [stream-and-reuse](#listing-62) | 0 | 58 | 8,946 | 8,946 | 19,611 | 22,083 |
| [eight-operands](#listing-63) | 0 | 83 | 1,944 | 1,944 | 3,104 | 3,392 |
| [boolean/intersection](#listing-54) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/union](#listing-55) | 0 | 20 | 140 | 140 | 210 | 266 |
| [boolean/difference_bits](#listing-56) | 0 | 20 | 140 | 140 | 210 | 266 |
| All programs | — | 972 | 48,872 | 48,872 | 66,686 | 71,182 |

Example: examples/power.c reads 3 and 5, writes 243, and executes 46 instructions.

<a id="listing-1"></a>
### Compiled listing 1

Address | encoded fields | decoded instruction and operands

```text
   0  [3, 5, 0, 32]            BR 5, 0, 32
   1  [0, 6, 4, 0]             ADDI 6, 4, 0
   2  [0, 4, 0, 1]             ADDI 4, 0, 1
   3  [4, 0, 26]               LINK 0, 26
   4  [0, 9, 7, 0]             ADDI 9, 7, 0
   5  [0, 10, 4, 0]            ADDI 10, 4, 0
   6  [0, 4, 0, 0]             ADDI 4, 0, 0
   7  [3, 10, 0, 14]           BR 10, 0, 14
   8  [1, 11, 10, 1]           ANDI 11, 10, 1
   9  [3, 11, 0, 11]           BR 11, 0, 11
  10  [20, 4, 4, 9]            ADD 4, 4, 9
  11  [20, 9, 9, 9]            ADD 9, 9, 9
  12  [2, 10, 10, 1]           SRLI 10, 10, 1
  13  [4, 0, 7]                LINK 0, 7
  14  [2, 5, 5, 1]             SRLI 5, 5, 1
  15  [0, 9, 6, 0]             ADDI 9, 6, 0
  16  [0, 10, 6, 0]            ADDI 10, 6, 0
  17  [0, 6, 0, 0]             ADDI 6, 0, 0
  18  [3, 10, 0, 25]           BR 10, 0, 25
  19  [1, 11, 10, 1]           ANDI 11, 10, 1
  20  [3, 11, 0, 22]           BR 11, 0, 22
  21  [20, 6, 6, 9]            ADD 6, 6, 9
  22  [20, 9, 9, 9]            ADD 9, 9, 9
  23  [2, 10, 10, 1]           SRLI 10, 10, 1
  24  [4, 0, 18]               LINK 0, 18
  25  [3, 5, 0, 31]            BR 5, 0, 31
  26  [1, 8, 5, 1]             ANDI 8, 5, 1
  27  [0, 7, 6, 0]             ADDI 7, 6, 0
  28  [3, 8, 1, 4]             BR 8, 1, 4
  29  [0, 7, 0, 1]             ADDI 7, 0, 1
  30  [4, 0, 4]                LINK 0, 4
  31  [5, 1]                   JREG 1
  32  [0, 4, 0, 1]             ADDI 4, 0, 1
  33  [5, 1]                   JREG 1
  34  [0, 2, 2, -16]           ADDI 2, 2, -16
  35  [7, 1, 2, 12]            SW 1, 2, 12
  36  [7, 3, 2, 8]             SW 3, 2, 8
  37  [0, 3, 4, 0]             ADDI 3, 4, 0
  38  [6, 4, 4, 0]             LW 4, 4, 0
  39  [6, 5, 3, 4]             LW 5, 3, 4
  40  [4, 1, 0]                LINK 1, 0
  41  [7, 4, 3, 8]             SW 4, 3, 8
  42  [6, 1, 2, 12]            LW 1, 2, 12
  43  [6, 3, 2, 8]             LW 3, 2, 8
  44  [0, 2, 2, 16]            ADDI 2, 2, 16
  45  [5, 1]                   JREG 1
```

<a id="listing-2"></a>
### Compiled listing 2

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [0, 2, 2, -16]           ADDI 2, 2, -16
  13  [11, 12, 4, 5]           XOR 12, 4, 5
  14  [19, 13, 12, 0]          SNEZ 13, 12, 0
  15  [17, 14, 4, 5]           SLTU 14, 4, 5
  16  [12, 15, 14, 1]          XORI 15, 14, 1
  17  [17, 16, 5, 4]           SLTU 16, 5, 4
  18  [12, 17, 16, 1]          XORI 17, 16, 1
  19  [7, 4, 2, 12]            SW 4, 2, 12
  20  [7, 5, 2, 8]             SW 5, 2, 8
  21  [6, 8, 2, 12]            LW 8, 2, 12
  22  [6, 6, 2, 8]             LW 6, 2, 8
  23  [13, 7, 5, 1]            ORI 7, 5, 1
  24  [22, 18, 4, 7]           DIVU 18, 4, 7
  25  [0, 9, 18, 0]            ADDI 9, 18, 0
  26  [0, 10, 7, 0]            ADDI 10, 7, 0
  27  [0, 19, 0, 0]            ADDI 19, 0, 0
  28  [3, 10, 0, 35]           BR 10, 0, 35
  29  [1, 11, 10, 1]           ANDI 11, 10, 1
  30  [3, 11, 0, 32]           BR 11, 0, 32
  31  [20, 19, 19, 9]          ADD 19, 19, 9
  32  [20, 9, 9, 9]            ADD 9, 9, 9
  33  [2, 10, 10, 1]           SRLI 10, 10, 1
  34  [4, 0, 28]               LINK 0, 28
  35  [8, 19, 4, 19]           SUB 19, 4, 19
  36  [20, 20, 5, 4]           ADD 20, 5, 4
  37  [8, 21, 4, 5]            SUB 21, 4, 5
  38  [0, 9, 20, 0]            ADDI 9, 20, 0
  39  [0, 10, 21, 0]           ADDI 10, 21, 0
  40  [0, 20, 0, 0]            ADDI 20, 0, 0
  41  [3, 10, 0, 48]           BR 10, 0, 48
  42  [1, 11, 10, 1]           ANDI 11, 10, 1
  43  [3, 11, 0, 45]           BR 11, 0, 45
  44  [20, 20, 20, 9]          ADD 20, 20, 9
  45  [20, 9, 9, 9]            ADD 9, 9, 9
  46  [2, 10, 10, 1]           SRLI 10, 10, 1
  47  [4, 0, 41]               LINK 0, 41
  48  [11, 18, 18, 20]         XOR 18, 18, 20
  49  [11, 18, 18, 19]         XOR 18, 18, 19
  50  [14, 19, 4, 5]           SLL 19, 4, 5
  51  [15, 20, 4, 5]           SRL 20, 4, 5
  52  [10, 19, 19, 20]         OR 19, 19, 20
  53  [12, 20, 4, -1]          XORI 20, 4, -1
  54  [9, 20, 20, 5]           AND 20, 20, 5
  55  [8, 21, 0, 5]            SUB 21, 0, 5
  56  [10, 21, 21, 4]          OR 21, 21, 4
  57  [11, 20, 20, 21]         XOR 20, 20, 21
  58  [20, 19, 19, 20]         ADD 19, 19, 20
  59  [20, 18, 19, 18]         ADD 18, 19, 18
  60  [16, 16, 16, 1]          SLLI 16, 16, 1
  61  [10, 14, 16, 14]         OR 14, 16, 14
  62  [16, 17, 17, 2]          SLLI 17, 17, 2
  63  [10, 14, 14, 17]         OR 14, 14, 17
  64  [16, 15, 15, 3]          SLLI 15, 15, 3
  65  [10, 14, 14, 15]         OR 14, 14, 15
  66  [11, 14, 18, 14]         XOR 14, 18, 14
  67  [18, 12, 12, 0]          SEQZ 12, 12, 0
  68  [16, 13, 13, 1]          SLLI 13, 13, 1
  69  [10, 12, 13, 12]         OR 12, 13, 12
  70  [20, 12, 14, 12]         ADD 12, 14, 12
  71  [3, 4, 0, 74]            BR 4, 0, 74
  72  [0, 8, 8, 1]             ADDI 8, 8, 1
  73  [3, 8, 1, 77]            BR 8, 1, 77
  74  [3, 5, 1, 78]            BR 5, 1, 78
  75  [0, 6, 6, -1]            ADDI 6, 6, -1
  76  [3, 6, 0, 78]            BR 6, 0, 78
  77  [11, 12, 8, 12]          XOR 12, 8, 12
  78  [1, 13, 5, 31]           ANDI 13, 5, 31
  79  [0, 14, 5, 0]            ADDI 14, 5, 0
  80  [3, 4, 0, 82]            BR 4, 0, 82
  81  [0, 14, 6, 0]            ADDI 14, 6, 0
  82  [20, 12, 12, 14]         ADD 12, 12, 14
  83  [8, 14, 5, 4]            SUB 14, 5, 4
  84  [20, 8, 14, 8]           ADD 8, 14, 8
  85  [0, 9, 8, 0]             ADDI 9, 8, 0
  86  [0, 10, 7, 0]            ADDI 10, 7, 0
  87  [0, 8, 0, 0]             ADDI 8, 0, 0
  88  [3, 10, 0, 95]           BR 10, 0, 95
  89  [1, 11, 10, 1]           ANDI 11, 10, 1
  90  [3, 11, 0, 92]           BR 11, 0, 92
  91  [20, 8, 8, 9]            ADD 8, 8, 9
  92  [20, 9, 9, 9]            ADD 9, 9, 9
  93  [2, 10, 10, 1]           SRLI 10, 10, 1
  94  [4, 0, 88]               LINK 0, 88
  95  [22, 7, 8, 7]            DIVU 7, 8, 7
  96  [13, 8, 4, 1]            ORI 8, 4, 1
  97  [23, 7, 7, 8]            REMU 7, 7, 8
  98  [0, 8, 0, -1]            ADDI 8, 0, -1
  99  [15, 8, 8, 13]           SRL 8, 8, 13
 100  [9, 4, 8, 4]             AND 4, 8, 4
 101  [9, 4, 4, 7]             AND 4, 4, 7
 102  [10, 4, 4, 5]            OR 4, 4, 5
 103  [11, 4, 4, 6]            XOR 4, 4, 6
 104  [0, 7, 4, 1]             ADDI 7, 4, 1
 105  [11, 6, 7, 6]            XOR 6, 7, 6
 106  [20, 6, 12, 6]           ADD 6, 12, 6
 107  [16, 5, 5, 16]           SLLI 5, 5, 16
 108  [2, 5, 5, 16]            SRLI 5, 5, 16
 109  [11, 5, 6, 5]            XOR 5, 6, 5
 110  [20, 4, 4, 5]            ADD 4, 4, 5
 111  [0, 4, 4, 13]            ADDI 4, 4, 13
 112  [0, 2, 2, 16]            ADDI 2, 2, 16
 113  [5, 1]                   JREG 1
```

<a id="listing-3"></a>
### Compiled listing 3

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [0, 2, 2, -32]           ADDI 2, 2, -32
  13  [7, 1, 2, 28]            SW 1, 2, 28
  14  [7, 3, 2, 24]            SW 3, 2, 24
  15  [7, 22, 2, 20]           SW 22, 2, 20
  16  [7, 23, 2, 16]           SW 23, 2, 16
  17  [7, 24, 2, 12]           SW 24, 2, 12
  18  [7, 25, 2, 8]            SW 25, 2, 8
  19  [0, 22, 5, 0]            ADDI 22, 5, 0
  20  [0, 23, 4, 0]            ADDI 23, 4, 0
  21  [0, 4, 0, 65536]         ADDI 4, 0, 65536
  22  [0, 4, 4, -1]            ADDI 4, 4, -1
  23  [9, 5, 23, 4]            AND 5, 23, 4
  24  [0, 6, 0, 4294934528]    ADDI 6, 0, 4294934528
  25  [20, 5, 5, 6]            ADD 5, 5, 6
  26  [9, 4, 22, 4]            AND 4, 22, 4
  27  [0, 24, 4, 1]            ADDI 24, 4, 1
  28  [21, 4, 5, 24]           MULH 4, 5, 24
  29  [0, 9, 5, 0]             ADDI 9, 5, 0
  30  [0, 10, 24, 0]           ADDI 10, 24, 0
  31  [0, 5, 0, 0]             ADDI 5, 0, 0
  32  [3, 10, 0, 39]           BR 10, 0, 39
  33  [1, 11, 10, 1]           ANDI 11, 10, 1
  34  [3, 11, 0, 36]           BR 11, 0, 36
  35  [20, 5, 5, 9]            ADD 5, 5, 9
  36  [20, 9, 9, 9]            ADD 9, 9, 9
  37  [2, 10, 10, 1]           SRLI 10, 10, 1
  38  [4, 0, 32]               LINK 0, 32
  39  [0, 3, 5, 17]            ADDI 3, 5, 17
  40  [17, 5, 3, 5]            SLTU 5, 3, 5
  41  [20, 5, 4, 5]            ADD 5, 4, 5
  42  [0, 4, 3, 0]             ADDI 4, 3, 0
  43  [0, 6, 24, 0]            ADDI 6, 24, 0
  44  [0, 7, 0, 0]             ADDI 7, 0, 0
  45  [4, 1, 85]               LINK 1, 85
  46  [0, 25, 4, 0]            ADDI 25, 4, 0
  47  [0, 9, 4, 0]             ADDI 9, 4, 0
  48  [0, 10, 24, 0]           ADDI 10, 24, 0
  49  [0, 24, 0, 0]            ADDI 24, 0, 0
  50  [3, 10, 0, 57]           BR 10, 0, 57
  51  [1, 11, 10, 1]           ANDI 11, 10, 1
  52  [3, 11, 0, 54]           BR 11, 0, 54
  53  [20, 24, 24, 9]          ADD 24, 24, 9
  54  [20, 9, 9, 9]            ADD 9, 9, 9
  55  [2, 10, 10, 1]           SRLI 10, 10, 1
  56  [4, 0, 50]               LINK 0, 50
  57  [1, 4, 23, 255]          ANDI 4, 23, 255
  58  [4, 1, 147]              LINK 1, 147
  59  [0, 23, 4, 0]            ADDI 23, 4, 0
  60  [1, 4, 22, 15]           ANDI 4, 22, 15
  61  [0, 4, 4, 1]             ADDI 4, 4, 1
  62  [4, 1, 147]              LINK 1, 147
  63  [0, 5, 4, 0]             ADDI 5, 4, 0
  64  [0, 4, 23, 0]            ADDI 4, 23, 0
  65  [4, 1, 174]              LINK 1, 174
  66  [4, 1, 309]              LINK 1, 309
  67  [0, 7, 0, 1073217536]    ADDI 7, 0, 1073217536
  68  [0, 6, 0, 0]             ADDI 6, 0, 0
  69  [4, 1, 348]              LINK 1, 348
  70  [0, 6, 4, 0]             ADDI 6, 4, 0
  71  [0, 7, 5, 0]             ADDI 7, 5, 0
  72  [4, 1, 348]              LINK 1, 348
  73  [20, 3, 3, 25]           ADD 3, 3, 25
  74  [8, 3, 3, 24]            SUB 3, 3, 24
  75  [4, 1, 561]              LINK 1, 561
  76  [11, 4, 3, 4]            XOR 4, 3, 4
  77  [6, 1, 2, 28]            LW 1, 2, 28
  78  [6, 3, 2, 24]            LW 3, 2, 24
  79  [6, 22, 2, 20]           LW 22, 2, 20
  80  [6, 23, 2, 16]           LW 23, 2, 16
  81  [6, 24, 2, 12]           LW 24, 2, 12
  82  [6, 25, 2, 8]            LW 25, 2, 8
  83  [0, 2, 2, 32]            ADDI 2, 2, 32
  84  [5, 1]                   JREG 1
  85  [2, 9, 5, 31]            SRLI 9, 5, 31
  86  [3, 9, 1, 95]            BR 9, 1, 95
  87  [0, 13, 5, 0]            ADDI 13, 5, 0
  88  [2, 9, 7, 31]            SRLI 9, 7, 31
  89  [3, 9, 0, 101]           BR 9, 0, 101
  90  [19, 8, 6, 0]            SNEZ 8, 6, 0
  91  [8, 6, 0, 6]             SUB 6, 0, 6
  92  [8, 12, 0, 7]            SUB 12, 0, 7
  93  [8, 14, 12, 8]           SUB 14, 12, 8
  94  [4, 0, 102]              LINK 0, 102
  95  [19, 8, 4, 0]            SNEZ 8, 4, 0
  96  [8, 4, 0, 4]             SUB 4, 0, 4
  97  [8, 12, 0, 5]            SUB 12, 0, 5
  98  [8, 13, 12, 8]           SUB 13, 12, 8
  99  [2, 9, 7, 31]            SRLI 9, 7, 31
 100  [3, 9, 1, 90]            BR 9, 1, 90
 101  [0, 14, 7, 0]            ADDI 14, 7, 0
 102  [0, 17, 0, 0]            ADDI 17, 0, 0
 103  [0, 16, 0, 0]            ADDI 16, 0, 0
 104  [0, 8, 0, 0]             ADDI 8, 0, 0
 105  [0, 12, 0, 0]            ADDI 12, 0, 0
 106  [0, 15, 0, 64]           ADDI 15, 0, 64
 107  [16, 18, 17, 1]          SLLI 18, 17, 1
 108  [2, 19, 13, 31]          SRLI 19, 13, 31
 109  [2, 17, 17, 31]          SRLI 17, 17, 31
 110  [16, 16, 16, 1]          SLLI 16, 16, 1
 111  [10, 16, 16, 17]         OR 16, 16, 17
 112  [10, 17, 18, 19]         OR 17, 18, 19
 113  [11, 9, 16, 14]          XOR 9, 16, 14
 114  [3, 9, 0, 117]           BR 9, 0, 117
 115  [17, 18, 16, 14]         SLTU 18, 16, 14
 116  [4, 0, 118]              LINK 0, 118
 117  [17, 18, 17, 6]          SLTU 18, 17, 6
 118  [2, 19, 4, 31]           SRLI 19, 4, 31
 119  [16, 13, 13, 1]          SLLI 13, 13, 1
 120  [10, 13, 13, 19]         OR 13, 13, 19
 121  [16, 4, 4, 1]            SLLI 4, 4, 1
 122  [2, 19, 8, 31]           SRLI 19, 8, 31
 123  [16, 12, 12, 1]          SLLI 12, 12, 1
 124  [10, 12, 12, 19]         OR 12, 12, 19
 125  [16, 8, 8, 1]            SLLI 8, 8, 1
 126  [12, 18, 18, 1]          XORI 18, 18, 1
 127  [10, 8, 8, 18]           OR 8, 8, 18
 128  [8, 18, 0, 18]           SUB 18, 0, 18
 129  [9, 19, 18, 14]          AND 19, 18, 14
 130  [9, 18, 18, 6]           AND 18, 18, 6
 131  [17, 20, 17, 18]         SLTU 20, 17, 18
 132  [8, 16, 16, 19]          SUB 16, 16, 19
 133  [8, 16, 16, 20]          SUB 16, 16, 20
 134  [0, 15, 15, -1]          ADDI 15, 15, -1
 135  [8, 17, 17, 18]          SUB 17, 17, 18
 136  [3, 15, 1, 107]          BR 15, 1, 107
 137  [11, 5, 7, 5]            XOR 5, 7, 5
 138  [2, 9, 5, 31]            SRLI 9, 5, 31
 139  [3, 9, 0, 144]           BR 9, 0, 144
 140  [19, 4, 8, 0]            SNEZ 4, 8, 0
 141  [8, 12, 0, 12]           SUB 12, 0, 12
 142  [8, 12, 12, 4]           SUB 12, 12, 4
 143  [8, 8, 0, 8]             SUB 8, 0, 8
 144  [0, 4, 8, 0]             ADDI 4, 8, 0
 145  [0, 5, 12, 0]            ADDI 5, 12, 0
 146  [5, 1]                   JREG 1
 147  [3, 4, 0, 173]           BR 4, 0, 173
 148  [0, 5, 0, 260046848]     ADDI 5, 0, 260046848
 149  [2, 9, 4, 31]            SRLI 9, 4, 31
 150  [3, 9, 1, 156]           BR 9, 1, 156
 151  [0, 6, 0, 4286578688]    ADDI 6, 0, 4286578688
 152  [16, 4, 4, 1]            SLLI 4, 4, 1
 153  [20, 5, 5, 6]            ADD 5, 5, 6
 154  [2, 9, 4, 31]            SRLI 9, 4, 31
 155  [3, 9, 0, 152]           BR 9, 0, 152
 156  [1, 6, 4, 31]            ANDI 6, 4, 31
 157  [19, 6, 6, 0]            SNEZ 6, 6, 0
 158  [16, 7, 4, 24]           SLLI 7, 4, 24
 159  [2, 7, 7, 29]            SRLI 7, 7, 29
 160  [10, 7, 7, 6]            OR 7, 7, 6
 161  [0, 6, 0, 1]             ADDI 6, 0, 1
 162  [0, 8, 0, 4]             ADDI 8, 0, 4
 163  [2, 4, 4, 8]             SRLI 4, 4, 8
 164  [17, 9, 8, 7]            SLTU 9, 8, 7
 165  [3, 9, 1, 169]           BR 9, 1, 169
 166  [0, 7, 7, -4]            ADDI 7, 7, -4
 167  [18, 6, 7, 0]            SEQZ 6, 7, 0
 168  [9, 6, 4, 6]             AND 6, 4, 6
 169  [20, 4, 5, 4]            ADD 4, 5, 4
 170  [0, 5, 0, 1056964608]    ADDI 5, 0, 1056964608
 171  [20, 5, 6, 5]            ADD 5, 6, 5
 172  [20, 4, 4, 5]            ADD 4, 4, 5
 173  [5, 1]                   JREG 1
 174  [0, 6, 4, 0]             ADDI 6, 4, 0
 175  [0, 12, 0, 2147483648]   ADDI 12, 0, 2147483648
 176  [0, 13, 12, -1]          ADDI 13, 12, -1
 177  [9, 7, 4, 13]            AND 7, 4, 13
 178  [0, 14, 0, 2139095040]   ADDI 14, 0, 2139095040
 179  [0, 4, 0, 2143289344]    ADDI 4, 0, 2143289344
 180  [17, 9, 14, 7]           SLTU 9, 14, 7
 181  [3, 9, 1, 193]           BR 9, 1, 193
 182  [9, 8, 5, 13]            AND 8, 5, 13
 183  [17, 9, 14, 8]           SLTU 9, 14, 8
 184  [3, 9, 1, 193]           BR 9, 1, 193
 185  [10, 14, 5, 6]           OR 14, 5, 6
 186  [9, 13, 14, 13]          AND 13, 14, 13
 187  [3, 13, 0, 193]          BR 13, 0, 193
 188  [0, 13, 0, 2139095040]   ADDI 13, 0, 2139095040
 189  [11, 9, 7, 13]           XOR 9, 7, 13
 190  [3, 9, 1, 194]           BR 9, 1, 194
 191  [11, 9, 8, 13]           XOR 9, 8, 13
 192  [3, 9, 1, 194]           BR 9, 1, 194
 193  [5, 1]                   JREG 1
 194  [11, 4, 5, 6]            XOR 4, 5, 6
 195  [9, 4, 4, 12]            AND 4, 4, 12
 196  [11, 9, 7, 13]           XOR 9, 7, 13
 197  [3, 9, 0, 255]           BR 9, 0, 255
 198  [3, 8, 0, 255]           BR 8, 0, 255
 199  [3, 7, 0, 193]           BR 7, 0, 193
 200  [0, 12, 0, 2139095040]   ADDI 12, 0, 2139095040
 201  [11, 9, 8, 12]           XOR 9, 8, 12
 202  [3, 9, 0, 193]           BR 9, 0, 193
 203  [0, 12, 0, 8388608]      ADDI 12, 0, 8388608
 204  [0, 13, 12, -1]          ADDI 13, 12, -1
 205  [2, 7, 7, 23]            SRLI 7, 7, 23
 206  [9, 6, 6, 13]            AND 6, 6, 13
 207  [3, 7, 0, 210]           BR 7, 0, 210
 208  [10, 12, 6, 12]          OR 12, 6, 12
 209  [4, 0, 217]              LINK 0, 217
 210  [0, 7, 0, 1]             ADDI 7, 0, 1
 211  [16, 12, 6, 1]           SLLI 12, 6, 1
 212  [16, 14, 6, 9]           SLLI 14, 6, 9
 213  [0, 7, 7, -1]            ADDI 7, 7, -1
 214  [0, 6, 12, 0]            ADDI 6, 12, 0
 215  [2, 9, 14, 31]           SRLI 9, 14, 31
 216  [3, 9, 0, 211]           BR 9, 0, 211
 217  [2, 6, 8, 23]            SRLI 6, 8, 23
 218  [9, 8, 5, 13]            AND 8, 5, 13
 219  [3, 6, 0, 223]           BR 6, 0, 223
 220  [0, 5, 0, 8388608]       ADDI 5, 0, 8388608
 221  [10, 5, 8, 5]            OR 5, 8, 5
 222  [4, 0, 230]              LINK 0, 230
 223  [0, 6, 0, 1]             ADDI 6, 0, 1
 224  [16, 5, 8, 1]            SLLI 5, 8, 1
 225  [16, 13, 8, 9]           SLLI 13, 8, 9
 226  [0, 6, 6, -1]            ADDI 6, 6, -1
 227  [0, 8, 5, 0]             ADDI 8, 5, 0
 228  [2, 9, 13, 31]           SRLI 9, 13, 31
 229  [3, 9, 0, 224]           BR 9, 0, 224
 230  [0, 13, 0, 0]            ADDI 13, 0, 0
 231  [17, 8, 12, 5]           SLTU 8, 12, 5
 232  [14, 12, 12, 8]          SLL 12, 12, 8
 233  [12, 8, 8, 127]          XORI 8, 8, 127
 234  [0, 14, 0, 27]           ADDI 14, 0, 27
 235  [16, 13, 13, 1]          SLLI 13, 13, 1
 236  [17, 15, 12, 5]          SLTU 15, 12, 5
 237  [12, 16, 15, 1]          XORI 16, 15, 1
 238  [0, 15, 15, -1]          ADDI 15, 15, -1
 239  [9, 15, 15, 5]           AND 15, 15, 5
 240  [8, 12, 12, 15]          SUB 12, 12, 15
 241  [10, 13, 13, 16]         OR 13, 13, 16
 242  [0, 14, 14, -1]          ADDI 14, 14, -1
 243  [16, 12, 12, 1]          SLLI 12, 12, 1
 244  [3, 14, 1, 235]          BR 14, 1, 235
 245  [8, 6, 7, 6]             SUB 6, 7, 6
 246  [20, 6, 6, 8]            ADD 6, 6, 8
 247  [19, 5, 12, 0]           SNEZ 5, 12, 0
 248  [10, 5, 13, 5]           OR 5, 13, 5
 249  [3, 6, 0, 258]           BR 6, 0, 258
 250  [2, 9, 6, 31]            SRLI 9, 6, 31
 251  [3, 9, 1, 258]           BR 9, 1, 258
 252  [0, 7, 0, 255]           ADDI 7, 0, 255
 253  [17, 9, 6, 7]            SLTU 9, 6, 7
 254  [3, 9, 1, 293]           BR 9, 1, 293
 255  [0, 5, 0, 2139095040]    ADDI 5, 0, 2139095040
 256  [10, 4, 4, 5]            OR 4, 4, 5
 257  [5, 1]                   JREG 1
 258  [0, 7, 0, 1]             ADDI 7, 0, 1
 259  [8, 7, 7, 6]             SUB 7, 7, 6
 260  [0, 8, 0, 64]            ADDI 8, 0, 64
 261  [17, 9, 7, 8]            SLTU 9, 7, 8
 262  [3, 9, 1, 265]           BR 9, 1, 265
 263  [19, 5, 5, 0]            SNEZ 5, 5, 0
 264  [4, 0, 292]              LINK 0, 292
 265  [15, 8, 5, 7]            SRL 8, 5, 7
 266  [0, 7, 7, -32]           ADDI 7, 7, -32
 267  [2, 9, 7, 31]            SRLI 9, 7, 31
 268  [8, 9, 0, 9]             SUB 9, 0, 9
 269  [16, 9, 9, 1]            SLLI 9, 9, 1
 270  [2, 7, 7, 31]            SRLI 7, 7, 31
 271  [10, 7, 7, 9]            OR 7, 7, 9
 272  [9, 7, 7, 8]             AND 7, 7, 8
 273  [0, 8, 6, 31]            ADDI 8, 6, 31
 274  [0, 12, 6, 63]           ADDI 12, 6, 63
 275  [2, 9, 8, 31]            SRLI 9, 8, 31
 276  [3, 9, 1, 279]           BR 9, 1, 279
 277  [14, 6, 5, 8]            SLL 6, 5, 8
 278  [4, 0, 282]              LINK 0, 282
 279  [8, 6, 0, 6]             SUB 6, 0, 6
 280  [2, 13, 5, 1]            SRLI 13, 5, 1
 281  [15, 6, 13, 6]           SRL 6, 13, 6
 282  [14, 5, 5, 12]           SLL 5, 5, 12
 283  [2, 9, 8, 31]            SRLI 9, 8, 31
 284  [8, 9, 0, 9]             SUB 9, 0, 9
 285  [16, 9, 9, 1]            SLLI 9, 9, 1
 286  [2, 8, 8, 31]            SRLI 8, 8, 31
 287  [10, 8, 8, 9]            OR 8, 8, 9
 288  [9, 5, 8, 5]             AND 5, 8, 5
 289  [10, 5, 5, 6]            OR 5, 5, 6
 290  [19, 5, 5, 0]            SNEZ 5, 5, 0
 291  [10, 5, 7, 5]            OR 5, 7, 5
 292  [0, 6, 0, 1]             ADDI 6, 0, 1
 293  [16, 6, 6, 23]           SLLI 6, 6, 23
 294  [1, 7, 5, 7]             ANDI 7, 5, 7
 295  [0, 9, 0, 5]             ADDI 9, 0, 5
 296  [17, 7, 7, 9]            SLTU 7, 7, 9
 297  [12, 7, 7, 1]            XORI 7, 7, 1
 298  [1, 8, 5, 15]            ANDI 8, 5, 15
 299  [0, 8, 8, -12]           ADDI 8, 8, -12
 300  [18, 8, 8, 0]            SEQZ 8, 8, 0
 301  [10, 7, 7, 8]            OR 7, 7, 8
 302  [2, 5, 5, 3]             SRLI 5, 5, 3
 303  [20, 5, 5, 6]            ADD 5, 5, 6
 304  [0, 6, 0, 4286578688]    ADDI 6, 0, 4286578688
 305  [20, 5, 5, 6]            ADD 5, 5, 6
 306  [20, 5, 5, 7]            ADD 5, 5, 7
 307  [10, 4, 5, 4]            OR 4, 5, 4
 308  [5, 1]                   JREG 1
 309  [0, 6, 4, 0]             ADDI 6, 4, 0
 310  [0, 8, 0, 8388608]       ADDI 8, 0, 8388608
 311  [0, 8, 8, -2]            ADDI 8, 8, -2
 312  [0, 5, 0, 2147483648]    ADDI 5, 0, 2147483648
 313  [9, 5, 4, 5]             AND 5, 4, 5
 314  [16, 12, 4, 1]           SLLI 12, 4, 1
 315  [2, 4, 12, 24]           SRLI 4, 12, 24
 316  [0, 7, 8, 1]             ADDI 7, 8, 1
 317  [0, 13, 0, 255]          ADDI 13, 0, 255
 318  [9, 7, 6, 7]             AND 7, 6, 7
 319  [11, 9, 4, 13]           XOR 9, 4, 13
 320  [3, 9, 1, 330]           BR 9, 1, 330
 321  [16, 4, 6, 29]           SLLI 4, 6, 29
 322  [2, 6, 6, 3]             SRLI 6, 6, 3
 323  [19, 7, 7, 0]            SNEZ 7, 7, 0
 324  [16, 7, 7, 19]           SLLI 7, 7, 19
 325  [10, 5, 6, 5]            OR 5, 6, 5
 326  [0, 6, 0, 2146435072]    ADDI 6, 0, 2146435072
 327  [10, 5, 5, 6]            OR 5, 5, 6
 328  [10, 5, 5, 7]            OR 5, 5, 7
 329  [5, 1]                   JREG 1
 330  [3, 12, 0, 346]          BR 12, 0, 346
 331  [3, 4, 1, 339]           BR 4, 1, 339
 332  [0, 4, 0, 1]             ADDI 4, 0, 1
 333  [16, 6, 7, 9]            SLLI 6, 7, 9
 334  [16, 7, 7, 1]            SLLI 7, 7, 1
 335  [0, 4, 4, -1]            ADDI 4, 4, -1
 336  [2, 9, 6, 31]            SRLI 9, 6, 31
 337  [3, 9, 0, 333]           BR 9, 0, 333
 338  [9, 7, 7, 8]             AND 7, 7, 8
 339  [0, 4, 4, 896]           ADDI 4, 4, 896
 340  [16, 6, 4, 20]           SLLI 6, 4, 20
 341  [16, 4, 7, 29]           SLLI 4, 7, 29
 342  [2, 7, 7, 3]             SRLI 7, 7, 3
 343  [10, 6, 6, 7]            OR 6, 6, 7
 344  [10, 5, 6, 5]            OR 5, 6, 5
 345  [5, 1]                   JREG 1
 346  [0, 4, 0, 0]             ADDI 4, 0, 0
 347  [5, 1]                   JREG 1
 348  [0, 8, 5, 0]             ADDI 8, 5, 0
 349  [0, 14, 0, 2147483648]   ADDI 14, 0, 2147483648
 350  [0, 14, 14, -1]          ADDI 14, 14, -1
 351  [9, 5, 5, 14]            AND 5, 5, 14
 352  [9, 13, 7, 14]           AND 13, 7, 14
 353  [0, 12, 4, 0]            ADDI 12, 4, 0
 354  [11, 9, 5, 13]           XOR 9, 5, 13
 355  [3, 9, 0, 358]           BR 9, 0, 358
 356  [17, 13, 5, 13]          SLTU 13, 5, 13
 357  [4, 0, 359]              LINK 0, 359
 358  [17, 13, 12, 6]          SLTU 13, 12, 6
 359  [0, 16, 12, 0]           ADDI 16, 12, 0
 360  [0, 15, 8, 0]            ADDI 15, 8, 0
 361  [0, 4, 6, 0]             ADDI 4, 6, 0
 362  [0, 5, 7, 0]             ADDI 5, 7, 0
 363  [3, 13, 1, 368]          BR 13, 1, 368
 364  [0, 16, 6, 0]            ADDI 16, 6, 0
 365  [0, 15, 7, 0]            ADDI 15, 7, 0
 366  [0, 4, 12, 0]            ADDI 4, 12, 0
 367  [0, 5, 8, 0]             ADDI 5, 8, 0
 368  [9, 18, 5, 14]           AND 18, 5, 14
 369  [2, 13, 18, 20]          SRLI 13, 18, 20
 370  [0, 19, 0, 2047]         ADDI 19, 0, 2047
 371  [9, 17, 15, 14]          AND 17, 15, 14
 372  [17, 9, 13, 19]          SLTU 9, 13, 19
 373  [3, 9, 1, 392]           BR 9, 1, 392
 374  [0, 6, 0, 2146435072]    ADDI 6, 0, 2146435072
 375  [11, 12, 18, 6]          XOR 12, 18, 6
 376  [10, 12, 4, 12]          OR 12, 4, 12
 377  [3, 12, 1, 429]          BR 12, 1, 429
 378  [11, 6, 17, 6]           XOR 6, 17, 6
 379  [10, 6, 16, 6]           OR 6, 16, 6
 380  [19, 6, 6, 0]            SNEZ 6, 6, 0
 381  [11, 7, 7, 8]            XOR 7, 7, 8
 382  [12, 10, 7, 2147483648]  XORI 10, 7, 2147483648
 383  [0, 9, 0, 2147483648]    ADDI 9, 0, 2147483648
 384  [17, 7, 10, 9]           SLTU 7, 10, 9
 385  [12, 7, 7, 1]            XORI 7, 7, 1
 386  [10, 6, 7, 6]            OR 6, 7, 6
 387  [3, 6, 1, 389]           BR 6, 1, 389
 388  [0, 5, 0, 2146959360]    ADDI 5, 0, 2146959360
 389  [8, 6, 0, 6]             SUB 6, 0, 6
 390  [9, 4, 6, 4]             AND 4, 6, 4
 391  [5, 1]                   JREG 1
 392  [10, 19, 16, 17]         OR 19, 16, 17
 393  [3, 19, 0, 432]          BR 19, 0, 432
 394  [0, 6, 0, -1]            ADDI 6, 0, -1
 395  [0, 6, 6, 1]             ADDI 6, 6, 1
 396  [18, 12, 6, 0]           SEQZ 12, 6, 0
 397  [20, 12, 12, 14]         ADD 12, 12, 14
 398  [19, 14, 13, 0]          SNEZ 14, 13, 0
 399  [2, 20, 17, 20]          SRLI 20, 17, 20
 400  [19, 6, 20, 0]           SNEZ 6, 20, 0
 401  [0, 17, 0, 1048576]      ADDI 17, 0, 1048576
 402  [0, 17, 17, -1]          ADDI 17, 17, -1
 403  [9, 18, 5, 17]           AND 18, 5, 17
 404  [9, 15, 15, 17]          AND 15, 15, 17
 405  [16, 6, 6, 20]           SLLI 6, 6, 20
 406  [10, 19, 6, 15]          OR 19, 6, 15
 407  [18, 6, 13, 0]           SEQZ 6, 13, 0
 408  [20, 6, 13, 6]           ADD 6, 13, 6
 409  [18, 15, 20, 0]          SEQZ 15, 20, 0
 410  [20, 20, 20, 15]         ADD 20, 20, 15
 411  [16, 18, 18, 3]          SLLI 18, 18, 3
 412  [16, 14, 14, 23]         SLLI 14, 14, 23
 413  [10, 14, 14, 18]         OR 14, 14, 18
 414  [2, 15, 4, 29]           SRLI 15, 4, 29
 415  [16, 17, 19, 3]          SLLI 17, 19, 3
 416  [2, 18, 16, 29]          SRLI 18, 16, 29
 417  [10, 18, 17, 18]         OR 18, 17, 18
 418  [16, 17, 16, 3]          SLLI 17, 16, 3
 419  [11, 9, 6, 20]           XOR 9, 6, 20
 420  [3, 9, 0, 488]           BR 9, 0, 488
 421  [8, 20, 6, 20]           SUB 20, 6, 20
 422  [0, 21, 0, 64]           ADDI 21, 0, 64
 423  [17, 9, 20, 21]          SLTU 9, 20, 21
 424  [3, 9, 1, 437]           BR 9, 1, 437
 425  [0, 18, 0, 0]            ADDI 18, 0, 0
 426  [10, 16, 16, 19]         OR 16, 16, 19
 427  [19, 17, 16, 0]          SNEZ 17, 16, 0
 428  [4, 0, 488]              LINK 0, 488
 429  [0, 4, 0, 0]             ADDI 4, 0, 0
 430  [0, 5, 0, 2146959360]    ADDI 5, 0, 2146959360
 431  [5, 1]                   JREG 1
 432  [10, 13, 4, 18]          OR 13, 4, 18
 433  [3, 13, 1, 557]          BR 13, 1, 557
 434  [9, 4, 6, 12]            AND 4, 6, 12
 435  [9, 5, 7, 8]             AND 5, 7, 8
 436  [5, 1]                   JREG 1
 437  [0, 2, 2, -16]           ADDI 2, 2, -16
 438  [7, 3, 2, 12]            SW 3, 2, 12
 439  [7, 22, 2, 8]            SW 22, 2, 8
 440  [7, 23, 2, 4]            SW 23, 2, 4
 441  [7, 24, 2, 0]            SW 24, 2, 0
 442  [0, 21, 20, -32]         ADDI 21, 20, -32
 443  [15, 16, 18, 20]         SRL 16, 18, 20
 444  [2, 9, 21, 31]           SRLI 9, 21, 31
 445  [3, 9, 1, 448]           BR 9, 1, 448
 446  [0, 19, 16, 0]           ADDI 19, 16, 0
 447  [4, 0, 453]              LINK 0, 453
 448  [15, 19, 17, 20]         SRL 19, 17, 20
 449  [12, 3, 20, -1]          XORI 3, 20, -1
 450  [16, 22, 18, 1]          SLLI 22, 18, 1
 451  [14, 3, 22, 3]           SLL 3, 22, 3
 452  [10, 19, 19, 3]          OR 19, 19, 3
 453  [2, 9, 21, 31]           SRLI 9, 21, 31
 454  [8, 9, 0, 9]             SUB 9, 0, 9
 455  [16, 9, 9, 1]            SLLI 9, 9, 1
 456  [2, 21, 21, 31]          SRLI 21, 21, 31
 457  [10, 21, 21, 9]          OR 21, 21, 9
 458  [8, 23, 0, 20]           SUB 23, 0, 20
 459  [0, 3, 0, 32]            ADDI 3, 0, 32
 460  [8, 3, 3, 20]            SUB 3, 3, 20
 461  [14, 22, 17, 23]         SLL 22, 17, 23
 462  [2, 9, 3, 31]            SRLI 9, 3, 31
 463  [3, 9, 1, 466]           BR 9, 1, 466
 464  [0, 17, 22, 0]           ADDI 17, 22, 0
 465  [4, 0, 473]              LINK 0, 473
 466  [0, 24, 0, 64]           ADDI 24, 0, 64
 467  [8, 20, 24, 20]          SUB 20, 24, 20
 468  [14, 18, 18, 23]         SLL 18, 18, 23
 469  [12, 20, 20, -1]         XORI 20, 20, -1
 470  [2, 17, 17, 1]           SRLI 17, 17, 1
 471  [15, 17, 17, 20]         SRL 17, 17, 20
 472  [10, 17, 18, 17]         OR 17, 18, 17
 473  [9, 18, 21, 16]          AND 18, 21, 16
 474  [2, 9, 3, 31]            SRLI 9, 3, 31
 475  [8, 9, 0, 9]             SUB 9, 0, 9
 476  [16, 9, 9, 1]            SLLI 9, 9, 1
 477  [2, 3, 3, 31]            SRLI 3, 3, 31
 478  [10, 3, 3, 9]            OR 3, 3, 9
 479  [9, 3, 3, 22]            AND 3, 3, 22
 480  [10, 16, 3, 17]          OR 16, 3, 17
 481  [19, 16, 16, 0]          SNEZ 16, 16, 0
 482  [10, 17, 19, 16]         OR 17, 19, 16
 483  [6, 3, 2, 12]            LW 3, 2, 12
 484  [6, 22, 2, 8]            LW 22, 2, 8
 485  [6, 23, 2, 4]            LW 23, 2, 4
 486  [6, 24, 2, 0]            LW 24, 2, 0
 487  [0, 2, 2, 16]            ADDI 2, 2, 16
 488  [9, 5, 5, 12]            AND 5, 5, 12
 489  [10, 12, 14, 15]         OR 12, 14, 15
 490  [11, 7, 7, 8]            XOR 7, 7, 8
 491  [16, 4, 4, 3]            SLLI 4, 4, 3
 492  [2, 9, 7, 31]            SRLI 9, 7, 31
 493  [3, 9, 1, 515]           BR 9, 1, 515
 494  [20, 4, 17, 4]           ADD 4, 17, 4
 495  [17, 7, 4, 17]           SLTU 7, 4, 17
 496  [20, 12, 18, 12]         ADD 12, 18, 12
 497  [20, 7, 12, 7]           ADD 7, 12, 7
 498  [2, 8, 7, 24]            SRLI 8, 7, 24
 499  [3, 8, 0, 538]           BR 8, 0, 538
 500  [2, 4, 4, 1]             SRLI 4, 4, 1
 501  [16, 12, 7, 31]          SLLI 12, 7, 31
 502  [2, 8, 7, 1]             SRLI 8, 7, 1
 503  [1, 7, 17, 1]            ANDI 7, 17, 1
 504  [10, 4, 4, 7]            OR 4, 4, 7
 505  [10, 4, 4, 12]           OR 4, 4, 12
 506  [0, 6, 6, 1]             ADDI 6, 6, 1
 507  [0, 12, 0, 2047]         ADDI 12, 0, 2047
 508  [0, 7, 8, 0]             ADDI 7, 8, 0
 509  [17, 9, 6, 12]           SLTU 9, 6, 12
 510  [3, 9, 1, 538]           BR 9, 1, 538
 511  [0, 4, 0, 0]             ADDI 4, 0, 0
 512  [0, 6, 0, 2146435072]    ADDI 6, 0, 2146435072
 513  [10, 5, 5, 6]            OR 5, 5, 6
 514  [5, 1]                   JREG 1
 515  [17, 7, 4, 17]           SLTU 7, 4, 17
 516  [8, 8, 12, 18]           SUB 8, 12, 18
 517  [8, 7, 8, 7]             SUB 7, 8, 7
 518  [8, 4, 4, 17]            SUB 4, 4, 17
 519  [10, 8, 4, 7]            OR 8, 4, 7
 520  [3, 8, 0, 558]           BR 8, 0, 558
 521  [0, 8, 0, 2]             ADDI 8, 0, 2
 522  [17, 9, 13, 8]           SLTU 9, 13, 8
 523  [3, 9, 1, 538]           BR 9, 1, 538
 524  [2, 8, 7, 23]            SRLI 8, 7, 23
 525  [3, 8, 1, 538]           BR 8, 1, 538
 526  [0, 12, 0, 2]            ADDI 12, 0, 2
 527  [2, 8, 4, 31]            SRLI 8, 4, 31
 528  [16, 13, 7, 1]           SLLI 13, 7, 1
 529  [10, 8, 13, 8]           OR 8, 13, 8
 530  [0, 6, 6, -1]            ADDI 6, 6, -1
 531  [16, 4, 4, 1]            SLLI 4, 4, 1
 532  [17, 9, 6, 12]           SLTU 9, 6, 12
 533  [3, 9, 1, 507]           BR 9, 1, 507
 534  [2, 13, 7, 22]           SRLI 13, 7, 22
 535  [0, 7, 8, 0]             ADDI 7, 8, 0
 536  [3, 13, 0, 527]          BR 13, 0, 527
 537  [4, 0, 507]              LINK 0, 507
 538  [0, 6, 6, -1]            ADDI 6, 6, -1
 539  [16, 6, 6, 20]           SLLI 6, 6, 20
 540  [1, 12, 4, 7]            ANDI 12, 4, 7
 541  [0, 8, 0, 1]             ADDI 8, 0, 1
 542  [0, 13, 0, 4]            ADDI 13, 0, 4
 543  [2, 4, 4, 3]             SRLI 4, 4, 3
 544  [17, 9, 13, 12]          SLTU 9, 13, 12
 545  [3, 9, 1, 549]           BR 9, 1, 549
 546  [0, 12, 12, -4]          ADDI 12, 12, -4
 547  [18, 8, 12, 0]           SEQZ 8, 12, 0
 548  [9, 8, 4, 8]             AND 8, 4, 8
 549  [16, 12, 7, 29]          SLLI 12, 7, 29
 550  [10, 12, 4, 12]          OR 12, 4, 12
 551  [2, 7, 7, 3]             SRLI 7, 7, 3
 552  [20, 6, 6, 7]            ADD 6, 6, 7
 553  [20, 4, 12, 8]           ADD 4, 12, 8
 554  [17, 7, 4, 12]           SLTU 7, 4, 12
 555  [20, 6, 6, 7]            ADD 6, 6, 7
 556  [10, 5, 6, 5]            OR 5, 6, 5
 557  [5, 1]                   JREG 1
 558  [0, 4, 0, 0]             ADDI 4, 0, 0
 559  [0, 5, 0, 0]             ADDI 5, 0, 0
 560  [5, 1]                   JREG 1
 561  [0, 6, 4, 0]             ADDI 6, 4, 0
 562  [0, 4, 0, 0]             ADDI 4, 0, 0
 563  [2, 9, 5, 31]            SRLI 9, 5, 31
 564  [3, 9, 1, 589]           BR 9, 1, 589
 565  [16, 7, 5, 1]            SLLI 7, 5, 1
 566  [2, 7, 7, 21]            SRLI 7, 7, 21
 567  [0, 8, 0, 1023]          ADDI 8, 0, 1023
 568  [17, 9, 7, 8]            SLTU 9, 7, 8
 569  [3, 9, 1, 589]           BR 9, 1, 589
 570  [0, 8, 0, 1054]          ADDI 8, 0, 1054
 571  [0, 4, 0, -1]            ADDI 4, 0, -1
 572  [17, 9, 8, 7]            SLTU 9, 8, 7
 573  [3, 9, 1, 589]           BR 9, 1, 589
 574  [0, 4, 0, 1048576]       ADDI 4, 0, 1048576
 575  [0, 8, 4, -1]            ADDI 8, 4, -1
 576  [9, 5, 5, 8]             AND 5, 5, 8
 577  [19, 4, 6, 0]            SNEZ 4, 6, 0
 578  [20, 5, 5, 4]            ADD 5, 5, 4
 579  [0, 4, 6, -1]            ADDI 4, 6, -1
 580  [0, 4, 4, 1]             ADDI 4, 4, 1
 581  [18, 6, 4, 0]            SEQZ 6, 4, 0
 582  [20, 8, 6, 8]            ADD 8, 6, 8
 583  [0, 6, 0, 1043]          ADDI 6, 0, 1043
 584  [8, 6, 6, 7]             SUB 6, 6, 7
 585  [20, 5, 5, 8]            ADD 5, 5, 8
 586  [2, 9, 6, 31]            SRLI 9, 6, 31
 587  [3, 9, 1, 590]           BR 9, 1, 590
 588  [15, 4, 5, 6]            SRL 4, 5, 6
 589  [5, 1]                   JREG 1
 590  [0, 6, 0, 1075]          ADDI 6, 0, 1075
 591  [8, 6, 6, 7]             SUB 6, 6, 7
 592  [12, 7, 6, -1]           XORI 7, 6, -1
 593  [16, 5, 5, 1]            SLLI 5, 5, 1
 594  [14, 5, 5, 7]            SLL 5, 5, 7
 595  [15, 4, 4, 6]            SRL 4, 4, 6
 596  [10, 4, 4, 5]            OR 4, 4, 5
 597  [5, 1]                   JREG 1
```

<a id="listing-4"></a>
### Compiled listing 4

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [0, 6, 0, 0]             ADDI 6, 0, 0
  13  [3, 5, 0, 19]            BR 5, 0, 19
  14  [0, 5, 5, -1]            ADDI 5, 5, -1
  15  [20, 6, 6, 4]            ADD 6, 6, 4
  16  [16, 7, 4, 1]            SLLI 7, 4, 1
  17  [11, 4, 7, 4]            XOR 4, 7, 4
  18  [3, 5, 1, 14]            BR 5, 1, 14
  19  [0, 4, 6, 0]             ADDI 4, 6, 0
  20  [5, 1]                   JREG 1
```

<a id="listing-5"></a>
### Compiled listing 5

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [0, 2, 2, -16]           ADDI 2, 2, -16
  13  [7, 0, 2, 12]            SW 0, 2, 12
  14  [3, 5, 0, 22]            BR 5, 0, 22
  15  [6, 6, 2, 12]            LW 6, 2, 12
  16  [0, 5, 5, -1]            ADDI 5, 5, -1
  17  [20, 6, 6, 4]            ADD 6, 6, 4
  18  [7, 6, 2, 12]            SW 6, 2, 12
  19  [16, 6, 4, 1]            SLLI 6, 4, 1
  20  [11, 4, 6, 4]            XOR 4, 6, 4
  21  [3, 5, 1, 15]            BR 5, 1, 15
  22  [6, 4, 2, 12]            LW 4, 2, 12
  23  [0, 2, 2, 16]            ADDI 2, 2, 16
  24  [5, 1]                   JREG 1
```

<a id="listing-6"></a>
### Compiled listing 6

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [0, 6, 0, 1]             ADDI 6, 0, 1
  13  [3, 5, 0, 15]            BR 5, 0, 15
  14  [0, 6, 0, 100]           ADDI 6, 0, 100
  15  [0, 2, 2, -400]          ADDI 2, 2, -400
  16  [0, 7, 0, 0]             ADDI 7, 0, 0
  17  [0, 8, 2, 0]             ADDI 8, 2, 0
  18  [0, 12, 0, 99]           ADDI 12, 0, 99
  19  [4, 0, 24]               LINK 0, 24
  20  [0, 7, 7, 1]             ADDI 7, 7, 1
  21  [7, 14, 13, 0]           SW 14, 13, 0
  22  [11, 9, 7, 6]            XOR 9, 7, 6
  23  [3, 9, 0, 38]            BR 9, 0, 38
  24  [16, 13, 7, 2]           SLLI 13, 7, 2
  25  [20, 13, 8, 13]          ADD 13, 8, 13
  26  [7, 7, 13, 0]            SW 7, 13, 0
  27  [6, 14, 13, 0]           LW 14, 13, 0
  28  [0, 15, 0, 0]            ADDI 15, 0, 0
  29  [0, 16, 15, 0]           ADDI 16, 15, 0
  30  [20, 14, 14, 4]          ADD 14, 14, 4
  31  [16, 15, 4, 1]           SLLI 15, 4, 1
  32  [11, 4, 15, 4]           XOR 4, 15, 4
  33  [3, 5, 1, 20]            BR 5, 1, 20
  34  [0, 15, 16, 1]           ADDI 15, 16, 1
  35  [17, 9, 16, 12]          SLTU 9, 16, 12
  36  [3, 9, 1, 29]            BR 9, 1, 29
  37  [4, 0, 20]               LINK 0, 20
  38  [0, 4, 0, 0]             ADDI 4, 0, 0
  39  [16, 6, 6, 2]            SLLI 6, 6, 2
  40  [0, 5, 2, 0]             ADDI 5, 2, 0
  41  [20, 6, 5, 6]            ADD 6, 5, 6
  42  [0, 7, 0, 1]             ADDI 7, 0, 1
  43  [6, 8, 5, 0]             LW 8, 5, 0
  44  [0, 9, 8, 0]             ADDI 9, 8, 0
  45  [0, 10, 7, 0]            ADDI 10, 7, 0
  46  [0, 8, 0, 0]             ADDI 8, 0, 0
  47  [3, 10, 0, 54]           BR 10, 0, 54
  48  [1, 11, 10, 1]           ANDI 11, 10, 1
  49  [3, 11, 0, 51]           BR 11, 0, 51
  50  [20, 8, 8, 9]            ADD 8, 8, 9
  51  [20, 9, 9, 9]            ADD 9, 9, 9
  52  [2, 10, 10, 1]           SRLI 10, 10, 1
  53  [4, 0, 47]               LINK 0, 47
  54  [20, 4, 8, 4]            ADD 4, 8, 4
  55  [0, 5, 5, 4]             ADDI 5, 5, 4
  56  [0, 7, 7, 1]             ADDI 7, 7, 1
  57  [11, 9, 5, 6]            XOR 9, 5, 6
  58  [3, 9, 1, 43]            BR 9, 1, 43
  59  [0, 2, 2, 400]           ADDI 2, 2, 400
  60  [5, 1]                   JREG 1
```

<a id="listing-7"></a>
### Compiled listing 7

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [0, 2, 2, -32]           ADDI 2, 2, -32
  13  [7, 4, 2, 0]             SW 4, 2, 0
  14  [0, 6, 4, 1]             ADDI 6, 4, 1
  15  [7, 6, 2, 4]             SW 6, 2, 4
  16  [0, 6, 4, 2]             ADDI 6, 4, 2
  17  [7, 6, 2, 8]             SW 6, 2, 8
  18  [0, 6, 4, 3]             ADDI 6, 4, 3
  19  [7, 6, 2, 12]            SW 6, 2, 12
  20  [0, 6, 4, 4]             ADDI 6, 4, 4
  21  [7, 6, 2, 16]            SW 6, 2, 16
  22  [0, 6, 4, 5]             ADDI 6, 4, 5
  23  [7, 6, 2, 20]            SW 6, 2, 20
  24  [0, 6, 4, 6]             ADDI 6, 4, 6
  25  [7, 6, 2, 24]            SW 6, 2, 24
  26  [0, 6, 4, 7]             ADDI 6, 4, 7
  27  [7, 6, 2, 28]            SW 6, 2, 28
  28  [6, 16, 2, 0]            LW 16, 2, 0
  29  [6, 15, 2, 4]            LW 15, 2, 4
  30  [6, 14, 2, 8]            LW 14, 2, 8
  31  [6, 13, 2, 12]           LW 13, 2, 12
  32  [6, 12, 2, 16]           LW 12, 2, 16
  33  [6, 8, 2, 20]            LW 8, 2, 20
  34  [6, 7, 2, 24]            LW 7, 2, 24
  35  [6, 6, 2, 28]            LW 6, 2, 28
  36  [3, 5, 0, 49]            BR 5, 0, 49
  37  [20, 16, 16, 4]          ADD 16, 16, 4
  38  [20, 15, 15, 4]          ADD 15, 15, 4
  39  [20, 14, 14, 4]          ADD 14, 14, 4
  40  [20, 13, 13, 4]          ADD 13, 13, 4
  41  [20, 12, 12, 4]          ADD 12, 12, 4
  42  [20, 8, 8, 4]            ADD 8, 8, 4
  43  [20, 7, 7, 4]            ADD 7, 7, 4
  44  [20, 6, 6, 4]            ADD 6, 6, 4
  45  [16, 17, 4, 1]           SLLI 17, 4, 1
  46  [0, 5, 5, -1]            ADDI 5, 5, -1
  47  [11, 4, 17, 4]           XOR 4, 17, 4
  48  [3, 5, 1, 37]            BR 5, 1, 37
  49  [0, 4, 0, 0]             ADDI 4, 0, 0
  50  [7, 16, 2, 0]            SW 16, 2, 0
  51  [7, 15, 2, 4]            SW 15, 2, 4
  52  [7, 14, 2, 8]            SW 14, 2, 8
  53  [7, 13, 2, 12]           SW 13, 2, 12
  54  [7, 12, 2, 16]           SW 12, 2, 16
  55  [7, 8, 2, 20]            SW 8, 2, 20
  56  [7, 7, 2, 24]            SW 7, 2, 24
  57  [7, 6, 2, 28]            SW 6, 2, 28
  58  [0, 5, 0, 1]             ADDI 5, 0, 1
  59  [0, 6, 2, 0]             ADDI 6, 2, 0
  60  [0, 7, 0, 9]             ADDI 7, 0, 9
  61  [6, 8, 6, 0]             LW 8, 6, 0
  62  [0, 9, 8, 0]             ADDI 9, 8, 0
  63  [0, 10, 5, 0]            ADDI 10, 5, 0
  64  [0, 8, 0, 0]             ADDI 8, 0, 0
  65  [3, 10, 0, 72]           BR 10, 0, 72
  66  [1, 11, 10, 1]           ANDI 11, 10, 1
  67  [3, 11, 0, 69]           BR 11, 0, 69
  68  [20, 8, 8, 9]            ADD 8, 8, 9
  69  [20, 9, 9, 9]            ADD 9, 9, 9
  70  [2, 10, 10, 1]           SRLI 10, 10, 1
  71  [4, 0, 65]               LINK 0, 65
  72  [20, 4, 8, 4]            ADD 4, 8, 4
  73  [0, 5, 5, 1]             ADDI 5, 5, 1
  74  [0, 6, 6, 4]             ADDI 6, 6, 4
  75  [11, 9, 5, 7]            XOR 9, 5, 7
  76  [3, 9, 1, 61]            BR 9, 1, 61
  77  [0, 2, 2, 32]            ADDI 2, 2, 32
  78  [5, 1]                   JREG 1
```

<a id="listing-8"></a>
### Compiled listing 8

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [9, 4, 5, 4]             AND 4, 5, 4
  13  [5, 1]                   JREG 1
```

<a id="listing-9"></a>
### Compiled listing 9

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [10, 4, 5, 4]            OR 4, 5, 4
  13  [5, 1]                   JREG 1
```

<a id="listing-10"></a>
### Compiled listing 10

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [11, 4, 5, 4]            XOR 4, 5, 4
  13  [5, 1]                   JREG 1
```

<a id="listing-11"></a>
### Compiled listing 11

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [0, 2, 2, -16]           ADDI 2, 2, -16
  13  [7, 0, 2, 12]            SW 0, 2, 12
  14  [3, 5, 0, 20]            BR 5, 0, 20
  15  [0, 5, 5, -1]            ADDI 5, 5, -1
  16  [24, 4, 2, 12]           ADDM 4, 2, 12
  17  [16, 6, 4, 1]            SLLI 6, 4, 1
  18  [11, 4, 6, 4]            XOR 4, 6, 4
  19  [3, 5, 1, 15]            BR 5, 1, 15
  20  [6, 4, 2, 12]            LW 4, 2, 12
  21  [0, 2, 2, 16]            ADDI 2, 2, 16
  22  [5, 1]                   JREG 1
```

<a id="listing-12"></a>
### Compiled listing 12

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [0, 6, 0, 1]             ADDI 6, 0, 1
  13  [3, 5, 0, 15]            BR 5, 0, 15
  14  [0, 6, 0, 100]           ADDI 6, 0, 100
  15  [0, 2, 2, -400]          ADDI 2, 2, -400
  16  [0, 7, 0, 0]             ADDI 7, 0, 0
  17  [0, 8, 2, 0]             ADDI 8, 2, 0
  18  [0, 12, 0, 99]           ADDI 12, 0, 99
  19  [4, 0, 23]               LINK 0, 23
  20  [0, 7, 7, 1]             ADDI 7, 7, 1
  21  [11, 9, 7, 6]            XOR 9, 7, 6
  22  [3, 9, 0, 36]            BR 9, 0, 36
  23  [0, 14, 0, 0]            ADDI 14, 0, 0
  24  [16, 13, 7, 2]           SLLI 13, 7, 2
  25  [20, 13, 8, 13]          ADD 13, 8, 13
  26  [7, 7, 13, 0]            SW 7, 13, 0
  27  [24, 4, 13, 0]           ADDM 4, 13, 0
  28  [0, 15, 14, 0]           ADDI 15, 14, 0
  29  [16, 14, 4, 1]           SLLI 14, 4, 1
  30  [11, 4, 14, 4]           XOR 4, 14, 4
  31  [3, 5, 1, 20]            BR 5, 1, 20
  32  [0, 14, 15, 1]           ADDI 14, 15, 1
  33  [17, 9, 15, 12]          SLTU 9, 15, 12
  34  [3, 9, 1, 27]            BR 9, 1, 27
  35  [4, 0, 20]               LINK 0, 20
  36  [0, 4, 0, 0]             ADDI 4, 0, 0
  37  [16, 6, 6, 2]            SLLI 6, 6, 2
  38  [0, 5, 2, 0]             ADDI 5, 2, 0
  39  [20, 6, 5, 6]            ADD 6, 5, 6
  40  [0, 7, 0, 1]             ADDI 7, 0, 1
  41  [6, 8, 5, 0]             LW 8, 5, 0
  42  [0, 9, 8, 0]             ADDI 9, 8, 0
  43  [0, 10, 7, 0]            ADDI 10, 7, 0
  44  [0, 8, 0, 0]             ADDI 8, 0, 0
  45  [3, 10, 0, 52]           BR 10, 0, 52
  46  [1, 11, 10, 1]           ANDI 11, 10, 1
  47  [3, 11, 0, 49]           BR 11, 0, 49
  48  [20, 8, 8, 9]            ADD 8, 8, 9
  49  [20, 9, 9, 9]            ADD 9, 9, 9
  50  [2, 10, 10, 1]           SRLI 10, 10, 1
  51  [4, 0, 45]               LINK 0, 45
  52  [20, 4, 8, 4]            ADD 4, 8, 4
  53  [0, 5, 5, 4]             ADDI 5, 5, 4
  54  [0, 7, 7, 1]             ADDI 7, 7, 1
  55  [11, 9, 5, 6]            XOR 9, 5, 6
  56  [3, 9, 1, 41]            BR 9, 1, 41
  57  [0, 2, 2, 400]           ADDI 2, 2, 400
  58  [5, 1]                   JREG 1
```

<a id="listing-13"></a>
### Compiled listing 13

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [0, 2, 2, -32]           ADDI 2, 2, -32
  13  [7, 4, 2, 0]             SW 4, 2, 0
  14  [0, 6, 4, 1]             ADDI 6, 4, 1
  15  [7, 6, 2, 4]             SW 6, 2, 4
  16  [0, 6, 4, 2]             ADDI 6, 4, 2
  17  [7, 6, 2, 8]             SW 6, 2, 8
  18  [0, 6, 4, 3]             ADDI 6, 4, 3
  19  [7, 6, 2, 12]            SW 6, 2, 12
  20  [0, 6, 4, 4]             ADDI 6, 4, 4
  21  [7, 6, 2, 16]            SW 6, 2, 16
  22  [0, 6, 4, 5]             ADDI 6, 4, 5
  23  [7, 6, 2, 20]            SW 6, 2, 20
  24  [0, 6, 4, 6]             ADDI 6, 4, 6
  25  [7, 6, 2, 24]            SW 6, 2, 24
  26  [0, 6, 4, 7]             ADDI 6, 4, 7
  27  [7, 6, 2, 28]            SW 6, 2, 28
  28  [3, 5, 0, 49]            BR 5, 0, 49
  29  [0, 6, 2, 4]             ADDI 6, 2, 4
  30  [0, 7, 2, 8]             ADDI 7, 2, 8
  31  [0, 8, 2, 12]            ADDI 8, 2, 12
  32  [0, 12, 2, 16]           ADDI 12, 2, 16
  33  [0, 13, 2, 20]           ADDI 13, 2, 20
  34  [0, 14, 2, 24]           ADDI 14, 2, 24
  35  [0, 15, 2, 28]           ADDI 15, 2, 28
  36  [0, 16, 2, 0]            ADDI 16, 2, 0
  37  [24, 4, 16, 0]           ADDM 4, 16, 0
  38  [24, 4, 6, 0]            ADDM 4, 6, 0
  39  [24, 4, 7, 0]            ADDM 4, 7, 0
  40  [24, 4, 8, 0]            ADDM 4, 8, 0
  41  [24, 4, 12, 0]           ADDM 4, 12, 0
  42  [24, 4, 13, 0]           ADDM 4, 13, 0
  43  [24, 4, 14, 0]           ADDM 4, 14, 0
  44  [24, 4, 15, 0]           ADDM 4, 15, 0
  45  [16, 17, 4, 1]           SLLI 17, 4, 1
  46  [0, 5, 5, -1]            ADDI 5, 5, -1
  47  [11, 4, 17, 4]           XOR 4, 17, 4
  48  [3, 5, 1, 37]            BR 5, 1, 37
  49  [0, 4, 0, 0]             ADDI 4, 0, 0
  50  [0, 5, 0, 1]             ADDI 5, 0, 1
  51  [0, 6, 2, 0]             ADDI 6, 2, 0
  52  [0, 7, 0, 9]             ADDI 7, 0, 9
  53  [6, 8, 6, 0]             LW 8, 6, 0
  54  [0, 9, 8, 0]             ADDI 9, 8, 0
  55  [0, 10, 5, 0]            ADDI 10, 5, 0
  56  [0, 8, 0, 0]             ADDI 8, 0, 0
  57  [3, 10, 0, 64]           BR 10, 0, 64
  58  [1, 11, 10, 1]           ANDI 11, 10, 1
  59  [3, 11, 0, 61]           BR 11, 0, 61
  60  [20, 8, 8, 9]            ADD 8, 8, 9
  61  [20, 9, 9, 9]            ADD 9, 9, 9
  62  [2, 10, 10, 1]           SRLI 10, 10, 1
  63  [4, 0, 57]               LINK 0, 57
  64  [20, 4, 8, 4]            ADD 4, 8, 4
  65  [0, 5, 5, 1]             ADDI 5, 5, 1
  66  [0, 6, 6, 4]             ADDI 6, 6, 4
  67  [11, 9, 5, 7]            XOR 9, 5, 7
  68  [3, 9, 1, 53]            BR 9, 1, 53
  69  [0, 2, 2, 32]            ADDI 2, 2, 32
  70  [5, 1]                   JREG 1
```

<a id="listing-14"></a>
### Compiled listing 14

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [0, 6, 0, 1]             ADDI 6, 0, 1
  13  [3, 5, 0, 15]            BR 5, 0, 15
  14  [0, 6, 0, 100]           ADDI 6, 0, 100
  15  [0, 2, 2, -400]          ADDI 2, 2, -400
  16  [0, 7, 0, 0]             ADDI 7, 0, 0
  17  [0, 8, 2, 0]             ADDI 8, 2, 0
  18  [0, 12, 0, 99]           ADDI 12, 0, 99
  19  [4, 0, 23]               LINK 0, 23
  20  [0, 7, 7, 1]             ADDI 7, 7, 1
  21  [11, 9, 7, 6]            XOR 9, 7, 6
  22  [3, 9, 0, 37]            BR 9, 0, 37
  23  [16, 13, 7, 2]           SLLI 13, 7, 2
  24  [20, 13, 8, 13]          ADD 13, 8, 13
  25  [7, 7, 13, 0]            SW 7, 13, 0
  26  [24, 0, 13]              MBIND 0, 13
  27  [0, 13, 0, 0]            ADDI 13, 0, 0
  28  [27, 0, 4]               MADD 0, 4
  29  [0, 14, 13, 0]           ADDI 14, 13, 0
  30  [16, 13, 4, 1]           SLLI 13, 4, 1
  31  [11, 4, 13, 4]           XOR 4, 13, 4
  32  [3, 5, 1, 20]            BR 5, 1, 20
  33  [0, 13, 14, 1]           ADDI 13, 14, 1
  34  [17, 9, 14, 12]          SLTU 9, 14, 12
  35  [3, 9, 1, 28]            BR 9, 1, 28
  36  [4, 0, 20]               LINK 0, 20
  37  [0, 4, 0, 0]             ADDI 4, 0, 0
  38  [16, 6, 6, 2]            SLLI 6, 6, 2
  39  [0, 5, 2, 0]             ADDI 5, 2, 0
  40  [20, 6, 5, 6]            ADD 6, 5, 6
  41  [0, 7, 0, 1]             ADDI 7, 0, 1
  42  [6, 8, 5, 0]             LW 8, 5, 0
  43  [0, 9, 8, 0]             ADDI 9, 8, 0
  44  [0, 10, 7, 0]            ADDI 10, 7, 0
  45  [0, 8, 0, 0]             ADDI 8, 0, 0
  46  [3, 10, 0, 53]           BR 10, 0, 53
  47  [1, 11, 10, 1]           ANDI 11, 10, 1
  48  [3, 11, 0, 50]           BR 11, 0, 50
  49  [20, 8, 8, 9]            ADD 8, 8, 9
  50  [20, 9, 9, 9]            ADD 9, 9, 9
  51  [2, 10, 10, 1]           SRLI 10, 10, 1
  52  [4, 0, 46]               LINK 0, 46
  53  [20, 4, 8, 4]            ADD 4, 8, 4
  54  [0, 5, 5, 4]             ADDI 5, 5, 4
  55  [0, 7, 7, 1]             ADDI 7, 7, 1
  56  [11, 9, 5, 6]            XOR 9, 5, 6
  57  [3, 9, 1, 42]            BR 9, 1, 42
  58  [0, 2, 2, 400]           ADDI 2, 2, 400
  59  [5, 1]                   JREG 1
```

<a id="listing-15"></a>
### Compiled listing 15

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [0, 2, 2, -32]           ADDI 2, 2, -32
  13  [7, 4, 2, 0]             SW 4, 2, 0
  14  [0, 6, 4, 1]             ADDI 6, 4, 1
  15  [0, 7, 2, 4]             ADDI 7, 2, 4
  16  [7, 6, 2, 4]             SW 6, 2, 4
  17  [0, 6, 4, 2]             ADDI 6, 4, 2
  18  [0, 8, 2, 8]             ADDI 8, 2, 8
  19  [7, 6, 2, 8]             SW 6, 2, 8
  20  [0, 6, 4, 3]             ADDI 6, 4, 3
  21  [0, 12, 2, 12]           ADDI 12, 2, 12
  22  [7, 6, 2, 12]            SW 6, 2, 12
  23  [0, 6, 4, 4]             ADDI 6, 4, 4
  24  [0, 13, 2, 16]           ADDI 13, 2, 16
  25  [7, 6, 2, 16]            SW 6, 2, 16
  26  [0, 6, 4, 5]             ADDI 6, 4, 5
  27  [0, 14, 2, 20]           ADDI 14, 2, 20
  28  [7, 6, 2, 20]            SW 6, 2, 20
  29  [0, 6, 4, 6]             ADDI 6, 4, 6
  30  [0, 15, 2, 24]           ADDI 15, 2, 24
  31  [7, 6, 2, 24]            SW 6, 2, 24
  32  [0, 6, 4, 7]             ADDI 6, 4, 7
  33  [0, 16, 2, 28]           ADDI 16, 2, 28
  34  [7, 6, 2, 28]            SW 6, 2, 28
  35  [0, 6, 2, 0]             ADDI 6, 2, 0
  36  [24, 0, 6]               MBIND 0, 6
  37  [24, 1, 7]               MBIND 1, 7
  38  [24, 2, 8]               MBIND 2, 8
  39  [24, 3, 12]              MBIND 3, 12
  40  [24, 4, 13]              MBIND 4, 13
  41  [24, 5, 14]              MBIND 5, 14
  42  [24, 6, 15]              MBIND 6, 15
  43  [24, 7, 16]              MBIND 7, 16
  44  [3, 5, 0, 57]            BR 5, 0, 57
  45  [27, 0, 4]               MADD 0, 4
  46  [27, 1, 4]               MADD 1, 4
  47  [27, 2, 4]               MADD 2, 4
  48  [27, 3, 4]               MADD 3, 4
  49  [27, 4, 4]               MADD 4, 4
  50  [27, 5, 4]               MADD 5, 4
  51  [27, 6, 4]               MADD 6, 4
  52  [27, 7, 4]               MADD 7, 4
  53  [16, 7, 4, 1]            SLLI 7, 4, 1
  54  [0, 5, 5, -1]            ADDI 5, 5, -1
  55  [11, 4, 7, 4]            XOR 4, 7, 4
  56  [3, 5, 1, 45]            BR 5, 1, 45
  57  [0, 4, 0, 0]             ADDI 4, 0, 0
  58  [0, 5, 0, 1]             ADDI 5, 0, 1
  59  [0, 7, 0, 9]             ADDI 7, 0, 9
  60  [6, 8, 6, 0]             LW 8, 6, 0
  61  [0, 9, 8, 0]             ADDI 9, 8, 0
  62  [0, 10, 5, 0]            ADDI 10, 5, 0
  63  [0, 8, 0, 0]             ADDI 8, 0, 0
  64  [3, 10, 0, 71]           BR 10, 0, 71
  65  [1, 11, 10, 1]           ANDI 11, 10, 1
  66  [3, 11, 0, 68]           BR 11, 0, 68
  67  [20, 8, 8, 9]            ADD 8, 8, 9
  68  [20, 9, 9, 9]            ADD 9, 9, 9
  69  [2, 10, 10, 1]           SRLI 10, 10, 1
  70  [4, 0, 64]               LINK 0, 64
  71  [20, 4, 8, 4]            ADD 4, 8, 4
  72  [0, 5, 5, 1]             ADDI 5, 5, 1
  73  [0, 6, 6, 4]             ADDI 6, 6, 4
  74  [11, 9, 5, 7]            XOR 9, 5, 7
  75  [3, 9, 1, 60]            BR 9, 1, 60
  76  [0, 2, 2, 32]            ADDI 2, 2, 32
  77  [5, 1]                   JREG 1
```

<a id="listing-16"></a>
### Compiled listing 16

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [0, 6, 0, 1]             ADDI 6, 0, 1
  13  [3, 5, 0, 15]            BR 5, 0, 15
  14  [0, 6, 0, 100]           ADDI 6, 0, 100
  15  [0, 2, 2, -400]          ADDI 2, 2, -400
  16  [0, 7, 0, 0]             ADDI 7, 0, 0
  17  [0, 8, 2, 0]             ADDI 8, 2, 0
  18  [0, 12, 0, 99]           ADDI 12, 0, 99
  19  [4, 0, 24]               LINK 0, 24
  20  [28, 0]                  MFLUSH 0
  21  [0, 7, 7, 1]             ADDI 7, 7, 1
  22  [11, 9, 7, 6]            XOR 9, 7, 6
  23  [3, 9, 0, 38]            BR 9, 0, 38
  24  [16, 13, 7, 2]           SLLI 13, 7, 2
  25  [20, 13, 8, 13]          ADD 13, 8, 13
  26  [7, 7, 13, 0]            SW 7, 13, 0
  27  [24, 0, 13]              MBIND 0, 13
  28  [0, 13, 0, 0]            ADDI 13, 0, 0
  29  [27, 0, 4]               MADD 0, 4
  30  [0, 14, 13, 0]           ADDI 14, 13, 0
  31  [16, 13, 4, 1]           SLLI 13, 4, 1
  32  [11, 4, 13, 4]           XOR 4, 13, 4
  33  [3, 5, 1, 20]            BR 5, 1, 20
  34  [0, 13, 14, 1]           ADDI 13, 14, 1
  35  [17, 9, 14, 12]          SLTU 9, 14, 12
  36  [3, 9, 1, 29]            BR 9, 1, 29
  37  [4, 0, 20]               LINK 0, 20
  38  [0, 4, 0, 0]             ADDI 4, 0, 0
  39  [16, 6, 6, 2]            SLLI 6, 6, 2
  40  [0, 5, 2, 0]             ADDI 5, 2, 0
  41  [20, 6, 5, 6]            ADD 6, 5, 6
  42  [0, 7, 0, 1]             ADDI 7, 0, 1
  43  [6, 8, 5, 0]             LW 8, 5, 0
  44  [0, 9, 8, 0]             ADDI 9, 8, 0
  45  [0, 10, 7, 0]            ADDI 10, 7, 0
  46  [0, 8, 0, 0]             ADDI 8, 0, 0
  47  [3, 10, 0, 54]           BR 10, 0, 54
  48  [1, 11, 10, 1]           ANDI 11, 10, 1
  49  [3, 11, 0, 51]           BR 11, 0, 51
  50  [20, 8, 8, 9]            ADD 8, 8, 9
  51  [20, 9, 9, 9]            ADD 9, 9, 9
  52  [2, 10, 10, 1]           SRLI 10, 10, 1
  53  [4, 0, 47]               LINK 0, 47
  54  [20, 4, 8, 4]            ADD 4, 8, 4
  55  [0, 5, 5, 4]             ADDI 5, 5, 4
  56  [0, 7, 7, 1]             ADDI 7, 7, 1
  57  [11, 9, 5, 6]            XOR 9, 5, 6
  58  [3, 9, 1, 43]            BR 9, 1, 43
  59  [0, 2, 2, 400]           ADDI 2, 2, 400
  60  [5, 1]                   JREG 1
```

<a id="listing-17"></a>
### Compiled listing 17

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [0, 2, 2, -32]           ADDI 2, 2, -32
  13  [7, 4, 2, 0]             SW 4, 2, 0
  14  [0, 6, 4, 1]             ADDI 6, 4, 1
  15  [0, 7, 2, 4]             ADDI 7, 2, 4
  16  [7, 6, 2, 4]             SW 6, 2, 4
  17  [0, 6, 4, 2]             ADDI 6, 4, 2
  18  [0, 8, 2, 8]             ADDI 8, 2, 8
  19  [7, 6, 2, 8]             SW 6, 2, 8
  20  [0, 6, 4, 3]             ADDI 6, 4, 3
  21  [0, 12, 2, 12]           ADDI 12, 2, 12
  22  [7, 6, 2, 12]            SW 6, 2, 12
  23  [0, 6, 4, 4]             ADDI 6, 4, 4
  24  [0, 13, 2, 16]           ADDI 13, 2, 16
  25  [7, 6, 2, 16]            SW 6, 2, 16
  26  [0, 6, 4, 5]             ADDI 6, 4, 5
  27  [0, 14, 2, 20]           ADDI 14, 2, 20
  28  [7, 6, 2, 20]            SW 6, 2, 20
  29  [0, 6, 4, 6]             ADDI 6, 4, 6
  30  [0, 15, 2, 24]           ADDI 15, 2, 24
  31  [7, 6, 2, 24]            SW 6, 2, 24
  32  [0, 6, 4, 7]             ADDI 6, 4, 7
  33  [0, 16, 2, 28]           ADDI 16, 2, 28
  34  [7, 6, 2, 28]            SW 6, 2, 28
  35  [0, 6, 2, 0]             ADDI 6, 2, 0
  36  [24, 0, 6]               MBIND 0, 6
  37  [24, 1, 7]               MBIND 1, 7
  38  [24, 2, 8]               MBIND 2, 8
  39  [24, 3, 12]              MBIND 3, 12
  40  [24, 4, 13]              MBIND 4, 13
  41  [24, 5, 14]              MBIND 5, 14
  42  [24, 6, 15]              MBIND 6, 15
  43  [24, 7, 16]              MBIND 7, 16
  44  [3, 5, 0, 57]            BR 5, 0, 57
  45  [27, 0, 4]               MADD 0, 4
  46  [27, 1, 4]               MADD 1, 4
  47  [27, 2, 4]               MADD 2, 4
  48  [27, 3, 4]               MADD 3, 4
  49  [27, 4, 4]               MADD 4, 4
  50  [27, 5, 4]               MADD 5, 4
  51  [27, 6, 4]               MADD 6, 4
  52  [27, 7, 4]               MADD 7, 4
  53  [16, 7, 4, 1]            SLLI 7, 4, 1
  54  [0, 5, 5, -1]            ADDI 5, 5, -1
  55  [11, 4, 7, 4]            XOR 4, 7, 4
  56  [3, 5, 1, 45]            BR 5, 1, 45
  57  [28, 0]                  MFLUSH 0
  58  [28, 1]                  MFLUSH 1
  59  [28, 2]                  MFLUSH 2
  60  [28, 3]                  MFLUSH 3
  61  [28, 4]                  MFLUSH 4
  62  [28, 5]                  MFLUSH 5
  63  [28, 6]                  MFLUSH 6
  64  [28, 7]                  MFLUSH 7
  65  [0, 4, 0, 0]             ADDI 4, 0, 0
  66  [0, 5, 0, 1]             ADDI 5, 0, 1
  67  [0, 7, 0, 9]             ADDI 7, 0, 9
  68  [6, 8, 6, 0]             LW 8, 6, 0
  69  [0, 9, 8, 0]             ADDI 9, 8, 0
  70  [0, 10, 5, 0]            ADDI 10, 5, 0
  71  [0, 8, 0, 0]             ADDI 8, 0, 0
  72  [3, 10, 0, 79]           BR 10, 0, 79
  73  [1, 11, 10, 1]           ANDI 11, 10, 1
  74  [3, 11, 0, 76]           BR 11, 0, 76
  75  [20, 8, 8, 9]            ADD 8, 8, 9
  76  [20, 9, 9, 9]            ADD 9, 9, 9
  77  [2, 10, 10, 1]           SRLI 10, 10, 1
  78  [4, 0, 72]               LINK 0, 72
  79  [20, 4, 8, 4]            ADD 4, 8, 4
  80  [0, 5, 5, 1]             ADDI 5, 5, 1
  81  [0, 6, 6, 4]             ADDI 6, 6, 4
  82  [11, 9, 5, 7]            XOR 9, 5, 7
  83  [3, 9, 1, 68]            BR 9, 1, 68
  84  [0, 2, 2, 32]            ADDI 2, 2, 32
  85  [5, 1]                   JREG 1
```

<a id="listing-18"></a>
### Compiled listing 18

Address | encoded fields | decoded instruction and operands

```text
   0  [3, 5, 0, 32]            BR 5, 0, 32
   1  [0, 6, 4, 0]             ADDI 6, 4, 0
   2  [0, 4, 0, 1]             ADDI 4, 0, 1
   3  [4, 0, 26]               LINK 0, 26
   4  [0, 9, 7, 0]             ADDI 9, 7, 0
   5  [0, 10, 4, 0]            ADDI 10, 4, 0
   6  [0, 4, 0, 0]             ADDI 4, 0, 0
   7  [3, 10, 0, 14]           BR 10, 0, 14
   8  [1, 11, 10, 1]           ANDI 11, 10, 1
   9  [3, 11, 0, 11]           BR 11, 0, 11
  10  [20, 4, 4, 9]            ADD 4, 4, 9
  11  [20, 9, 9, 9]            ADD 9, 9, 9
  12  [2, 10, 10, 1]           SRLI 10, 10, 1
  13  [4, 0, 7]                LINK 0, 7
  14  [2, 5, 5, 1]             SRLI 5, 5, 1
  15  [0, 9, 6, 0]             ADDI 9, 6, 0
  16  [0, 10, 6, 0]            ADDI 10, 6, 0
  17  [0, 6, 0, 0]             ADDI 6, 0, 0
  18  [3, 10, 0, 25]           BR 10, 0, 25
  19  [1, 11, 10, 1]           ANDI 11, 10, 1
  20  [3, 11, 0, 22]           BR 11, 0, 22
  21  [20, 6, 6, 9]            ADD 6, 6, 9
  22  [20, 9, 9, 9]            ADD 9, 9, 9
  23  [2, 10, 10, 1]           SRLI 10, 10, 1
  24  [4, 0, 18]               LINK 0, 18
  25  [3, 5, 0, 31]            BR 5, 0, 31
  26  [1, 8, 5, 1]             ANDI 8, 5, 1
  27  [0, 7, 6, 0]             ADDI 7, 6, 0
  28  [3, 8, 1, 4]             BR 8, 1, 4
  29  [0, 7, 0, 1]             ADDI 7, 0, 1
  30  [4, 0, 4]                LINK 0, 4
  31  [5, 1]                   JREG 1
  32  [0, 4, 0, 1]             ADDI 4, 0, 1
  33  [5, 1]                   JREG 1
  34  [0, 2, 2, -16]           ADDI 2, 2, -16
  35  [7, 1, 2, 12]            SW 1, 2, 12
  36  [7, 3, 2, 8]             SW 3, 2, 8
  37  [0, 4, 0, 0]             ADDI 4, 0, 0
  38  [24, 4, 4]               IN 4, 4
  39  [0, 3, 4, 0]             ADDI 3, 4, 0
  40  [0, 4, 0, 1]             ADDI 4, 0, 1
  41  [24, 4, 4]               IN 4, 4
  42  [0, 5, 4, 0]             ADDI 5, 4, 0
  43  [0, 4, 3, 0]             ADDI 4, 3, 0
  44  [4, 1, 0]                LINK 1, 0
  45  [0, 5, 4, 0]             ADDI 5, 4, 0
  46  [0, 4, 0, 2]             ADDI 4, 0, 2
  47  [25, 5, 4]               OUT 5, 4
  48  [6, 1, 2, 12]            LW 1, 2, 12
  49  [6, 3, 2, 8]             LW 3, 2, 8
  50  [0, 2, 2, 16]            ADDI 2, 2, 16
  51  [5, 1]                   JREG 1
```

<a id="listing-19"></a>
### Compiled listing 19

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [24, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [24, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [25, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 2, 2, -16]           ADDI 2, 2, -16
  19  [11, 12, 4, 5]           XOR 12, 4, 5
  20  [19, 13, 12, 0]          SNEZ 13, 12, 0
  21  [17, 14, 4, 5]           SLTU 14, 4, 5
  22  [12, 15, 14, 1]          XORI 15, 14, 1
  23  [17, 16, 5, 4]           SLTU 16, 5, 4
  24  [12, 17, 16, 1]          XORI 17, 16, 1
  25  [7, 4, 2, 12]            SW 4, 2, 12
  26  [7, 5, 2, 8]             SW 5, 2, 8
  27  [6, 8, 2, 12]            LW 8, 2, 12
  28  [6, 6, 2, 8]             LW 6, 2, 8
  29  [13, 7, 5, 1]            ORI 7, 5, 1
  30  [22, 18, 4, 7]           DIVU 18, 4, 7
  31  [0, 9, 18, 0]            ADDI 9, 18, 0
  32  [0, 10, 7, 0]            ADDI 10, 7, 0
  33  [0, 19, 0, 0]            ADDI 19, 0, 0
  34  [3, 10, 0, 41]           BR 10, 0, 41
  35  [1, 11, 10, 1]           ANDI 11, 10, 1
  36  [3, 11, 0, 38]           BR 11, 0, 38
  37  [20, 19, 19, 9]          ADD 19, 19, 9
  38  [20, 9, 9, 9]            ADD 9, 9, 9
  39  [2, 10, 10, 1]           SRLI 10, 10, 1
  40  [4, 0, 34]               LINK 0, 34
  41  [8, 19, 4, 19]           SUB 19, 4, 19
  42  [20, 20, 5, 4]           ADD 20, 5, 4
  43  [8, 21, 4, 5]            SUB 21, 4, 5
  44  [0, 9, 20, 0]            ADDI 9, 20, 0
  45  [0, 10, 21, 0]           ADDI 10, 21, 0
  46  [0, 20, 0, 0]            ADDI 20, 0, 0
  47  [3, 10, 0, 54]           BR 10, 0, 54
  48  [1, 11, 10, 1]           ANDI 11, 10, 1
  49  [3, 11, 0, 51]           BR 11, 0, 51
  50  [20, 20, 20, 9]          ADD 20, 20, 9
  51  [20, 9, 9, 9]            ADD 9, 9, 9
  52  [2, 10, 10, 1]           SRLI 10, 10, 1
  53  [4, 0, 47]               LINK 0, 47
  54  [11, 18, 18, 20]         XOR 18, 18, 20
  55  [11, 18, 18, 19]         XOR 18, 18, 19
  56  [14, 19, 4, 5]           SLL 19, 4, 5
  57  [15, 20, 4, 5]           SRL 20, 4, 5
  58  [10, 19, 19, 20]         OR 19, 19, 20
  59  [12, 20, 4, -1]          XORI 20, 4, -1
  60  [9, 20, 20, 5]           AND 20, 20, 5
  61  [8, 21, 0, 5]            SUB 21, 0, 5
  62  [10, 21, 21, 4]          OR 21, 21, 4
  63  [11, 20, 20, 21]         XOR 20, 20, 21
  64  [20, 19, 19, 20]         ADD 19, 19, 20
  65  [20, 18, 19, 18]         ADD 18, 19, 18
  66  [16, 16, 16, 1]          SLLI 16, 16, 1
  67  [10, 14, 16, 14]         OR 14, 16, 14
  68  [16, 17, 17, 2]          SLLI 17, 17, 2
  69  [10, 14, 14, 17]         OR 14, 14, 17
  70  [16, 15, 15, 3]          SLLI 15, 15, 3
  71  [10, 14, 14, 15]         OR 14, 14, 15
  72  [11, 14, 18, 14]         XOR 14, 18, 14
  73  [18, 12, 12, 0]          SEQZ 12, 12, 0
  74  [16, 13, 13, 1]          SLLI 13, 13, 1
  75  [10, 12, 13, 12]         OR 12, 13, 12
  76  [20, 12, 14, 12]         ADD 12, 14, 12
  77  [3, 4, 0, 80]            BR 4, 0, 80
  78  [0, 8, 8, 1]             ADDI 8, 8, 1
  79  [3, 8, 1, 83]            BR 8, 1, 83
  80  [3, 5, 1, 84]            BR 5, 1, 84
  81  [0, 6, 6, -1]            ADDI 6, 6, -1
  82  [3, 6, 0, 84]            BR 6, 0, 84
  83  [11, 12, 8, 12]          XOR 12, 8, 12
  84  [1, 13, 5, 31]           ANDI 13, 5, 31
  85  [0, 14, 5, 0]            ADDI 14, 5, 0
  86  [3, 4, 0, 88]            BR 4, 0, 88
  87  [0, 14, 6, 0]            ADDI 14, 6, 0
  88  [20, 12, 12, 14]         ADD 12, 12, 14
  89  [8, 14, 5, 4]            SUB 14, 5, 4
  90  [20, 8, 14, 8]           ADD 8, 14, 8
  91  [0, 9, 8, 0]             ADDI 9, 8, 0
  92  [0, 10, 7, 0]            ADDI 10, 7, 0
  93  [0, 8, 0, 0]             ADDI 8, 0, 0
  94  [3, 10, 0, 101]          BR 10, 0, 101
  95  [1, 11, 10, 1]           ANDI 11, 10, 1
  96  [3, 11, 0, 98]           BR 11, 0, 98
  97  [20, 8, 8, 9]            ADD 8, 8, 9
  98  [20, 9, 9, 9]            ADD 9, 9, 9
  99  [2, 10, 10, 1]           SRLI 10, 10, 1
 100  [4, 0, 94]               LINK 0, 94
 101  [22, 7, 8, 7]            DIVU 7, 8, 7
 102  [13, 8, 4, 1]            ORI 8, 4, 1
 103  [23, 7, 7, 8]            REMU 7, 7, 8
 104  [0, 8, 0, -1]            ADDI 8, 0, -1
 105  [15, 8, 8, 13]           SRL 8, 8, 13
 106  [9, 4, 8, 4]             AND 4, 8, 4
 107  [9, 4, 4, 7]             AND 4, 4, 7
 108  [10, 4, 4, 5]            OR 4, 4, 5
 109  [11, 4, 4, 6]            XOR 4, 4, 6
 110  [0, 7, 4, 1]             ADDI 7, 4, 1
 111  [11, 6, 7, 6]            XOR 6, 7, 6
 112  [20, 6, 12, 6]           ADD 6, 12, 6
 113  [16, 5, 5, 16]           SLLI 5, 5, 16
 114  [2, 5, 5, 16]            SRLI 5, 5, 16
 115  [11, 5, 6, 5]            XOR 5, 6, 5
 116  [20, 4, 4, 5]            ADD 4, 4, 5
 117  [0, 4, 4, 13]            ADDI 4, 4, 13
 118  [0, 2, 2, 16]            ADDI 2, 2, 16
 119  [5, 1]                   JREG 1
```

<a id="listing-20"></a>
### Compiled listing 20

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [24, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [24, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [25, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 2, 2, -32]           ADDI 2, 2, -32
  19  [7, 1, 2, 28]            SW 1, 2, 28
  20  [7, 3, 2, 24]            SW 3, 2, 24
  21  [7, 22, 2, 20]           SW 22, 2, 20
  22  [7, 23, 2, 16]           SW 23, 2, 16
  23  [7, 24, 2, 12]           SW 24, 2, 12
  24  [7, 25, 2, 8]            SW 25, 2, 8
  25  [0, 22, 5, 0]            ADDI 22, 5, 0
  26  [0, 23, 4, 0]            ADDI 23, 4, 0
  27  [0, 4, 0, 65536]         ADDI 4, 0, 65536
  28  [0, 4, 4, -1]            ADDI 4, 4, -1
  29  [9, 5, 23, 4]            AND 5, 23, 4
  30  [0, 6, 0, 4294934528]    ADDI 6, 0, 4294934528
  31  [20, 5, 5, 6]            ADD 5, 5, 6
  32  [9, 4, 22, 4]            AND 4, 22, 4
  33  [0, 24, 4, 1]            ADDI 24, 4, 1
  34  [21, 4, 5, 24]           MULH 4, 5, 24
  35  [0, 9, 5, 0]             ADDI 9, 5, 0
  36  [0, 10, 24, 0]           ADDI 10, 24, 0
  37  [0, 5, 0, 0]             ADDI 5, 0, 0
  38  [3, 10, 0, 45]           BR 10, 0, 45
  39  [1, 11, 10, 1]           ANDI 11, 10, 1
  40  [3, 11, 0, 42]           BR 11, 0, 42
  41  [20, 5, 5, 9]            ADD 5, 5, 9
  42  [20, 9, 9, 9]            ADD 9, 9, 9
  43  [2, 10, 10, 1]           SRLI 10, 10, 1
  44  [4, 0, 38]               LINK 0, 38
  45  [0, 3, 5, 17]            ADDI 3, 5, 17
  46  [17, 5, 3, 5]            SLTU 5, 3, 5
  47  [20, 5, 4, 5]            ADD 5, 4, 5
  48  [0, 4, 3, 0]             ADDI 4, 3, 0
  49  [0, 6, 24, 0]            ADDI 6, 24, 0
  50  [0, 7, 0, 0]             ADDI 7, 0, 0
  51  [4, 1, 91]               LINK 1, 91
  52  [0, 25, 4, 0]            ADDI 25, 4, 0
  53  [0, 9, 4, 0]             ADDI 9, 4, 0
  54  [0, 10, 24, 0]           ADDI 10, 24, 0
  55  [0, 24, 0, 0]            ADDI 24, 0, 0
  56  [3, 10, 0, 63]           BR 10, 0, 63
  57  [1, 11, 10, 1]           ANDI 11, 10, 1
  58  [3, 11, 0, 60]           BR 11, 0, 60
  59  [20, 24, 24, 9]          ADD 24, 24, 9
  60  [20, 9, 9, 9]            ADD 9, 9, 9
  61  [2, 10, 10, 1]           SRLI 10, 10, 1
  62  [4, 0, 56]               LINK 0, 56
  63  [1, 4, 23, 255]          ANDI 4, 23, 255
  64  [4, 1, 153]              LINK 1, 153
  65  [0, 23, 4, 0]            ADDI 23, 4, 0
  66  [1, 4, 22, 15]           ANDI 4, 22, 15
  67  [0, 4, 4, 1]             ADDI 4, 4, 1
  68  [4, 1, 153]              LINK 1, 153
  69  [0, 5, 4, 0]             ADDI 5, 4, 0
  70  [0, 4, 23, 0]            ADDI 4, 23, 0
  71  [4, 1, 180]              LINK 1, 180
  72  [4, 1, 315]              LINK 1, 315
  73  [0, 7, 0, 1073217536]    ADDI 7, 0, 1073217536
  74  [0, 6, 0, 0]             ADDI 6, 0, 0
  75  [4, 1, 354]              LINK 1, 354
  76  [0, 6, 4, 0]             ADDI 6, 4, 0
  77  [0, 7, 5, 0]             ADDI 7, 5, 0
  78  [4, 1, 354]              LINK 1, 354
  79  [20, 3, 3, 25]           ADD 3, 3, 25
  80  [8, 3, 3, 24]            SUB 3, 3, 24
  81  [4, 1, 567]              LINK 1, 567
  82  [11, 4, 3, 4]            XOR 4, 3, 4
  83  [6, 1, 2, 28]            LW 1, 2, 28
  84  [6, 3, 2, 24]            LW 3, 2, 24
  85  [6, 22, 2, 20]           LW 22, 2, 20
  86  [6, 23, 2, 16]           LW 23, 2, 16
  87  [6, 24, 2, 12]           LW 24, 2, 12
  88  [6, 25, 2, 8]            LW 25, 2, 8
  89  [0, 2, 2, 32]            ADDI 2, 2, 32
  90  [5, 1]                   JREG 1
  91  [2, 9, 5, 31]            SRLI 9, 5, 31
  92  [3, 9, 1, 101]           BR 9, 1, 101
  93  [0, 13, 5, 0]            ADDI 13, 5, 0
  94  [2, 9, 7, 31]            SRLI 9, 7, 31
  95  [3, 9, 0, 107]           BR 9, 0, 107
  96  [19, 8, 6, 0]            SNEZ 8, 6, 0
  97  [8, 6, 0, 6]             SUB 6, 0, 6
  98  [8, 12, 0, 7]            SUB 12, 0, 7
  99  [8, 14, 12, 8]           SUB 14, 12, 8
 100  [4, 0, 108]              LINK 0, 108
 101  [19, 8, 4, 0]            SNEZ 8, 4, 0
 102  [8, 4, 0, 4]             SUB 4, 0, 4
 103  [8, 12, 0, 5]            SUB 12, 0, 5
 104  [8, 13, 12, 8]           SUB 13, 12, 8
 105  [2, 9, 7, 31]            SRLI 9, 7, 31
 106  [3, 9, 1, 96]            BR 9, 1, 96
 107  [0, 14, 7, 0]            ADDI 14, 7, 0
 108  [0, 17, 0, 0]            ADDI 17, 0, 0
 109  [0, 16, 0, 0]            ADDI 16, 0, 0
 110  [0, 8, 0, 0]             ADDI 8, 0, 0
 111  [0, 12, 0, 0]            ADDI 12, 0, 0
 112  [0, 15, 0, 64]           ADDI 15, 0, 64
 113  [16, 18, 17, 1]          SLLI 18, 17, 1
 114  [2, 19, 13, 31]          SRLI 19, 13, 31
 115  [2, 17, 17, 31]          SRLI 17, 17, 31
 116  [16, 16, 16, 1]          SLLI 16, 16, 1
 117  [10, 16, 16, 17]         OR 16, 16, 17
 118  [10, 17, 18, 19]         OR 17, 18, 19
 119  [11, 9, 16, 14]          XOR 9, 16, 14
 120  [3, 9, 0, 123]           BR 9, 0, 123
 121  [17, 18, 16, 14]         SLTU 18, 16, 14
 122  [4, 0, 124]              LINK 0, 124
 123  [17, 18, 17, 6]          SLTU 18, 17, 6
 124  [2, 19, 4, 31]           SRLI 19, 4, 31
 125  [16, 13, 13, 1]          SLLI 13, 13, 1
 126  [10, 13, 13, 19]         OR 13, 13, 19
 127  [16, 4, 4, 1]            SLLI 4, 4, 1
 128  [2, 19, 8, 31]           SRLI 19, 8, 31
 129  [16, 12, 12, 1]          SLLI 12, 12, 1
 130  [10, 12, 12, 19]         OR 12, 12, 19
 131  [16, 8, 8, 1]            SLLI 8, 8, 1
 132  [12, 18, 18, 1]          XORI 18, 18, 1
 133  [10, 8, 8, 18]           OR 8, 8, 18
 134  [8, 18, 0, 18]           SUB 18, 0, 18
 135  [9, 19, 18, 14]          AND 19, 18, 14
 136  [9, 18, 18, 6]           AND 18, 18, 6
 137  [17, 20, 17, 18]         SLTU 20, 17, 18
 138  [8, 16, 16, 19]          SUB 16, 16, 19
 139  [8, 16, 16, 20]          SUB 16, 16, 20
 140  [0, 15, 15, -1]          ADDI 15, 15, -1
 141  [8, 17, 17, 18]          SUB 17, 17, 18
 142  [3, 15, 1, 113]          BR 15, 1, 113
 143  [11, 5, 7, 5]            XOR 5, 7, 5
 144  [2, 9, 5, 31]            SRLI 9, 5, 31
 145  [3, 9, 0, 150]           BR 9, 0, 150
 146  [19, 4, 8, 0]            SNEZ 4, 8, 0
 147  [8, 12, 0, 12]           SUB 12, 0, 12
 148  [8, 12, 12, 4]           SUB 12, 12, 4
 149  [8, 8, 0, 8]             SUB 8, 0, 8
 150  [0, 4, 8, 0]             ADDI 4, 8, 0
 151  [0, 5, 12, 0]            ADDI 5, 12, 0
 152  [5, 1]                   JREG 1
 153  [3, 4, 0, 179]           BR 4, 0, 179
 154  [0, 5, 0, 260046848]     ADDI 5, 0, 260046848
 155  [2, 9, 4, 31]            SRLI 9, 4, 31
 156  [3, 9, 1, 162]           BR 9, 1, 162
 157  [0, 6, 0, 4286578688]    ADDI 6, 0, 4286578688
 158  [16, 4, 4, 1]            SLLI 4, 4, 1
 159  [20, 5, 5, 6]            ADD 5, 5, 6
 160  [2, 9, 4, 31]            SRLI 9, 4, 31
 161  [3, 9, 0, 158]           BR 9, 0, 158
 162  [1, 6, 4, 31]            ANDI 6, 4, 31
 163  [19, 6, 6, 0]            SNEZ 6, 6, 0
 164  [16, 7, 4, 24]           SLLI 7, 4, 24
 165  [2, 7, 7, 29]            SRLI 7, 7, 29
 166  [10, 7, 7, 6]            OR 7, 7, 6
 167  [0, 6, 0, 1]             ADDI 6, 0, 1
 168  [0, 8, 0, 4]             ADDI 8, 0, 4
 169  [2, 4, 4, 8]             SRLI 4, 4, 8
 170  [17, 9, 8, 7]            SLTU 9, 8, 7
 171  [3, 9, 1, 175]           BR 9, 1, 175
 172  [0, 7, 7, -4]            ADDI 7, 7, -4
 173  [18, 6, 7, 0]            SEQZ 6, 7, 0
 174  [9, 6, 4, 6]             AND 6, 4, 6
 175  [20, 4, 5, 4]            ADD 4, 5, 4
 176  [0, 5, 0, 1056964608]    ADDI 5, 0, 1056964608
 177  [20, 5, 6, 5]            ADD 5, 6, 5
 178  [20, 4, 4, 5]            ADD 4, 4, 5
 179  [5, 1]                   JREG 1
 180  [0, 6, 4, 0]             ADDI 6, 4, 0
 181  [0, 12, 0, 2147483648]   ADDI 12, 0, 2147483648
 182  [0, 13, 12, -1]          ADDI 13, 12, -1
 183  [9, 7, 4, 13]            AND 7, 4, 13
 184  [0, 14, 0, 2139095040]   ADDI 14, 0, 2139095040
 185  [0, 4, 0, 2143289344]    ADDI 4, 0, 2143289344
 186  [17, 9, 14, 7]           SLTU 9, 14, 7
 187  [3, 9, 1, 199]           BR 9, 1, 199
 188  [9, 8, 5, 13]            AND 8, 5, 13
 189  [17, 9, 14, 8]           SLTU 9, 14, 8
 190  [3, 9, 1, 199]           BR 9, 1, 199
 191  [10, 14, 5, 6]           OR 14, 5, 6
 192  [9, 13, 14, 13]          AND 13, 14, 13
 193  [3, 13, 0, 199]          BR 13, 0, 199
 194  [0, 13, 0, 2139095040]   ADDI 13, 0, 2139095040
 195  [11, 9, 7, 13]           XOR 9, 7, 13
 196  [3, 9, 1, 200]           BR 9, 1, 200
 197  [11, 9, 8, 13]           XOR 9, 8, 13
 198  [3, 9, 1, 200]           BR 9, 1, 200
 199  [5, 1]                   JREG 1
 200  [11, 4, 5, 6]            XOR 4, 5, 6
 201  [9, 4, 4, 12]            AND 4, 4, 12
 202  [11, 9, 7, 13]           XOR 9, 7, 13
 203  [3, 9, 0, 261]           BR 9, 0, 261
 204  [3, 8, 0, 261]           BR 8, 0, 261
 205  [3, 7, 0, 199]           BR 7, 0, 199
 206  [0, 12, 0, 2139095040]   ADDI 12, 0, 2139095040
 207  [11, 9, 8, 12]           XOR 9, 8, 12
 208  [3, 9, 0, 199]           BR 9, 0, 199
 209  [0, 12, 0, 8388608]      ADDI 12, 0, 8388608
 210  [0, 13, 12, -1]          ADDI 13, 12, -1
 211  [2, 7, 7, 23]            SRLI 7, 7, 23
 212  [9, 6, 6, 13]            AND 6, 6, 13
 213  [3, 7, 0, 216]           BR 7, 0, 216
 214  [10, 12, 6, 12]          OR 12, 6, 12
 215  [4, 0, 223]              LINK 0, 223
 216  [0, 7, 0, 1]             ADDI 7, 0, 1
 217  [16, 12, 6, 1]           SLLI 12, 6, 1
 218  [16, 14, 6, 9]           SLLI 14, 6, 9
 219  [0, 7, 7, -1]            ADDI 7, 7, -1
 220  [0, 6, 12, 0]            ADDI 6, 12, 0
 221  [2, 9, 14, 31]           SRLI 9, 14, 31
 222  [3, 9, 0, 217]           BR 9, 0, 217
 223  [2, 6, 8, 23]            SRLI 6, 8, 23
 224  [9, 8, 5, 13]            AND 8, 5, 13
 225  [3, 6, 0, 229]           BR 6, 0, 229
 226  [0, 5, 0, 8388608]       ADDI 5, 0, 8388608
 227  [10, 5, 8, 5]            OR 5, 8, 5
 228  [4, 0, 236]              LINK 0, 236
 229  [0, 6, 0, 1]             ADDI 6, 0, 1
 230  [16, 5, 8, 1]            SLLI 5, 8, 1
 231  [16, 13, 8, 9]           SLLI 13, 8, 9
 232  [0, 6, 6, -1]            ADDI 6, 6, -1
 233  [0, 8, 5, 0]             ADDI 8, 5, 0
 234  [2, 9, 13, 31]           SRLI 9, 13, 31
 235  [3, 9, 0, 230]           BR 9, 0, 230
 236  [0, 13, 0, 0]            ADDI 13, 0, 0
 237  [17, 8, 12, 5]           SLTU 8, 12, 5
 238  [14, 12, 12, 8]          SLL 12, 12, 8
 239  [12, 8, 8, 127]          XORI 8, 8, 127
 240  [0, 14, 0, 27]           ADDI 14, 0, 27
 241  [16, 13, 13, 1]          SLLI 13, 13, 1
 242  [17, 15, 12, 5]          SLTU 15, 12, 5
 243  [12, 16, 15, 1]          XORI 16, 15, 1
 244  [0, 15, 15, -1]          ADDI 15, 15, -1
 245  [9, 15, 15, 5]           AND 15, 15, 5
 246  [8, 12, 12, 15]          SUB 12, 12, 15
 247  [10, 13, 13, 16]         OR 13, 13, 16
 248  [0, 14, 14, -1]          ADDI 14, 14, -1
 249  [16, 12, 12, 1]          SLLI 12, 12, 1
 250  [3, 14, 1, 241]          BR 14, 1, 241
 251  [8, 6, 7, 6]             SUB 6, 7, 6
 252  [20, 6, 6, 8]            ADD 6, 6, 8
 253  [19, 5, 12, 0]           SNEZ 5, 12, 0
 254  [10, 5, 13, 5]           OR 5, 13, 5
 255  [3, 6, 0, 264]           BR 6, 0, 264
 256  [2, 9, 6, 31]            SRLI 9, 6, 31
 257  [3, 9, 1, 264]           BR 9, 1, 264
 258  [0, 7, 0, 255]           ADDI 7, 0, 255
 259  [17, 9, 6, 7]            SLTU 9, 6, 7
 260  [3, 9, 1, 299]           BR 9, 1, 299
 261  [0, 5, 0, 2139095040]    ADDI 5, 0, 2139095040
 262  [10, 4, 4, 5]            OR 4, 4, 5
 263  [5, 1]                   JREG 1
 264  [0, 7, 0, 1]             ADDI 7, 0, 1
 265  [8, 7, 7, 6]             SUB 7, 7, 6
 266  [0, 8, 0, 64]            ADDI 8, 0, 64
 267  [17, 9, 7, 8]            SLTU 9, 7, 8
 268  [3, 9, 1, 271]           BR 9, 1, 271
 269  [19, 5, 5, 0]            SNEZ 5, 5, 0
 270  [4, 0, 298]              LINK 0, 298
 271  [15, 8, 5, 7]            SRL 8, 5, 7
 272  [0, 7, 7, -32]           ADDI 7, 7, -32
 273  [2, 9, 7, 31]            SRLI 9, 7, 31
 274  [8, 9, 0, 9]             SUB 9, 0, 9
 275  [16, 9, 9, 1]            SLLI 9, 9, 1
 276  [2, 7, 7, 31]            SRLI 7, 7, 31
 277  [10, 7, 7, 9]            OR 7, 7, 9
 278  [9, 7, 7, 8]             AND 7, 7, 8
 279  [0, 8, 6, 31]            ADDI 8, 6, 31
 280  [0, 12, 6, 63]           ADDI 12, 6, 63
 281  [2, 9, 8, 31]            SRLI 9, 8, 31
 282  [3, 9, 1, 285]           BR 9, 1, 285
 283  [14, 6, 5, 8]            SLL 6, 5, 8
 284  [4, 0, 288]              LINK 0, 288
 285  [8, 6, 0, 6]             SUB 6, 0, 6
 286  [2, 13, 5, 1]            SRLI 13, 5, 1
 287  [15, 6, 13, 6]           SRL 6, 13, 6
 288  [14, 5, 5, 12]           SLL 5, 5, 12
 289  [2, 9, 8, 31]            SRLI 9, 8, 31
 290  [8, 9, 0, 9]             SUB 9, 0, 9
 291  [16, 9, 9, 1]            SLLI 9, 9, 1
 292  [2, 8, 8, 31]            SRLI 8, 8, 31
 293  [10, 8, 8, 9]            OR 8, 8, 9
 294  [9, 5, 8, 5]             AND 5, 8, 5
 295  [10, 5, 5, 6]            OR 5, 5, 6
 296  [19, 5, 5, 0]            SNEZ 5, 5, 0
 297  [10, 5, 7, 5]            OR 5, 7, 5
 298  [0, 6, 0, 1]             ADDI 6, 0, 1
 299  [16, 6, 6, 23]           SLLI 6, 6, 23
 300  [1, 7, 5, 7]             ANDI 7, 5, 7
 301  [0, 9, 0, 5]             ADDI 9, 0, 5
 302  [17, 7, 7, 9]            SLTU 7, 7, 9
 303  [12, 7, 7, 1]            XORI 7, 7, 1
 304  [1, 8, 5, 15]            ANDI 8, 5, 15
 305  [0, 8, 8, -12]           ADDI 8, 8, -12
 306  [18, 8, 8, 0]            SEQZ 8, 8, 0
 307  [10, 7, 7, 8]            OR 7, 7, 8
 308  [2, 5, 5, 3]             SRLI 5, 5, 3
 309  [20, 5, 5, 6]            ADD 5, 5, 6
 310  [0, 6, 0, 4286578688]    ADDI 6, 0, 4286578688
 311  [20, 5, 5, 6]            ADD 5, 5, 6
 312  [20, 5, 5, 7]            ADD 5, 5, 7
 313  [10, 4, 5, 4]            OR 4, 5, 4
 314  [5, 1]                   JREG 1
 315  [0, 6, 4, 0]             ADDI 6, 4, 0
 316  [0, 8, 0, 8388608]       ADDI 8, 0, 8388608
 317  [0, 8, 8, -2]            ADDI 8, 8, -2
 318  [0, 5, 0, 2147483648]    ADDI 5, 0, 2147483648
 319  [9, 5, 4, 5]             AND 5, 4, 5
 320  [16, 12, 4, 1]           SLLI 12, 4, 1
 321  [2, 4, 12, 24]           SRLI 4, 12, 24
 322  [0, 7, 8, 1]             ADDI 7, 8, 1
 323  [0, 13, 0, 255]          ADDI 13, 0, 255
 324  [9, 7, 6, 7]             AND 7, 6, 7
 325  [11, 9, 4, 13]           XOR 9, 4, 13
 326  [3, 9, 1, 336]           BR 9, 1, 336
 327  [16, 4, 6, 29]           SLLI 4, 6, 29
 328  [2, 6, 6, 3]             SRLI 6, 6, 3
 329  [19, 7, 7, 0]            SNEZ 7, 7, 0
 330  [16, 7, 7, 19]           SLLI 7, 7, 19
 331  [10, 5, 6, 5]            OR 5, 6, 5
 332  [0, 6, 0, 2146435072]    ADDI 6, 0, 2146435072
 333  [10, 5, 5, 6]            OR 5, 5, 6
 334  [10, 5, 5, 7]            OR 5, 5, 7
 335  [5, 1]                   JREG 1
 336  [3, 12, 0, 352]          BR 12, 0, 352
 337  [3, 4, 1, 345]           BR 4, 1, 345
 338  [0, 4, 0, 1]             ADDI 4, 0, 1
 339  [16, 6, 7, 9]            SLLI 6, 7, 9
 340  [16, 7, 7, 1]            SLLI 7, 7, 1
 341  [0, 4, 4, -1]            ADDI 4, 4, -1
 342  [2, 9, 6, 31]            SRLI 9, 6, 31
 343  [3, 9, 0, 339]           BR 9, 0, 339
 344  [9, 7, 7, 8]             AND 7, 7, 8
 345  [0, 4, 4, 896]           ADDI 4, 4, 896
 346  [16, 6, 4, 20]           SLLI 6, 4, 20
 347  [16, 4, 7, 29]           SLLI 4, 7, 29
 348  [2, 7, 7, 3]             SRLI 7, 7, 3
 349  [10, 6, 6, 7]            OR 6, 6, 7
 350  [10, 5, 6, 5]            OR 5, 6, 5
 351  [5, 1]                   JREG 1
 352  [0, 4, 0, 0]             ADDI 4, 0, 0
 353  [5, 1]                   JREG 1
 354  [0, 8, 5, 0]             ADDI 8, 5, 0
 355  [0, 14, 0, 2147483648]   ADDI 14, 0, 2147483648
 356  [0, 14, 14, -1]          ADDI 14, 14, -1
 357  [9, 5, 5, 14]            AND 5, 5, 14
 358  [9, 13, 7, 14]           AND 13, 7, 14
 359  [0, 12, 4, 0]            ADDI 12, 4, 0
 360  [11, 9, 5, 13]           XOR 9, 5, 13
 361  [3, 9, 0, 364]           BR 9, 0, 364
 362  [17, 13, 5, 13]          SLTU 13, 5, 13
 363  [4, 0, 365]              LINK 0, 365
 364  [17, 13, 12, 6]          SLTU 13, 12, 6
 365  [0, 16, 12, 0]           ADDI 16, 12, 0
 366  [0, 15, 8, 0]            ADDI 15, 8, 0
 367  [0, 4, 6, 0]             ADDI 4, 6, 0
 368  [0, 5, 7, 0]             ADDI 5, 7, 0
 369  [3, 13, 1, 374]          BR 13, 1, 374
 370  [0, 16, 6, 0]            ADDI 16, 6, 0
 371  [0, 15, 7, 0]            ADDI 15, 7, 0
 372  [0, 4, 12, 0]            ADDI 4, 12, 0
 373  [0, 5, 8, 0]             ADDI 5, 8, 0
 374  [9, 18, 5, 14]           AND 18, 5, 14
 375  [2, 13, 18, 20]          SRLI 13, 18, 20
 376  [0, 19, 0, 2047]         ADDI 19, 0, 2047
 377  [9, 17, 15, 14]          AND 17, 15, 14
 378  [17, 9, 13, 19]          SLTU 9, 13, 19
 379  [3, 9, 1, 398]           BR 9, 1, 398
 380  [0, 6, 0, 2146435072]    ADDI 6, 0, 2146435072
 381  [11, 12, 18, 6]          XOR 12, 18, 6
 382  [10, 12, 4, 12]          OR 12, 4, 12
 383  [3, 12, 1, 435]          BR 12, 1, 435
 384  [11, 6, 17, 6]           XOR 6, 17, 6
 385  [10, 6, 16, 6]           OR 6, 16, 6
 386  [19, 6, 6, 0]            SNEZ 6, 6, 0
 387  [11, 7, 7, 8]            XOR 7, 7, 8
 388  [12, 10, 7, 2147483648]  XORI 10, 7, 2147483648
 389  [0, 9, 0, 2147483648]    ADDI 9, 0, 2147483648
 390  [17, 7, 10, 9]           SLTU 7, 10, 9
 391  [12, 7, 7, 1]            XORI 7, 7, 1
 392  [10, 6, 7, 6]            OR 6, 7, 6
 393  [3, 6, 1, 395]           BR 6, 1, 395
 394  [0, 5, 0, 2146959360]    ADDI 5, 0, 2146959360
 395  [8, 6, 0, 6]             SUB 6, 0, 6
 396  [9, 4, 6, 4]             AND 4, 6, 4
 397  [5, 1]                   JREG 1
 398  [10, 19, 16, 17]         OR 19, 16, 17
 399  [3, 19, 0, 438]          BR 19, 0, 438
 400  [0, 6, 0, -1]            ADDI 6, 0, -1
 401  [0, 6, 6, 1]             ADDI 6, 6, 1
 402  [18, 12, 6, 0]           SEQZ 12, 6, 0
 403  [20, 12, 12, 14]         ADD 12, 12, 14
 404  [19, 14, 13, 0]          SNEZ 14, 13, 0
 405  [2, 20, 17, 20]          SRLI 20, 17, 20
 406  [19, 6, 20, 0]           SNEZ 6, 20, 0
 407  [0, 17, 0, 1048576]      ADDI 17, 0, 1048576
 408  [0, 17, 17, -1]          ADDI 17, 17, -1
 409  [9, 18, 5, 17]           AND 18, 5, 17
 410  [9, 15, 15, 17]          AND 15, 15, 17
 411  [16, 6, 6, 20]           SLLI 6, 6, 20
 412  [10, 19, 6, 15]          OR 19, 6, 15
 413  [18, 6, 13, 0]           SEQZ 6, 13, 0
 414  [20, 6, 13, 6]           ADD 6, 13, 6
 415  [18, 15, 20, 0]          SEQZ 15, 20, 0
 416  [20, 20, 20, 15]         ADD 20, 20, 15
 417  [16, 18, 18, 3]          SLLI 18, 18, 3
 418  [16, 14, 14, 23]         SLLI 14, 14, 23
 419  [10, 14, 14, 18]         OR 14, 14, 18
 420  [2, 15, 4, 29]           SRLI 15, 4, 29
 421  [16, 17, 19, 3]          SLLI 17, 19, 3
 422  [2, 18, 16, 29]          SRLI 18, 16, 29
 423  [10, 18, 17, 18]         OR 18, 17, 18
 424  [16, 17, 16, 3]          SLLI 17, 16, 3
 425  [11, 9, 6, 20]           XOR 9, 6, 20
 426  [3, 9, 0, 494]           BR 9, 0, 494
 427  [8, 20, 6, 20]           SUB 20, 6, 20
 428  [0, 21, 0, 64]           ADDI 21, 0, 64
 429  [17, 9, 20, 21]          SLTU 9, 20, 21
 430  [3, 9, 1, 443]           BR 9, 1, 443
 431  [0, 18, 0, 0]            ADDI 18, 0, 0
 432  [10, 16, 16, 19]         OR 16, 16, 19
 433  [19, 17, 16, 0]          SNEZ 17, 16, 0
 434  [4, 0, 494]              LINK 0, 494
 435  [0, 4, 0, 0]             ADDI 4, 0, 0
 436  [0, 5, 0, 2146959360]    ADDI 5, 0, 2146959360
 437  [5, 1]                   JREG 1
 438  [10, 13, 4, 18]          OR 13, 4, 18
 439  [3, 13, 1, 563]          BR 13, 1, 563
 440  [9, 4, 6, 12]            AND 4, 6, 12
 441  [9, 5, 7, 8]             AND 5, 7, 8
 442  [5, 1]                   JREG 1
 443  [0, 2, 2, -16]           ADDI 2, 2, -16
 444  [7, 3, 2, 12]            SW 3, 2, 12
 445  [7, 22, 2, 8]            SW 22, 2, 8
 446  [7, 23, 2, 4]            SW 23, 2, 4
 447  [7, 24, 2, 0]            SW 24, 2, 0
 448  [0, 21, 20, -32]         ADDI 21, 20, -32
 449  [15, 16, 18, 20]         SRL 16, 18, 20
 450  [2, 9, 21, 31]           SRLI 9, 21, 31
 451  [3, 9, 1, 454]           BR 9, 1, 454
 452  [0, 19, 16, 0]           ADDI 19, 16, 0
 453  [4, 0, 459]              LINK 0, 459
 454  [15, 19, 17, 20]         SRL 19, 17, 20
 455  [12, 3, 20, -1]          XORI 3, 20, -1
 456  [16, 22, 18, 1]          SLLI 22, 18, 1
 457  [14, 3, 22, 3]           SLL 3, 22, 3
 458  [10, 19, 19, 3]          OR 19, 19, 3
 459  [2, 9, 21, 31]           SRLI 9, 21, 31
 460  [8, 9, 0, 9]             SUB 9, 0, 9
 461  [16, 9, 9, 1]            SLLI 9, 9, 1
 462  [2, 21, 21, 31]          SRLI 21, 21, 31
 463  [10, 21, 21, 9]          OR 21, 21, 9
 464  [8, 23, 0, 20]           SUB 23, 0, 20
 465  [0, 3, 0, 32]            ADDI 3, 0, 32
 466  [8, 3, 3, 20]            SUB 3, 3, 20
 467  [14, 22, 17, 23]         SLL 22, 17, 23
 468  [2, 9, 3, 31]            SRLI 9, 3, 31
 469  [3, 9, 1, 472]           BR 9, 1, 472
 470  [0, 17, 22, 0]           ADDI 17, 22, 0
 471  [4, 0, 479]              LINK 0, 479
 472  [0, 24, 0, 64]           ADDI 24, 0, 64
 473  [8, 20, 24, 20]          SUB 20, 24, 20
 474  [14, 18, 18, 23]         SLL 18, 18, 23
 475  [12, 20, 20, -1]         XORI 20, 20, -1
 476  [2, 17, 17, 1]           SRLI 17, 17, 1
 477  [15, 17, 17, 20]         SRL 17, 17, 20
 478  [10, 17, 18, 17]         OR 17, 18, 17
 479  [9, 18, 21, 16]          AND 18, 21, 16
 480  [2, 9, 3, 31]            SRLI 9, 3, 31
 481  [8, 9, 0, 9]             SUB 9, 0, 9
 482  [16, 9, 9, 1]            SLLI 9, 9, 1
 483  [2, 3, 3, 31]            SRLI 3, 3, 31
 484  [10, 3, 3, 9]            OR 3, 3, 9
 485  [9, 3, 3, 22]            AND 3, 3, 22
 486  [10, 16, 3, 17]          OR 16, 3, 17
 487  [19, 16, 16, 0]          SNEZ 16, 16, 0
 488  [10, 17, 19, 16]         OR 17, 19, 16
 489  [6, 3, 2, 12]            LW 3, 2, 12
 490  [6, 22, 2, 8]            LW 22, 2, 8
 491  [6, 23, 2, 4]            LW 23, 2, 4
 492  [6, 24, 2, 0]            LW 24, 2, 0
 493  [0, 2, 2, 16]            ADDI 2, 2, 16
 494  [9, 5, 5, 12]            AND 5, 5, 12
 495  [10, 12, 14, 15]         OR 12, 14, 15
 496  [11, 7, 7, 8]            XOR 7, 7, 8
 497  [16, 4, 4, 3]            SLLI 4, 4, 3
 498  [2, 9, 7, 31]            SRLI 9, 7, 31
 499  [3, 9, 1, 521]           BR 9, 1, 521
 500  [20, 4, 17, 4]           ADD 4, 17, 4
 501  [17, 7, 4, 17]           SLTU 7, 4, 17
 502  [20, 12, 18, 12]         ADD 12, 18, 12
 503  [20, 7, 12, 7]           ADD 7, 12, 7
 504  [2, 8, 7, 24]            SRLI 8, 7, 24
 505  [3, 8, 0, 544]           BR 8, 0, 544
 506  [2, 4, 4, 1]             SRLI 4, 4, 1
 507  [16, 12, 7, 31]          SLLI 12, 7, 31
 508  [2, 8, 7, 1]             SRLI 8, 7, 1
 509  [1, 7, 17, 1]            ANDI 7, 17, 1
 510  [10, 4, 4, 7]            OR 4, 4, 7
 511  [10, 4, 4, 12]           OR 4, 4, 12
 512  [0, 6, 6, 1]             ADDI 6, 6, 1
 513  [0, 12, 0, 2047]         ADDI 12, 0, 2047
 514  [0, 7, 8, 0]             ADDI 7, 8, 0
 515  [17, 9, 6, 12]           SLTU 9, 6, 12
 516  [3, 9, 1, 544]           BR 9, 1, 544
 517  [0, 4, 0, 0]             ADDI 4, 0, 0
 518  [0, 6, 0, 2146435072]    ADDI 6, 0, 2146435072
 519  [10, 5, 5, 6]            OR 5, 5, 6
 520  [5, 1]                   JREG 1
 521  [17, 7, 4, 17]           SLTU 7, 4, 17
 522  [8, 8, 12, 18]           SUB 8, 12, 18
 523  [8, 7, 8, 7]             SUB 7, 8, 7
 524  [8, 4, 4, 17]            SUB 4, 4, 17
 525  [10, 8, 4, 7]            OR 8, 4, 7
 526  [3, 8, 0, 564]           BR 8, 0, 564
 527  [0, 8, 0, 2]             ADDI 8, 0, 2
 528  [17, 9, 13, 8]           SLTU 9, 13, 8
 529  [3, 9, 1, 544]           BR 9, 1, 544
 530  [2, 8, 7, 23]            SRLI 8, 7, 23
 531  [3, 8, 1, 544]           BR 8, 1, 544
 532  [0, 12, 0, 2]            ADDI 12, 0, 2
 533  [2, 8, 4, 31]            SRLI 8, 4, 31
 534  [16, 13, 7, 1]           SLLI 13, 7, 1
 535  [10, 8, 13, 8]           OR 8, 13, 8
 536  [0, 6, 6, -1]            ADDI 6, 6, -1
 537  [16, 4, 4, 1]            SLLI 4, 4, 1
 538  [17, 9, 6, 12]           SLTU 9, 6, 12
 539  [3, 9, 1, 513]           BR 9, 1, 513
 540  [2, 13, 7, 22]           SRLI 13, 7, 22
 541  [0, 7, 8, 0]             ADDI 7, 8, 0
 542  [3, 13, 0, 533]          BR 13, 0, 533
 543  [4, 0, 513]              LINK 0, 513
 544  [0, 6, 6, -1]            ADDI 6, 6, -1
 545  [16, 6, 6, 20]           SLLI 6, 6, 20
 546  [1, 12, 4, 7]            ANDI 12, 4, 7
 547  [0, 8, 0, 1]             ADDI 8, 0, 1
 548  [0, 13, 0, 4]            ADDI 13, 0, 4
 549  [2, 4, 4, 3]             SRLI 4, 4, 3
 550  [17, 9, 13, 12]          SLTU 9, 13, 12
 551  [3, 9, 1, 555]           BR 9, 1, 555
 552  [0, 12, 12, -4]          ADDI 12, 12, -4
 553  [18, 8, 12, 0]           SEQZ 8, 12, 0
 554  [9, 8, 4, 8]             AND 8, 4, 8
 555  [16, 12, 7, 29]          SLLI 12, 7, 29
 556  [10, 12, 4, 12]          OR 12, 4, 12
 557  [2, 7, 7, 3]             SRLI 7, 7, 3
 558  [20, 6, 6, 7]            ADD 6, 6, 7
 559  [20, 4, 12, 8]           ADD 4, 12, 8
 560  [17, 7, 4, 12]           SLTU 7, 4, 12
 561  [20, 6, 6, 7]            ADD 6, 6, 7
 562  [10, 5, 6, 5]            OR 5, 6, 5
 563  [5, 1]                   JREG 1
 564  [0, 4, 0, 0]             ADDI 4, 0, 0
 565  [0, 5, 0, 0]             ADDI 5, 0, 0
 566  [5, 1]                   JREG 1
 567  [0, 6, 4, 0]             ADDI 6, 4, 0
 568  [0, 4, 0, 0]             ADDI 4, 0, 0
 569  [2, 9, 5, 31]            SRLI 9, 5, 31
 570  [3, 9, 1, 595]           BR 9, 1, 595
 571  [16, 7, 5, 1]            SLLI 7, 5, 1
 572  [2, 7, 7, 21]            SRLI 7, 7, 21
 573  [0, 8, 0, 1023]          ADDI 8, 0, 1023
 574  [17, 9, 7, 8]            SLTU 9, 7, 8
 575  [3, 9, 1, 595]           BR 9, 1, 595
 576  [0, 8, 0, 1054]          ADDI 8, 0, 1054
 577  [0, 4, 0, -1]            ADDI 4, 0, -1
 578  [17, 9, 8, 7]            SLTU 9, 8, 7
 579  [3, 9, 1, 595]           BR 9, 1, 595
 580  [0, 4, 0, 1048576]       ADDI 4, 0, 1048576
 581  [0, 8, 4, -1]            ADDI 8, 4, -1
 582  [9, 5, 5, 8]             AND 5, 5, 8
 583  [19, 4, 6, 0]            SNEZ 4, 6, 0
 584  [20, 5, 5, 4]            ADD 5, 5, 4
 585  [0, 4, 6, -1]            ADDI 4, 6, -1
 586  [0, 4, 4, 1]             ADDI 4, 4, 1
 587  [18, 6, 4, 0]            SEQZ 6, 4, 0
 588  [20, 8, 6, 8]            ADD 8, 6, 8
 589  [0, 6, 0, 1043]          ADDI 6, 0, 1043
 590  [8, 6, 6, 7]             SUB 6, 6, 7
 591  [20, 5, 5, 8]            ADD 5, 5, 8
 592  [2, 9, 6, 31]            SRLI 9, 6, 31
 593  [3, 9, 1, 596]           BR 9, 1, 596
 594  [15, 4, 5, 6]            SRL 4, 5, 6
 595  [5, 1]                   JREG 1
 596  [0, 6, 0, 1075]          ADDI 6, 0, 1075
 597  [8, 6, 6, 7]             SUB 6, 6, 7
 598  [12, 7, 6, -1]           XORI 7, 6, -1
 599  [16, 5, 5, 1]            SLLI 5, 5, 1
 600  [14, 5, 5, 7]            SLL 5, 5, 7
 601  [15, 4, 4, 6]            SRL 4, 4, 6
 602  [10, 4, 4, 5]            OR 4, 4, 5
 603  [5, 1]                   JREG 1
```

<a id="listing-21"></a>
### Compiled listing 21

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [24, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [24, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [25, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 6, 0, 0]             ADDI 6, 0, 0
  19  [3, 5, 0, 25]            BR 5, 0, 25
  20  [0, 5, 5, -1]            ADDI 5, 5, -1
  21  [20, 6, 6, 4]            ADD 6, 6, 4
  22  [16, 7, 4, 1]            SLLI 7, 4, 1
  23  [11, 4, 7, 4]            XOR 4, 7, 4
  24  [3, 5, 1, 20]            BR 5, 1, 20
  25  [0, 4, 6, 0]             ADDI 4, 6, 0
  26  [5, 1]                   JREG 1
```

<a id="listing-22"></a>
### Compiled listing 22

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [24, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [24, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [25, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 2, 2, -16]           ADDI 2, 2, -16
  19  [7, 0, 2, 12]            SW 0, 2, 12
  20  [3, 5, 0, 28]            BR 5, 0, 28
  21  [6, 6, 2, 12]            LW 6, 2, 12
  22  [0, 5, 5, -1]            ADDI 5, 5, -1
  23  [20, 6, 6, 4]            ADD 6, 6, 4
  24  [7, 6, 2, 12]            SW 6, 2, 12
  25  [16, 6, 4, 1]            SLLI 6, 4, 1
  26  [11, 4, 6, 4]            XOR 4, 6, 4
  27  [3, 5, 1, 21]            BR 5, 1, 21
  28  [6, 4, 2, 12]            LW 4, 2, 12
  29  [0, 2, 2, 16]            ADDI 2, 2, 16
  30  [5, 1]                   JREG 1
```

<a id="listing-23"></a>
### Compiled listing 23

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [24, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [24, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [25, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 6, 0, 1]             ADDI 6, 0, 1
  19  [3, 5, 0, 21]            BR 5, 0, 21
  20  [0, 6, 0, 100]           ADDI 6, 0, 100
  21  [0, 2, 2, -400]          ADDI 2, 2, -400
  22  [0, 7, 0, 0]             ADDI 7, 0, 0
  23  [0, 8, 2, 0]             ADDI 8, 2, 0
  24  [0, 12, 0, 99]           ADDI 12, 0, 99
  25  [4, 0, 30]               LINK 0, 30
  26  [0, 7, 7, 1]             ADDI 7, 7, 1
  27  [7, 14, 13, 0]           SW 14, 13, 0
  28  [11, 9, 7, 6]            XOR 9, 7, 6
  29  [3, 9, 0, 44]            BR 9, 0, 44
  30  [16, 13, 7, 2]           SLLI 13, 7, 2
  31  [20, 13, 8, 13]          ADD 13, 8, 13
  32  [7, 7, 13, 0]            SW 7, 13, 0
  33  [6, 14, 13, 0]           LW 14, 13, 0
  34  [0, 15, 0, 0]            ADDI 15, 0, 0
  35  [0, 16, 15, 0]           ADDI 16, 15, 0
  36  [20, 14, 14, 4]          ADD 14, 14, 4
  37  [16, 15, 4, 1]           SLLI 15, 4, 1
  38  [11, 4, 15, 4]           XOR 4, 15, 4
  39  [3, 5, 1, 26]            BR 5, 1, 26
  40  [0, 15, 16, 1]           ADDI 15, 16, 1
  41  [17, 9, 16, 12]          SLTU 9, 16, 12
  42  [3, 9, 1, 35]            BR 9, 1, 35
  43  [4, 0, 26]               LINK 0, 26
  44  [0, 4, 0, 0]             ADDI 4, 0, 0
  45  [16, 6, 6, 2]            SLLI 6, 6, 2
  46  [0, 5, 2, 0]             ADDI 5, 2, 0
  47  [20, 6, 5, 6]            ADD 6, 5, 6
  48  [0, 7, 0, 1]             ADDI 7, 0, 1
  49  [6, 8, 5, 0]             LW 8, 5, 0
  50  [0, 9, 8, 0]             ADDI 9, 8, 0
  51  [0, 10, 7, 0]            ADDI 10, 7, 0
  52  [0, 8, 0, 0]             ADDI 8, 0, 0
  53  [3, 10, 0, 60]           BR 10, 0, 60
  54  [1, 11, 10, 1]           ANDI 11, 10, 1
  55  [3, 11, 0, 57]           BR 11, 0, 57
  56  [20, 8, 8, 9]            ADD 8, 8, 9
  57  [20, 9, 9, 9]            ADD 9, 9, 9
  58  [2, 10, 10, 1]           SRLI 10, 10, 1
  59  [4, 0, 53]               LINK 0, 53
  60  [20, 4, 8, 4]            ADD 4, 8, 4
  61  [0, 5, 5, 4]             ADDI 5, 5, 4
  62  [0, 7, 7, 1]             ADDI 7, 7, 1
  63  [11, 9, 5, 6]            XOR 9, 5, 6
  64  [3, 9, 1, 49]            BR 9, 1, 49
  65  [0, 2, 2, 400]           ADDI 2, 2, 400
  66  [5, 1]                   JREG 1
```

<a id="listing-24"></a>
### Compiled listing 24

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [24, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [24, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [25, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 2, 2, -32]           ADDI 2, 2, -32
  19  [7, 4, 2, 0]             SW 4, 2, 0
  20  [0, 6, 4, 1]             ADDI 6, 4, 1
  21  [7, 6, 2, 4]             SW 6, 2, 4
  22  [0, 6, 4, 2]             ADDI 6, 4, 2
  23  [7, 6, 2, 8]             SW 6, 2, 8
  24  [0, 6, 4, 3]             ADDI 6, 4, 3
  25  [7, 6, 2, 12]            SW 6, 2, 12
  26  [0, 6, 4, 4]             ADDI 6, 4, 4
  27  [7, 6, 2, 16]            SW 6, 2, 16
  28  [0, 6, 4, 5]             ADDI 6, 4, 5
  29  [7, 6, 2, 20]            SW 6, 2, 20
  30  [0, 6, 4, 6]             ADDI 6, 4, 6
  31  [7, 6, 2, 24]            SW 6, 2, 24
  32  [0, 6, 4, 7]             ADDI 6, 4, 7
  33  [7, 6, 2, 28]            SW 6, 2, 28
  34  [6, 16, 2, 0]            LW 16, 2, 0
  35  [6, 15, 2, 4]            LW 15, 2, 4
  36  [6, 14, 2, 8]            LW 14, 2, 8
  37  [6, 13, 2, 12]           LW 13, 2, 12
  38  [6, 12, 2, 16]           LW 12, 2, 16
  39  [6, 8, 2, 20]            LW 8, 2, 20
  40  [6, 7, 2, 24]            LW 7, 2, 24
  41  [6, 6, 2, 28]            LW 6, 2, 28
  42  [3, 5, 0, 55]            BR 5, 0, 55
  43  [20, 16, 16, 4]          ADD 16, 16, 4
  44  [20, 15, 15, 4]          ADD 15, 15, 4
  45  [20, 14, 14, 4]          ADD 14, 14, 4
  46  [20, 13, 13, 4]          ADD 13, 13, 4
  47  [20, 12, 12, 4]          ADD 12, 12, 4
  48  [20, 8, 8, 4]            ADD 8, 8, 4
  49  [20, 7, 7, 4]            ADD 7, 7, 4
  50  [20, 6, 6, 4]            ADD 6, 6, 4
  51  [16, 17, 4, 1]           SLLI 17, 4, 1
  52  [0, 5, 5, -1]            ADDI 5, 5, -1
  53  [11, 4, 17, 4]           XOR 4, 17, 4
  54  [3, 5, 1, 43]            BR 5, 1, 43
  55  [0, 4, 0, 0]             ADDI 4, 0, 0
  56  [7, 16, 2, 0]            SW 16, 2, 0
  57  [7, 15, 2, 4]            SW 15, 2, 4
  58  [7, 14, 2, 8]            SW 14, 2, 8
  59  [7, 13, 2, 12]           SW 13, 2, 12
  60  [7, 12, 2, 16]           SW 12, 2, 16
  61  [7, 8, 2, 20]            SW 8, 2, 20
  62  [7, 7, 2, 24]            SW 7, 2, 24
  63  [7, 6, 2, 28]            SW 6, 2, 28
  64  [0, 5, 0, 1]             ADDI 5, 0, 1
  65  [0, 6, 2, 0]             ADDI 6, 2, 0
  66  [0, 7, 0, 9]             ADDI 7, 0, 9
  67  [6, 8, 6, 0]             LW 8, 6, 0
  68  [0, 9, 8, 0]             ADDI 9, 8, 0
  69  [0, 10, 5, 0]            ADDI 10, 5, 0
  70  [0, 8, 0, 0]             ADDI 8, 0, 0
  71  [3, 10, 0, 78]           BR 10, 0, 78
  72  [1, 11, 10, 1]           ANDI 11, 10, 1
  73  [3, 11, 0, 75]           BR 11, 0, 75
  74  [20, 8, 8, 9]            ADD 8, 8, 9
  75  [20, 9, 9, 9]            ADD 9, 9, 9
  76  [2, 10, 10, 1]           SRLI 10, 10, 1
  77  [4, 0, 71]               LINK 0, 71
  78  [20, 4, 8, 4]            ADD 4, 8, 4
  79  [0, 5, 5, 1]             ADDI 5, 5, 1
  80  [0, 6, 6, 4]             ADDI 6, 6, 4
  81  [11, 9, 5, 7]            XOR 9, 5, 7
  82  [3, 9, 1, 67]            BR 9, 1, 67
  83  [0, 2, 2, 32]            ADDI 2, 2, 32
  84  [5, 1]                   JREG 1
```

<a id="listing-25"></a>
### Compiled listing 25

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [24, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [24, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [25, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [9, 4, 5, 4]             AND 4, 5, 4
  19  [5, 1]                   JREG 1
```

<a id="listing-26"></a>
### Compiled listing 26

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [24, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [24, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [25, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [10, 4, 5, 4]            OR 4, 5, 4
  19  [5, 1]                   JREG 1
```

<a id="listing-27"></a>
### Compiled listing 27

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [24, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [24, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [25, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [11, 4, 5, 4]            XOR 4, 5, 4
  19  [5, 1]                   JREG 1
```

<a id="listing-28"></a>
### Compiled listing 28

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [24, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [24, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [25, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 2, 2, -16]           ADDI 2, 2, -16
  19  [7, 0, 2, 12]            SW 0, 2, 12
  20  [3, 5, 0, 26]            BR 5, 0, 26
  21  [0, 5, 5, -1]            ADDI 5, 5, -1
  22  [26, 4, 2, 12]           ADDM 4, 2, 12
  23  [16, 6, 4, 1]            SLLI 6, 4, 1
  24  [11, 4, 6, 4]            XOR 4, 6, 4
  25  [3, 5, 1, 21]            BR 5, 1, 21
  26  [6, 4, 2, 12]            LW 4, 2, 12
  27  [0, 2, 2, 16]            ADDI 2, 2, 16
  28  [5, 1]                   JREG 1
```

<a id="listing-29"></a>
### Compiled listing 29

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [24, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [24, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [25, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 6, 0, 1]             ADDI 6, 0, 1
  19  [3, 5, 0, 21]            BR 5, 0, 21
  20  [0, 6, 0, 100]           ADDI 6, 0, 100
  21  [0, 2, 2, -400]          ADDI 2, 2, -400
  22  [0, 7, 0, 0]             ADDI 7, 0, 0
  23  [0, 8, 2, 0]             ADDI 8, 2, 0
  24  [0, 12, 0, 99]           ADDI 12, 0, 99
  25  [4, 0, 29]               LINK 0, 29
  26  [0, 7, 7, 1]             ADDI 7, 7, 1
  27  [11, 9, 7, 6]            XOR 9, 7, 6
  28  [3, 9, 0, 42]            BR 9, 0, 42
  29  [0, 14, 0, 0]            ADDI 14, 0, 0
  30  [16, 13, 7, 2]           SLLI 13, 7, 2
  31  [20, 13, 8, 13]          ADD 13, 8, 13
  32  [7, 7, 13, 0]            SW 7, 13, 0
  33  [26, 4, 13, 0]           ADDM 4, 13, 0
  34  [0, 15, 14, 0]           ADDI 15, 14, 0
  35  [16, 14, 4, 1]           SLLI 14, 4, 1
  36  [11, 4, 14, 4]           XOR 4, 14, 4
  37  [3, 5, 1, 26]            BR 5, 1, 26
  38  [0, 14, 15, 1]           ADDI 14, 15, 1
  39  [17, 9, 15, 12]          SLTU 9, 15, 12
  40  [3, 9, 1, 33]            BR 9, 1, 33
  41  [4, 0, 26]               LINK 0, 26
  42  [0, 4, 0, 0]             ADDI 4, 0, 0
  43  [16, 6, 6, 2]            SLLI 6, 6, 2
  44  [0, 5, 2, 0]             ADDI 5, 2, 0
  45  [20, 6, 5, 6]            ADD 6, 5, 6
  46  [0, 7, 0, 1]             ADDI 7, 0, 1
  47  [6, 8, 5, 0]             LW 8, 5, 0
  48  [0, 9, 8, 0]             ADDI 9, 8, 0
  49  [0, 10, 7, 0]            ADDI 10, 7, 0
  50  [0, 8, 0, 0]             ADDI 8, 0, 0
  51  [3, 10, 0, 58]           BR 10, 0, 58
  52  [1, 11, 10, 1]           ANDI 11, 10, 1
  53  [3, 11, 0, 55]           BR 11, 0, 55
  54  [20, 8, 8, 9]            ADD 8, 8, 9
  55  [20, 9, 9, 9]            ADD 9, 9, 9
  56  [2, 10, 10, 1]           SRLI 10, 10, 1
  57  [4, 0, 51]               LINK 0, 51
  58  [20, 4, 8, 4]            ADD 4, 8, 4
  59  [0, 5, 5, 4]             ADDI 5, 5, 4
  60  [0, 7, 7, 1]             ADDI 7, 7, 1
  61  [11, 9, 5, 6]            XOR 9, 5, 6
  62  [3, 9, 1, 47]            BR 9, 1, 47
  63  [0, 2, 2, 400]           ADDI 2, 2, 400
  64  [5, 1]                   JREG 1
```

<a id="listing-30"></a>
### Compiled listing 30

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [24, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [24, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [25, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 2, 2, -32]           ADDI 2, 2, -32
  19  [7, 4, 2, 0]             SW 4, 2, 0
  20  [0, 6, 4, 1]             ADDI 6, 4, 1
  21  [7, 6, 2, 4]             SW 6, 2, 4
  22  [0, 6, 4, 2]             ADDI 6, 4, 2
  23  [7, 6, 2, 8]             SW 6, 2, 8
  24  [0, 6, 4, 3]             ADDI 6, 4, 3
  25  [7, 6, 2, 12]            SW 6, 2, 12
  26  [0, 6, 4, 4]             ADDI 6, 4, 4
  27  [7, 6, 2, 16]            SW 6, 2, 16
  28  [0, 6, 4, 5]             ADDI 6, 4, 5
  29  [7, 6, 2, 20]            SW 6, 2, 20
  30  [0, 6, 4, 6]             ADDI 6, 4, 6
  31  [7, 6, 2, 24]            SW 6, 2, 24
  32  [0, 6, 4, 7]             ADDI 6, 4, 7
  33  [7, 6, 2, 28]            SW 6, 2, 28
  34  [3, 5, 0, 55]            BR 5, 0, 55
  35  [0, 6, 2, 4]             ADDI 6, 2, 4
  36  [0, 7, 2, 8]             ADDI 7, 2, 8
  37  [0, 8, 2, 12]            ADDI 8, 2, 12
  38  [0, 12, 2, 16]           ADDI 12, 2, 16
  39  [0, 13, 2, 20]           ADDI 13, 2, 20
  40  [0, 14, 2, 24]           ADDI 14, 2, 24
  41  [0, 15, 2, 28]           ADDI 15, 2, 28
  42  [0, 16, 2, 0]            ADDI 16, 2, 0
  43  [26, 4, 16, 0]           ADDM 4, 16, 0
  44  [26, 4, 6, 0]            ADDM 4, 6, 0
  45  [26, 4, 7, 0]            ADDM 4, 7, 0
  46  [26, 4, 8, 0]            ADDM 4, 8, 0
  47  [26, 4, 12, 0]           ADDM 4, 12, 0
  48  [26, 4, 13, 0]           ADDM 4, 13, 0
  49  [26, 4, 14, 0]           ADDM 4, 14, 0
  50  [26, 4, 15, 0]           ADDM 4, 15, 0
  51  [16, 17, 4, 1]           SLLI 17, 4, 1
  52  [0, 5, 5, -1]            ADDI 5, 5, -1
  53  [11, 4, 17, 4]           XOR 4, 17, 4
  54  [3, 5, 1, 43]            BR 5, 1, 43
  55  [0, 4, 0, 0]             ADDI 4, 0, 0
  56  [0, 5, 0, 1]             ADDI 5, 0, 1
  57  [0, 6, 2, 0]             ADDI 6, 2, 0
  58  [0, 7, 0, 9]             ADDI 7, 0, 9
  59  [6, 8, 6, 0]             LW 8, 6, 0
  60  [0, 9, 8, 0]             ADDI 9, 8, 0
  61  [0, 10, 5, 0]            ADDI 10, 5, 0
  62  [0, 8, 0, 0]             ADDI 8, 0, 0
  63  [3, 10, 0, 70]           BR 10, 0, 70
  64  [1, 11, 10, 1]           ANDI 11, 10, 1
  65  [3, 11, 0, 67]           BR 11, 0, 67
  66  [20, 8, 8, 9]            ADD 8, 8, 9
  67  [20, 9, 9, 9]            ADD 9, 9, 9
  68  [2, 10, 10, 1]           SRLI 10, 10, 1
  69  [4, 0, 63]               LINK 0, 63
  70  [20, 4, 8, 4]            ADD 4, 8, 4
  71  [0, 5, 5, 1]             ADDI 5, 5, 1
  72  [0, 6, 6, 4]             ADDI 6, 6, 4
  73  [11, 9, 5, 7]            XOR 9, 5, 7
  74  [3, 9, 1, 59]            BR 9, 1, 59
  75  [0, 2, 2, 32]            ADDI 2, 2, 32
  76  [5, 1]                   JREG 1
```

<a id="listing-31"></a>
### Compiled listing 31

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [24, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [24, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [25, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 6, 0, 1]             ADDI 6, 0, 1
  19  [3, 5, 0, 21]            BR 5, 0, 21
  20  [0, 6, 0, 100]           ADDI 6, 0, 100
  21  [0, 2, 2, -400]          ADDI 2, 2, -400
  22  [0, 7, 0, 0]             ADDI 7, 0, 0
  23  [0, 8, 2, 0]             ADDI 8, 2, 0
  24  [0, 12, 0, 99]           ADDI 12, 0, 99
  25  [4, 0, 29]               LINK 0, 29
  26  [0, 7, 7, 1]             ADDI 7, 7, 1
  27  [11, 9, 7, 6]            XOR 9, 7, 6
  28  [3, 9, 0, 43]            BR 9, 0, 43
  29  [16, 13, 7, 2]           SLLI 13, 7, 2
  30  [20, 13, 8, 13]          ADD 13, 8, 13
  31  [7, 7, 13, 0]            SW 7, 13, 0
  32  [26, 0, 13]              MBIND 0, 13
  33  [0, 13, 0, 0]            ADDI 13, 0, 0
  34  [29, 0, 4]               MADD 0, 4
  35  [0, 14, 13, 0]           ADDI 14, 13, 0
  36  [16, 13, 4, 1]           SLLI 13, 4, 1
  37  [11, 4, 13, 4]           XOR 4, 13, 4
  38  [3, 5, 1, 26]            BR 5, 1, 26
  39  [0, 13, 14, 1]           ADDI 13, 14, 1
  40  [17, 9, 14, 12]          SLTU 9, 14, 12
  41  [3, 9, 1, 34]            BR 9, 1, 34
  42  [4, 0, 26]               LINK 0, 26
  43  [0, 4, 0, 0]             ADDI 4, 0, 0
  44  [16, 6, 6, 2]            SLLI 6, 6, 2
  45  [0, 5, 2, 0]             ADDI 5, 2, 0
  46  [20, 6, 5, 6]            ADD 6, 5, 6
  47  [0, 7, 0, 1]             ADDI 7, 0, 1
  48  [6, 8, 5, 0]             LW 8, 5, 0
  49  [0, 9, 8, 0]             ADDI 9, 8, 0
  50  [0, 10, 7, 0]            ADDI 10, 7, 0
  51  [0, 8, 0, 0]             ADDI 8, 0, 0
  52  [3, 10, 0, 59]           BR 10, 0, 59
  53  [1, 11, 10, 1]           ANDI 11, 10, 1
  54  [3, 11, 0, 56]           BR 11, 0, 56
  55  [20, 8, 8, 9]            ADD 8, 8, 9
  56  [20, 9, 9, 9]            ADD 9, 9, 9
  57  [2, 10, 10, 1]           SRLI 10, 10, 1
  58  [4, 0, 52]               LINK 0, 52
  59  [20, 4, 8, 4]            ADD 4, 8, 4
  60  [0, 5, 5, 4]             ADDI 5, 5, 4
  61  [0, 7, 7, 1]             ADDI 7, 7, 1
  62  [11, 9, 5, 6]            XOR 9, 5, 6
  63  [3, 9, 1, 48]            BR 9, 1, 48
  64  [0, 2, 2, 400]           ADDI 2, 2, 400
  65  [5, 1]                   JREG 1
```

<a id="listing-32"></a>
### Compiled listing 32

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [24, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [24, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [25, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 2, 2, -32]           ADDI 2, 2, -32
  19  [7, 4, 2, 0]             SW 4, 2, 0
  20  [0, 6, 4, 1]             ADDI 6, 4, 1
  21  [0, 7, 2, 4]             ADDI 7, 2, 4
  22  [7, 6, 2, 4]             SW 6, 2, 4
  23  [0, 6, 4, 2]             ADDI 6, 4, 2
  24  [0, 8, 2, 8]             ADDI 8, 2, 8
  25  [7, 6, 2, 8]             SW 6, 2, 8
  26  [0, 6, 4, 3]             ADDI 6, 4, 3
  27  [0, 12, 2, 12]           ADDI 12, 2, 12
  28  [7, 6, 2, 12]            SW 6, 2, 12
  29  [0, 6, 4, 4]             ADDI 6, 4, 4
  30  [0, 13, 2, 16]           ADDI 13, 2, 16
  31  [7, 6, 2, 16]            SW 6, 2, 16
  32  [0, 6, 4, 5]             ADDI 6, 4, 5
  33  [0, 14, 2, 20]           ADDI 14, 2, 20
  34  [7, 6, 2, 20]            SW 6, 2, 20
  35  [0, 6, 4, 6]             ADDI 6, 4, 6
  36  [0, 15, 2, 24]           ADDI 15, 2, 24
  37  [7, 6, 2, 24]            SW 6, 2, 24
  38  [0, 6, 4, 7]             ADDI 6, 4, 7
  39  [0, 16, 2, 28]           ADDI 16, 2, 28
  40  [7, 6, 2, 28]            SW 6, 2, 28
  41  [0, 6, 2, 0]             ADDI 6, 2, 0
  42  [26, 0, 6]               MBIND 0, 6
  43  [26, 1, 7]               MBIND 1, 7
  44  [26, 2, 8]               MBIND 2, 8
  45  [26, 3, 12]              MBIND 3, 12
  46  [26, 4, 13]              MBIND 4, 13
  47  [26, 5, 14]              MBIND 5, 14
  48  [26, 6, 15]              MBIND 6, 15
  49  [26, 7, 16]              MBIND 7, 16
  50  [3, 5, 0, 63]            BR 5, 0, 63
  51  [29, 0, 4]               MADD 0, 4
  52  [29, 1, 4]               MADD 1, 4
  53  [29, 2, 4]               MADD 2, 4
  54  [29, 3, 4]               MADD 3, 4
  55  [29, 4, 4]               MADD 4, 4
  56  [29, 5, 4]               MADD 5, 4
  57  [29, 6, 4]               MADD 6, 4
  58  [29, 7, 4]               MADD 7, 4
  59  [16, 7, 4, 1]            SLLI 7, 4, 1
  60  [0, 5, 5, -1]            ADDI 5, 5, -1
  61  [11, 4, 7, 4]            XOR 4, 7, 4
  62  [3, 5, 1, 51]            BR 5, 1, 51
  63  [0, 4, 0, 0]             ADDI 4, 0, 0
  64  [0, 5, 0, 1]             ADDI 5, 0, 1
  65  [0, 7, 0, 9]             ADDI 7, 0, 9
  66  [6, 8, 6, 0]             LW 8, 6, 0
  67  [0, 9, 8, 0]             ADDI 9, 8, 0
  68  [0, 10, 5, 0]            ADDI 10, 5, 0
  69  [0, 8, 0, 0]             ADDI 8, 0, 0
  70  [3, 10, 0, 77]           BR 10, 0, 77
  71  [1, 11, 10, 1]           ANDI 11, 10, 1
  72  [3, 11, 0, 74]           BR 11, 0, 74
  73  [20, 8, 8, 9]            ADD 8, 8, 9
  74  [20, 9, 9, 9]            ADD 9, 9, 9
  75  [2, 10, 10, 1]           SRLI 10, 10, 1
  76  [4, 0, 70]               LINK 0, 70
  77  [20, 4, 8, 4]            ADD 4, 8, 4
  78  [0, 5, 5, 1]             ADDI 5, 5, 1
  79  [0, 6, 6, 4]             ADDI 6, 6, 4
  80  [11, 9, 5, 7]            XOR 9, 5, 7
  81  [3, 9, 1, 66]            BR 9, 1, 66
  82  [0, 2, 2, 32]            ADDI 2, 2, 32
  83  [5, 1]                   JREG 1
```

<a id="listing-33"></a>
### Compiled listing 33

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [24, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [24, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [25, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 6, 0, 1]             ADDI 6, 0, 1
  19  [3, 5, 0, 21]            BR 5, 0, 21
  20  [0, 6, 0, 100]           ADDI 6, 0, 100
  21  [0, 2, 2, -400]          ADDI 2, 2, -400
  22  [0, 7, 0, 0]             ADDI 7, 0, 0
  23  [0, 8, 2, 0]             ADDI 8, 2, 0
  24  [0, 12, 0, 99]           ADDI 12, 0, 99
  25  [4, 0, 30]               LINK 0, 30
  26  [30, 0]                  MFLUSH 0
  27  [0, 7, 7, 1]             ADDI 7, 7, 1
  28  [11, 9, 7, 6]            XOR 9, 7, 6
  29  [3, 9, 0, 44]            BR 9, 0, 44
  30  [16, 13, 7, 2]           SLLI 13, 7, 2
  31  [20, 13, 8, 13]          ADD 13, 8, 13
  32  [7, 7, 13, 0]            SW 7, 13, 0
  33  [26, 0, 13]              MBIND 0, 13
  34  [0, 13, 0, 0]            ADDI 13, 0, 0
  35  [29, 0, 4]               MADD 0, 4
  36  [0, 14, 13, 0]           ADDI 14, 13, 0
  37  [16, 13, 4, 1]           SLLI 13, 4, 1
  38  [11, 4, 13, 4]           XOR 4, 13, 4
  39  [3, 5, 1, 26]            BR 5, 1, 26
  40  [0, 13, 14, 1]           ADDI 13, 14, 1
  41  [17, 9, 14, 12]          SLTU 9, 14, 12
  42  [3, 9, 1, 35]            BR 9, 1, 35
  43  [4, 0, 26]               LINK 0, 26
  44  [0, 4, 0, 0]             ADDI 4, 0, 0
  45  [16, 6, 6, 2]            SLLI 6, 6, 2
  46  [0, 5, 2, 0]             ADDI 5, 2, 0
  47  [20, 6, 5, 6]            ADD 6, 5, 6
  48  [0, 7, 0, 1]             ADDI 7, 0, 1
  49  [6, 8, 5, 0]             LW 8, 5, 0
  50  [0, 9, 8, 0]             ADDI 9, 8, 0
  51  [0, 10, 7, 0]            ADDI 10, 7, 0
  52  [0, 8, 0, 0]             ADDI 8, 0, 0
  53  [3, 10, 0, 60]           BR 10, 0, 60
  54  [1, 11, 10, 1]           ANDI 11, 10, 1
  55  [3, 11, 0, 57]           BR 11, 0, 57
  56  [20, 8, 8, 9]            ADD 8, 8, 9
  57  [20, 9, 9, 9]            ADD 9, 9, 9
  58  [2, 10, 10, 1]           SRLI 10, 10, 1
  59  [4, 0, 53]               LINK 0, 53
  60  [20, 4, 8, 4]            ADD 4, 8, 4
  61  [0, 5, 5, 4]             ADDI 5, 5, 4
  62  [0, 7, 7, 1]             ADDI 7, 7, 1
  63  [11, 9, 5, 6]            XOR 9, 5, 6
  64  [3, 9, 1, 49]            BR 9, 1, 49
  65  [0, 2, 2, 400]           ADDI 2, 2, 400
  66  [5, 1]                   JREG 1
```

<a id="listing-34"></a>
### Compiled listing 34

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [24, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [24, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [25, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 2, 2, -32]           ADDI 2, 2, -32
  19  [7, 4, 2, 0]             SW 4, 2, 0
  20  [0, 6, 4, 1]             ADDI 6, 4, 1
  21  [0, 7, 2, 4]             ADDI 7, 2, 4
  22  [7, 6, 2, 4]             SW 6, 2, 4
  23  [0, 6, 4, 2]             ADDI 6, 4, 2
  24  [0, 8, 2, 8]             ADDI 8, 2, 8
  25  [7, 6, 2, 8]             SW 6, 2, 8
  26  [0, 6, 4, 3]             ADDI 6, 4, 3
  27  [0, 12, 2, 12]           ADDI 12, 2, 12
  28  [7, 6, 2, 12]            SW 6, 2, 12
  29  [0, 6, 4, 4]             ADDI 6, 4, 4
  30  [0, 13, 2, 16]           ADDI 13, 2, 16
  31  [7, 6, 2, 16]            SW 6, 2, 16
  32  [0, 6, 4, 5]             ADDI 6, 4, 5
  33  [0, 14, 2, 20]           ADDI 14, 2, 20
  34  [7, 6, 2, 20]            SW 6, 2, 20
  35  [0, 6, 4, 6]             ADDI 6, 4, 6
  36  [0, 15, 2, 24]           ADDI 15, 2, 24
  37  [7, 6, 2, 24]            SW 6, 2, 24
  38  [0, 6, 4, 7]             ADDI 6, 4, 7
  39  [0, 16, 2, 28]           ADDI 16, 2, 28
  40  [7, 6, 2, 28]            SW 6, 2, 28
  41  [0, 6, 2, 0]             ADDI 6, 2, 0
  42  [26, 0, 6]               MBIND 0, 6
  43  [26, 1, 7]               MBIND 1, 7
  44  [26, 2, 8]               MBIND 2, 8
  45  [26, 3, 12]              MBIND 3, 12
  46  [26, 4, 13]              MBIND 4, 13
  47  [26, 5, 14]              MBIND 5, 14
  48  [26, 6, 15]              MBIND 6, 15
  49  [26, 7, 16]              MBIND 7, 16
  50  [3, 5, 0, 63]            BR 5, 0, 63
  51  [29, 0, 4]               MADD 0, 4
  52  [29, 1, 4]               MADD 1, 4
  53  [29, 2, 4]               MADD 2, 4
  54  [29, 3, 4]               MADD 3, 4
  55  [29, 4, 4]               MADD 4, 4
  56  [29, 5, 4]               MADD 5, 4
  57  [29, 6, 4]               MADD 6, 4
  58  [29, 7, 4]               MADD 7, 4
  59  [16, 7, 4, 1]            SLLI 7, 4, 1
  60  [0, 5, 5, -1]            ADDI 5, 5, -1
  61  [11, 4, 7, 4]            XOR 4, 7, 4
  62  [3, 5, 1, 51]            BR 5, 1, 51
  63  [30, 0]                  MFLUSH 0
  64  [30, 1]                  MFLUSH 1
  65  [30, 2]                  MFLUSH 2
  66  [30, 3]                  MFLUSH 3
  67  [30, 4]                  MFLUSH 4
  68  [30, 5]                  MFLUSH 5
  69  [30, 6]                  MFLUSH 6
  70  [30, 7]                  MFLUSH 7
  71  [0, 4, 0, 0]             ADDI 4, 0, 0
  72  [0, 5, 0, 1]             ADDI 5, 0, 1
  73  [0, 7, 0, 9]             ADDI 7, 0, 9
  74  [6, 8, 6, 0]             LW 8, 6, 0
  75  [0, 9, 8, 0]             ADDI 9, 8, 0
  76  [0, 10, 5, 0]            ADDI 10, 5, 0
  77  [0, 8, 0, 0]             ADDI 8, 0, 0
  78  [3, 10, 0, 85]           BR 10, 0, 85
  79  [1, 11, 10, 1]           ANDI 11, 10, 1
  80  [3, 11, 0, 82]           BR 11, 0, 82
  81  [20, 8, 8, 9]            ADD 8, 8, 9
  82  [20, 9, 9, 9]            ADD 9, 9, 9
  83  [2, 10, 10, 1]           SRLI 10, 10, 1
  84  [4, 0, 78]               LINK 0, 78
  85  [20, 4, 8, 4]            ADD 4, 8, 4
  86  [0, 5, 5, 1]             ADDI 5, 5, 1
  87  [0, 6, 6, 4]             ADDI 6, 6, 4
  88  [11, 9, 5, 7]            XOR 9, 5, 7
  89  [3, 9, 1, 74]            BR 9, 1, 74
  90  [0, 2, 2, 32]            ADDI 2, 2, 32
  91  [5, 1]                   JREG 1
```

<a id="listing-35"></a>
### Compiled listing 35

Address | encoded fields | decoded instruction and operands

```text
   0  [3, 5, 0, 14]            BR 5, 0, 14
   1  [0, 6, 4, 0]             ADDI 6, 4, 0
   2  [0, 4, 0, 1]             ADDI 4, 0, 1
   3  [4, 0, 8]                LINK 0, 8
   4  [21, 4, 7, 4]            MUL 4, 7, 4
   5  [2, 5, 5, 1]             SRLI 5, 5, 1
   6  [21, 6, 6, 6]            MUL 6, 6, 6
   7  [3, 5, 0, 13]            BR 5, 0, 13
   8  [1, 8, 5, 1]             ANDI 8, 5, 1
   9  [0, 7, 6, 0]             ADDI 7, 6, 0
  10  [3, 8, 1, 4]             BR 8, 1, 4
  11  [0, 7, 0, 1]             ADDI 7, 0, 1
  12  [4, 0, 4]                LINK 0, 4
  13  [5, 1]                   JREG 1
  14  [0, 4, 0, 1]             ADDI 4, 0, 1
  15  [5, 1]                   JREG 1
  16  [0, 2, 2, -16]           ADDI 2, 2, -16
  17  [7, 1, 2, 12]            SW 1, 2, 12
  18  [7, 3, 2, 8]             SW 3, 2, 8
  19  [0, 3, 4, 0]             ADDI 3, 4, 0
  20  [6, 4, 4, 0]             LW 4, 4, 0
  21  [6, 5, 3, 4]             LW 5, 3, 4
  22  [4, 1, 0]                LINK 1, 0
  23  [7, 4, 3, 8]             SW 4, 3, 8
  24  [6, 1, 2, 12]            LW 1, 2, 12
  25  [6, 3, 2, 8]             LW 3, 2, 8
  26  [0, 2, 2, 16]            ADDI 2, 2, 16
  27  [5, 1]                   JREG 1
```

<a id="listing-36"></a>
### Compiled listing 36

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [0, 2, 2, -16]           ADDI 2, 2, -16
  13  [11, 12, 4, 5]           XOR 12, 4, 5
  14  [19, 13, 12, 0]          SNEZ 13, 12, 0
  15  [17, 14, 4, 5]           SLTU 14, 4, 5
  16  [12, 15, 14, 1]          XORI 15, 14, 1
  17  [17, 16, 5, 4]           SLTU 16, 5, 4
  18  [12, 17, 16, 1]          XORI 17, 16, 1
  19  [7, 4, 2, 12]            SW 4, 2, 12
  20  [7, 5, 2, 8]             SW 5, 2, 8
  21  [6, 8, 2, 12]            LW 8, 2, 12
  22  [6, 6, 2, 8]             LW 6, 2, 8
  23  [13, 7, 5, 1]            ORI 7, 5, 1
  24  [23, 18, 4, 7]           DIVU 18, 4, 7
  25  [21, 19, 18, 7]          MUL 19, 18, 7
  26  [8, 19, 4, 19]           SUB 19, 4, 19
  27  [20, 20, 5, 4]           ADD 20, 5, 4
  28  [8, 21, 4, 5]            SUB 21, 4, 5
  29  [21, 20, 20, 21]         MUL 20, 20, 21
  30  [11, 18, 18, 20]         XOR 18, 18, 20
  31  [11, 18, 18, 19]         XOR 18, 18, 19
  32  [14, 19, 4, 5]           SLL 19, 4, 5
  33  [15, 20, 4, 5]           SRL 20, 4, 5
  34  [10, 19, 19, 20]         OR 19, 19, 20
  35  [12, 20, 4, -1]          XORI 20, 4, -1
  36  [9, 20, 20, 5]           AND 20, 20, 5
  37  [8, 21, 0, 5]            SUB 21, 0, 5
  38  [10, 21, 21, 4]          OR 21, 21, 4
  39  [11, 20, 20, 21]         XOR 20, 20, 21
  40  [20, 19, 19, 20]         ADD 19, 19, 20
  41  [20, 18, 19, 18]         ADD 18, 19, 18
  42  [16, 16, 16, 1]          SLLI 16, 16, 1
  43  [10, 14, 16, 14]         OR 14, 16, 14
  44  [16, 17, 17, 2]          SLLI 17, 17, 2
  45  [10, 14, 14, 17]         OR 14, 14, 17
  46  [16, 15, 15, 3]          SLLI 15, 15, 3
  47  [10, 14, 14, 15]         OR 14, 14, 15
  48  [11, 14, 18, 14]         XOR 14, 18, 14
  49  [18, 12, 12, 0]          SEQZ 12, 12, 0
  50  [16, 13, 13, 1]          SLLI 13, 13, 1
  51  [10, 12, 13, 12]         OR 12, 13, 12
  52  [20, 12, 14, 12]         ADD 12, 14, 12
  53  [3, 4, 0, 56]            BR 4, 0, 56
  54  [0, 8, 8, 1]             ADDI 8, 8, 1
  55  [3, 8, 1, 59]            BR 8, 1, 59
  56  [3, 5, 1, 60]            BR 5, 1, 60
  57  [0, 6, 6, -1]            ADDI 6, 6, -1
  58  [3, 6, 0, 60]            BR 6, 0, 60
  59  [11, 12, 8, 12]          XOR 12, 8, 12
  60  [1, 13, 5, 31]           ANDI 13, 5, 31
  61  [0, 14, 5, 0]            ADDI 14, 5, 0
  62  [3, 4, 0, 64]            BR 4, 0, 64
  63  [0, 14, 6, 0]            ADDI 14, 6, 0
  64  [20, 12, 12, 14]         ADD 12, 12, 14
  65  [8, 14, 5, 4]            SUB 14, 5, 4
  66  [20, 8, 14, 8]           ADD 8, 14, 8
  67  [21, 8, 8, 7]            MUL 8, 8, 7
  68  [23, 7, 8, 7]            DIVU 7, 8, 7
  69  [13, 8, 4, 1]            ORI 8, 4, 1
  70  [24, 7, 7, 8]            REMU 7, 7, 8
  71  [0, 8, 0, -1]            ADDI 8, 0, -1
  72  [15, 8, 8, 13]           SRL 8, 8, 13
  73  [9, 4, 8, 4]             AND 4, 8, 4
  74  [9, 4, 4, 7]             AND 4, 4, 7
  75  [10, 4, 4, 5]            OR 4, 4, 5
  76  [11, 4, 4, 6]            XOR 4, 4, 6
  77  [0, 7, 4, 1]             ADDI 7, 4, 1
  78  [11, 6, 7, 6]            XOR 6, 7, 6
  79  [20, 6, 12, 6]           ADD 6, 12, 6
  80  [16, 5, 5, 16]           SLLI 5, 5, 16
  81  [2, 5, 5, 16]            SRLI 5, 5, 16
  82  [11, 5, 6, 5]            XOR 5, 6, 5
  83  [20, 4, 4, 5]            ADD 4, 4, 5
  84  [0, 4, 4, 13]            ADDI 4, 4, 13
  85  [0, 2, 2, 16]            ADDI 2, 2, 16
  86  [5, 1]                   JREG 1
```

<a id="listing-37"></a>
### Compiled listing 37

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [0, 2, 2, -32]           ADDI 2, 2, -32
  13  [7, 1, 2, 28]            SW 1, 2, 28
  14  [7, 3, 2, 24]            SW 3, 2, 24
  15  [7, 22, 2, 20]           SW 22, 2, 20
  16  [7, 23, 2, 16]           SW 23, 2, 16
  17  [7, 24, 2, 12]           SW 24, 2, 12
  18  [7, 25, 2, 8]            SW 25, 2, 8
  19  [0, 22, 5, 0]            ADDI 22, 5, 0
  20  [0, 23, 4, 0]            ADDI 23, 4, 0
  21  [0, 4, 0, 65536]         ADDI 4, 0, 65536
  22  [0, 4, 4, -1]            ADDI 4, 4, -1
  23  [9, 5, 23, 4]            AND 5, 23, 4
  24  [0, 6, 0, 4294934528]    ADDI 6, 0, 4294934528
  25  [20, 5, 5, 6]            ADD 5, 5, 6
  26  [9, 4, 22, 4]            AND 4, 22, 4
  27  [0, 24, 4, 1]            ADDI 24, 4, 1
  28  [22, 4, 5, 24]           MULH 4, 5, 24
  29  [21, 5, 5, 24]           MUL 5, 5, 24
  30  [0, 3, 5, 17]            ADDI 3, 5, 17
  31  [17, 5, 3, 5]            SLTU 5, 3, 5
  32  [20, 5, 4, 5]            ADD 5, 4, 5
  33  [0, 4, 3, 0]             ADDI 4, 3, 0
  34  [0, 6, 24, 0]            ADDI 6, 24, 0
  35  [0, 7, 0, 0]             ADDI 7, 0, 0
  36  [4, 1, 67]               LINK 1, 67
  37  [0, 25, 4, 0]            ADDI 25, 4, 0
  38  [21, 24, 4, 24]          MUL 24, 4, 24
  39  [1, 4, 23, 255]          ANDI 4, 23, 255
  40  [4, 1, 129]              LINK 1, 129
  41  [0, 23, 4, 0]            ADDI 23, 4, 0
  42  [1, 4, 22, 15]           ANDI 4, 22, 15
  43  [0, 4, 4, 1]             ADDI 4, 4, 1
  44  [4, 1, 129]              LINK 1, 129
  45  [0, 5, 4, 0]             ADDI 5, 4, 0
  46  [0, 4, 23, 0]            ADDI 4, 23, 0
  47  [4, 1, 156]              LINK 1, 156
  48  [4, 1, 291]              LINK 1, 291
  49  [0, 7, 0, 1073217536]    ADDI 7, 0, 1073217536
  50  [0, 6, 0, 0]             ADDI 6, 0, 0
  51  [4, 1, 330]              LINK 1, 330
  52  [0, 6, 4, 0]             ADDI 6, 4, 0
  53  [0, 7, 5, 0]             ADDI 7, 5, 0
  54  [4, 1, 330]              LINK 1, 330
  55  [20, 3, 3, 25]           ADD 3, 3, 25
  56  [8, 3, 3, 24]            SUB 3, 3, 24
  57  [4, 1, 543]              LINK 1, 543
  58  [11, 4, 3, 4]            XOR 4, 3, 4
  59  [6, 1, 2, 28]            LW 1, 2, 28
  60  [6, 3, 2, 24]            LW 3, 2, 24
  61  [6, 22, 2, 20]           LW 22, 2, 20
  62  [6, 23, 2, 16]           LW 23, 2, 16
  63  [6, 24, 2, 12]           LW 24, 2, 12
  64  [6, 25, 2, 8]            LW 25, 2, 8
  65  [0, 2, 2, 32]            ADDI 2, 2, 32
  66  [5, 1]                   JREG 1
  67  [2, 9, 5, 31]            SRLI 9, 5, 31
  68  [3, 9, 1, 77]            BR 9, 1, 77
  69  [0, 13, 5, 0]            ADDI 13, 5, 0
  70  [2, 9, 7, 31]            SRLI 9, 7, 31
  71  [3, 9, 0, 83]            BR 9, 0, 83
  72  [19, 8, 6, 0]            SNEZ 8, 6, 0
  73  [8, 6, 0, 6]             SUB 6, 0, 6
  74  [8, 12, 0, 7]            SUB 12, 0, 7
  75  [8, 14, 12, 8]           SUB 14, 12, 8
  76  [4, 0, 84]               LINK 0, 84
  77  [19, 8, 4, 0]            SNEZ 8, 4, 0
  78  [8, 4, 0, 4]             SUB 4, 0, 4
  79  [8, 12, 0, 5]            SUB 12, 0, 5
  80  [8, 13, 12, 8]           SUB 13, 12, 8
  81  [2, 9, 7, 31]            SRLI 9, 7, 31
  82  [3, 9, 1, 72]            BR 9, 1, 72
  83  [0, 14, 7, 0]            ADDI 14, 7, 0
  84  [0, 17, 0, 0]            ADDI 17, 0, 0
  85  [0, 16, 0, 0]            ADDI 16, 0, 0
  86  [0, 8, 0, 0]             ADDI 8, 0, 0
  87  [0, 12, 0, 0]            ADDI 12, 0, 0
  88  [0, 15, 0, 64]           ADDI 15, 0, 64
  89  [16, 18, 17, 1]          SLLI 18, 17, 1
  90  [2, 19, 13, 31]          SRLI 19, 13, 31
  91  [2, 17, 17, 31]          SRLI 17, 17, 31
  92  [16, 16, 16, 1]          SLLI 16, 16, 1
  93  [10, 16, 16, 17]         OR 16, 16, 17
  94  [10, 17, 18, 19]         OR 17, 18, 19
  95  [11, 9, 16, 14]          XOR 9, 16, 14
  96  [3, 9, 0, 99]            BR 9, 0, 99
  97  [17, 18, 16, 14]         SLTU 18, 16, 14
  98  [4, 0, 100]              LINK 0, 100
  99  [17, 18, 17, 6]          SLTU 18, 17, 6
 100  [2, 19, 4, 31]           SRLI 19, 4, 31
 101  [16, 13, 13, 1]          SLLI 13, 13, 1
 102  [10, 13, 13, 19]         OR 13, 13, 19
 103  [16, 4, 4, 1]            SLLI 4, 4, 1
 104  [2, 19, 8, 31]           SRLI 19, 8, 31
 105  [16, 12, 12, 1]          SLLI 12, 12, 1
 106  [10, 12, 12, 19]         OR 12, 12, 19
 107  [16, 8, 8, 1]            SLLI 8, 8, 1
 108  [12, 18, 18, 1]          XORI 18, 18, 1
 109  [10, 8, 8, 18]           OR 8, 8, 18
 110  [8, 18, 0, 18]           SUB 18, 0, 18
 111  [9, 19, 18, 14]          AND 19, 18, 14
 112  [9, 18, 18, 6]           AND 18, 18, 6
 113  [17, 20, 17, 18]         SLTU 20, 17, 18
 114  [8, 16, 16, 19]          SUB 16, 16, 19
 115  [8, 16, 16, 20]          SUB 16, 16, 20
 116  [0, 15, 15, -1]          ADDI 15, 15, -1
 117  [8, 17, 17, 18]          SUB 17, 17, 18
 118  [3, 15, 1, 89]           BR 15, 1, 89
 119  [11, 5, 7, 5]            XOR 5, 7, 5
 120  [2, 9, 5, 31]            SRLI 9, 5, 31
 121  [3, 9, 0, 126]           BR 9, 0, 126
 122  [19, 4, 8, 0]            SNEZ 4, 8, 0
 123  [8, 12, 0, 12]           SUB 12, 0, 12
 124  [8, 12, 12, 4]           SUB 12, 12, 4
 125  [8, 8, 0, 8]             SUB 8, 0, 8
 126  [0, 4, 8, 0]             ADDI 4, 8, 0
 127  [0, 5, 12, 0]            ADDI 5, 12, 0
 128  [5, 1]                   JREG 1
 129  [3, 4, 0, 155]           BR 4, 0, 155
 130  [0, 5, 0, 260046848]     ADDI 5, 0, 260046848
 131  [2, 9, 4, 31]            SRLI 9, 4, 31
 132  [3, 9, 1, 138]           BR 9, 1, 138
 133  [0, 6, 0, 4286578688]    ADDI 6, 0, 4286578688
 134  [16, 4, 4, 1]            SLLI 4, 4, 1
 135  [20, 5, 5, 6]            ADD 5, 5, 6
 136  [2, 9, 4, 31]            SRLI 9, 4, 31
 137  [3, 9, 0, 134]           BR 9, 0, 134
 138  [1, 6, 4, 31]            ANDI 6, 4, 31
 139  [19, 6, 6, 0]            SNEZ 6, 6, 0
 140  [16, 7, 4, 24]           SLLI 7, 4, 24
 141  [2, 7, 7, 29]            SRLI 7, 7, 29
 142  [10, 7, 7, 6]            OR 7, 7, 6
 143  [0, 6, 0, 1]             ADDI 6, 0, 1
 144  [0, 8, 0, 4]             ADDI 8, 0, 4
 145  [2, 4, 4, 8]             SRLI 4, 4, 8
 146  [17, 9, 8, 7]            SLTU 9, 8, 7
 147  [3, 9, 1, 151]           BR 9, 1, 151
 148  [0, 7, 7, -4]            ADDI 7, 7, -4
 149  [18, 6, 7, 0]            SEQZ 6, 7, 0
 150  [9, 6, 4, 6]             AND 6, 4, 6
 151  [20, 4, 5, 4]            ADD 4, 5, 4
 152  [0, 5, 0, 1056964608]    ADDI 5, 0, 1056964608
 153  [20, 5, 6, 5]            ADD 5, 6, 5
 154  [20, 4, 4, 5]            ADD 4, 4, 5
 155  [5, 1]                   JREG 1
 156  [0, 6, 4, 0]             ADDI 6, 4, 0
 157  [0, 12, 0, 2147483648]   ADDI 12, 0, 2147483648
 158  [0, 13, 12, -1]          ADDI 13, 12, -1
 159  [9, 7, 4, 13]            AND 7, 4, 13
 160  [0, 14, 0, 2139095040]   ADDI 14, 0, 2139095040
 161  [0, 4, 0, 2143289344]    ADDI 4, 0, 2143289344
 162  [17, 9, 14, 7]           SLTU 9, 14, 7
 163  [3, 9, 1, 175]           BR 9, 1, 175
 164  [9, 8, 5, 13]            AND 8, 5, 13
 165  [17, 9, 14, 8]           SLTU 9, 14, 8
 166  [3, 9, 1, 175]           BR 9, 1, 175
 167  [10, 14, 5, 6]           OR 14, 5, 6
 168  [9, 13, 14, 13]          AND 13, 14, 13
 169  [3, 13, 0, 175]          BR 13, 0, 175
 170  [0, 13, 0, 2139095040]   ADDI 13, 0, 2139095040
 171  [11, 9, 7, 13]           XOR 9, 7, 13
 172  [3, 9, 1, 176]           BR 9, 1, 176
 173  [11, 9, 8, 13]           XOR 9, 8, 13
 174  [3, 9, 1, 176]           BR 9, 1, 176
 175  [5, 1]                   JREG 1
 176  [11, 4, 5, 6]            XOR 4, 5, 6
 177  [9, 4, 4, 12]            AND 4, 4, 12
 178  [11, 9, 7, 13]           XOR 9, 7, 13
 179  [3, 9, 0, 237]           BR 9, 0, 237
 180  [3, 8, 0, 237]           BR 8, 0, 237
 181  [3, 7, 0, 175]           BR 7, 0, 175
 182  [0, 12, 0, 2139095040]   ADDI 12, 0, 2139095040
 183  [11, 9, 8, 12]           XOR 9, 8, 12
 184  [3, 9, 0, 175]           BR 9, 0, 175
 185  [0, 12, 0, 8388608]      ADDI 12, 0, 8388608
 186  [0, 13, 12, -1]          ADDI 13, 12, -1
 187  [2, 7, 7, 23]            SRLI 7, 7, 23
 188  [9, 6, 6, 13]            AND 6, 6, 13
 189  [3, 7, 0, 192]           BR 7, 0, 192
 190  [10, 12, 6, 12]          OR 12, 6, 12
 191  [4, 0, 199]              LINK 0, 199
 192  [0, 7, 0, 1]             ADDI 7, 0, 1
 193  [16, 12, 6, 1]           SLLI 12, 6, 1
 194  [16, 14, 6, 9]           SLLI 14, 6, 9
 195  [0, 7, 7, -1]            ADDI 7, 7, -1
 196  [0, 6, 12, 0]            ADDI 6, 12, 0
 197  [2, 9, 14, 31]           SRLI 9, 14, 31
 198  [3, 9, 0, 193]           BR 9, 0, 193
 199  [2, 6, 8, 23]            SRLI 6, 8, 23
 200  [9, 8, 5, 13]            AND 8, 5, 13
 201  [3, 6, 0, 205]           BR 6, 0, 205
 202  [0, 5, 0, 8388608]       ADDI 5, 0, 8388608
 203  [10, 5, 8, 5]            OR 5, 8, 5
 204  [4, 0, 212]              LINK 0, 212
 205  [0, 6, 0, 1]             ADDI 6, 0, 1
 206  [16, 5, 8, 1]            SLLI 5, 8, 1
 207  [16, 13, 8, 9]           SLLI 13, 8, 9
 208  [0, 6, 6, -1]            ADDI 6, 6, -1
 209  [0, 8, 5, 0]             ADDI 8, 5, 0
 210  [2, 9, 13, 31]           SRLI 9, 13, 31
 211  [3, 9, 0, 206]           BR 9, 0, 206
 212  [0, 13, 0, 0]            ADDI 13, 0, 0
 213  [17, 8, 12, 5]           SLTU 8, 12, 5
 214  [14, 12, 12, 8]          SLL 12, 12, 8
 215  [12, 8, 8, 127]          XORI 8, 8, 127
 216  [0, 14, 0, 27]           ADDI 14, 0, 27
 217  [16, 13, 13, 1]          SLLI 13, 13, 1
 218  [17, 15, 12, 5]          SLTU 15, 12, 5
 219  [12, 16, 15, 1]          XORI 16, 15, 1
 220  [0, 15, 15, -1]          ADDI 15, 15, -1
 221  [9, 15, 15, 5]           AND 15, 15, 5
 222  [8, 12, 12, 15]          SUB 12, 12, 15
 223  [10, 13, 13, 16]         OR 13, 13, 16
 224  [0, 14, 14, -1]          ADDI 14, 14, -1
 225  [16, 12, 12, 1]          SLLI 12, 12, 1
 226  [3, 14, 1, 217]          BR 14, 1, 217
 227  [8, 6, 7, 6]             SUB 6, 7, 6
 228  [20, 6, 6, 8]            ADD 6, 6, 8
 229  [19, 5, 12, 0]           SNEZ 5, 12, 0
 230  [10, 5, 13, 5]           OR 5, 13, 5
 231  [3, 6, 0, 240]           BR 6, 0, 240
 232  [2, 9, 6, 31]            SRLI 9, 6, 31
 233  [3, 9, 1, 240]           BR 9, 1, 240
 234  [0, 7, 0, 255]           ADDI 7, 0, 255
 235  [17, 9, 6, 7]            SLTU 9, 6, 7
 236  [3, 9, 1, 275]           BR 9, 1, 275
 237  [0, 5, 0, 2139095040]    ADDI 5, 0, 2139095040
 238  [10, 4, 4, 5]            OR 4, 4, 5
 239  [5, 1]                   JREG 1
 240  [0, 7, 0, 1]             ADDI 7, 0, 1
 241  [8, 7, 7, 6]             SUB 7, 7, 6
 242  [0, 8, 0, 64]            ADDI 8, 0, 64
 243  [17, 9, 7, 8]            SLTU 9, 7, 8
 244  [3, 9, 1, 247]           BR 9, 1, 247
 245  [19, 5, 5, 0]            SNEZ 5, 5, 0
 246  [4, 0, 274]              LINK 0, 274
 247  [15, 8, 5, 7]            SRL 8, 5, 7
 248  [0, 7, 7, -32]           ADDI 7, 7, -32
 249  [2, 9, 7, 31]            SRLI 9, 7, 31
 250  [8, 9, 0, 9]             SUB 9, 0, 9
 251  [16, 9, 9, 1]            SLLI 9, 9, 1
 252  [2, 7, 7, 31]            SRLI 7, 7, 31
 253  [10, 7, 7, 9]            OR 7, 7, 9
 254  [9, 7, 7, 8]             AND 7, 7, 8
 255  [0, 8, 6, 31]            ADDI 8, 6, 31
 256  [0, 12, 6, 63]           ADDI 12, 6, 63
 257  [2, 9, 8, 31]            SRLI 9, 8, 31
 258  [3, 9, 1, 261]           BR 9, 1, 261
 259  [14, 6, 5, 8]            SLL 6, 5, 8
 260  [4, 0, 264]              LINK 0, 264
 261  [8, 6, 0, 6]             SUB 6, 0, 6
 262  [2, 13, 5, 1]            SRLI 13, 5, 1
 263  [15, 6, 13, 6]           SRL 6, 13, 6
 264  [14, 5, 5, 12]           SLL 5, 5, 12
 265  [2, 9, 8, 31]            SRLI 9, 8, 31
 266  [8, 9, 0, 9]             SUB 9, 0, 9
 267  [16, 9, 9, 1]            SLLI 9, 9, 1
 268  [2, 8, 8, 31]            SRLI 8, 8, 31
 269  [10, 8, 8, 9]            OR 8, 8, 9
 270  [9, 5, 8, 5]             AND 5, 8, 5
 271  [10, 5, 5, 6]            OR 5, 5, 6
 272  [19, 5, 5, 0]            SNEZ 5, 5, 0
 273  [10, 5, 7, 5]            OR 5, 7, 5
 274  [0, 6, 0, 1]             ADDI 6, 0, 1
 275  [16, 6, 6, 23]           SLLI 6, 6, 23
 276  [1, 7, 5, 7]             ANDI 7, 5, 7
 277  [0, 9, 0, 5]             ADDI 9, 0, 5
 278  [17, 7, 7, 9]            SLTU 7, 7, 9
 279  [12, 7, 7, 1]            XORI 7, 7, 1
 280  [1, 8, 5, 15]            ANDI 8, 5, 15
 281  [0, 8, 8, -12]           ADDI 8, 8, -12
 282  [18, 8, 8, 0]            SEQZ 8, 8, 0
 283  [10, 7, 7, 8]            OR 7, 7, 8
 284  [2, 5, 5, 3]             SRLI 5, 5, 3
 285  [20, 5, 5, 6]            ADD 5, 5, 6
 286  [0, 6, 0, 4286578688]    ADDI 6, 0, 4286578688
 287  [20, 5, 5, 6]            ADD 5, 5, 6
 288  [20, 5, 5, 7]            ADD 5, 5, 7
 289  [10, 4, 5, 4]            OR 4, 5, 4
 290  [5, 1]                   JREG 1
 291  [0, 6, 4, 0]             ADDI 6, 4, 0
 292  [0, 8, 0, 8388608]       ADDI 8, 0, 8388608
 293  [0, 8, 8, -2]            ADDI 8, 8, -2
 294  [0, 5, 0, 2147483648]    ADDI 5, 0, 2147483648
 295  [9, 5, 4, 5]             AND 5, 4, 5
 296  [16, 12, 4, 1]           SLLI 12, 4, 1
 297  [2, 4, 12, 24]           SRLI 4, 12, 24
 298  [0, 7, 8, 1]             ADDI 7, 8, 1
 299  [0, 13, 0, 255]          ADDI 13, 0, 255
 300  [9, 7, 6, 7]             AND 7, 6, 7
 301  [11, 9, 4, 13]           XOR 9, 4, 13
 302  [3, 9, 1, 312]           BR 9, 1, 312
 303  [16, 4, 6, 29]           SLLI 4, 6, 29
 304  [2, 6, 6, 3]             SRLI 6, 6, 3
 305  [19, 7, 7, 0]            SNEZ 7, 7, 0
 306  [16, 7, 7, 19]           SLLI 7, 7, 19
 307  [10, 5, 6, 5]            OR 5, 6, 5
 308  [0, 6, 0, 2146435072]    ADDI 6, 0, 2146435072
 309  [10, 5, 5, 6]            OR 5, 5, 6
 310  [10, 5, 5, 7]            OR 5, 5, 7
 311  [5, 1]                   JREG 1
 312  [3, 12, 0, 328]          BR 12, 0, 328
 313  [3, 4, 1, 321]           BR 4, 1, 321
 314  [0, 4, 0, 1]             ADDI 4, 0, 1
 315  [16, 6, 7, 9]            SLLI 6, 7, 9
 316  [16, 7, 7, 1]            SLLI 7, 7, 1
 317  [0, 4, 4, -1]            ADDI 4, 4, -1
 318  [2, 9, 6, 31]            SRLI 9, 6, 31
 319  [3, 9, 0, 315]           BR 9, 0, 315
 320  [9, 7, 7, 8]             AND 7, 7, 8
 321  [0, 4, 4, 896]           ADDI 4, 4, 896
 322  [16, 6, 4, 20]           SLLI 6, 4, 20
 323  [16, 4, 7, 29]           SLLI 4, 7, 29
 324  [2, 7, 7, 3]             SRLI 7, 7, 3
 325  [10, 6, 6, 7]            OR 6, 6, 7
 326  [10, 5, 6, 5]            OR 5, 6, 5
 327  [5, 1]                   JREG 1
 328  [0, 4, 0, 0]             ADDI 4, 0, 0
 329  [5, 1]                   JREG 1
 330  [0, 8, 5, 0]             ADDI 8, 5, 0
 331  [0, 14, 0, 2147483648]   ADDI 14, 0, 2147483648
 332  [0, 14, 14, -1]          ADDI 14, 14, -1
 333  [9, 5, 5, 14]            AND 5, 5, 14
 334  [9, 13, 7, 14]           AND 13, 7, 14
 335  [0, 12, 4, 0]            ADDI 12, 4, 0
 336  [11, 9, 5, 13]           XOR 9, 5, 13
 337  [3, 9, 0, 340]           BR 9, 0, 340
 338  [17, 13, 5, 13]          SLTU 13, 5, 13
 339  [4, 0, 341]              LINK 0, 341
 340  [17, 13, 12, 6]          SLTU 13, 12, 6
 341  [0, 16, 12, 0]           ADDI 16, 12, 0
 342  [0, 15, 8, 0]            ADDI 15, 8, 0
 343  [0, 4, 6, 0]             ADDI 4, 6, 0
 344  [0, 5, 7, 0]             ADDI 5, 7, 0
 345  [3, 13, 1, 350]          BR 13, 1, 350
 346  [0, 16, 6, 0]            ADDI 16, 6, 0
 347  [0, 15, 7, 0]            ADDI 15, 7, 0
 348  [0, 4, 12, 0]            ADDI 4, 12, 0
 349  [0, 5, 8, 0]             ADDI 5, 8, 0
 350  [9, 18, 5, 14]           AND 18, 5, 14
 351  [2, 13, 18, 20]          SRLI 13, 18, 20
 352  [0, 19, 0, 2047]         ADDI 19, 0, 2047
 353  [9, 17, 15, 14]          AND 17, 15, 14
 354  [17, 9, 13, 19]          SLTU 9, 13, 19
 355  [3, 9, 1, 374]           BR 9, 1, 374
 356  [0, 6, 0, 2146435072]    ADDI 6, 0, 2146435072
 357  [11, 12, 18, 6]          XOR 12, 18, 6
 358  [10, 12, 4, 12]          OR 12, 4, 12
 359  [3, 12, 1, 411]          BR 12, 1, 411
 360  [11, 6, 17, 6]           XOR 6, 17, 6
 361  [10, 6, 16, 6]           OR 6, 16, 6
 362  [19, 6, 6, 0]            SNEZ 6, 6, 0
 363  [11, 7, 7, 8]            XOR 7, 7, 8
 364  [12, 10, 7, 2147483648]  XORI 10, 7, 2147483648
 365  [0, 9, 0, 2147483648]    ADDI 9, 0, 2147483648
 366  [17, 7, 10, 9]           SLTU 7, 10, 9
 367  [12, 7, 7, 1]            XORI 7, 7, 1
 368  [10, 6, 7, 6]            OR 6, 7, 6
 369  [3, 6, 1, 371]           BR 6, 1, 371
 370  [0, 5, 0, 2146959360]    ADDI 5, 0, 2146959360
 371  [8, 6, 0, 6]             SUB 6, 0, 6
 372  [9, 4, 6, 4]             AND 4, 6, 4
 373  [5, 1]                   JREG 1
 374  [10, 19, 16, 17]         OR 19, 16, 17
 375  [3, 19, 0, 414]          BR 19, 0, 414
 376  [0, 6, 0, -1]            ADDI 6, 0, -1
 377  [0, 6, 6, 1]             ADDI 6, 6, 1
 378  [18, 12, 6, 0]           SEQZ 12, 6, 0
 379  [20, 12, 12, 14]         ADD 12, 12, 14
 380  [19, 14, 13, 0]          SNEZ 14, 13, 0
 381  [2, 20, 17, 20]          SRLI 20, 17, 20
 382  [19, 6, 20, 0]           SNEZ 6, 20, 0
 383  [0, 17, 0, 1048576]      ADDI 17, 0, 1048576
 384  [0, 17, 17, -1]          ADDI 17, 17, -1
 385  [9, 18, 5, 17]           AND 18, 5, 17
 386  [9, 15, 15, 17]          AND 15, 15, 17
 387  [16, 6, 6, 20]           SLLI 6, 6, 20
 388  [10, 19, 6, 15]          OR 19, 6, 15
 389  [18, 6, 13, 0]           SEQZ 6, 13, 0
 390  [20, 6, 13, 6]           ADD 6, 13, 6
 391  [18, 15, 20, 0]          SEQZ 15, 20, 0
 392  [20, 20, 20, 15]         ADD 20, 20, 15
 393  [16, 18, 18, 3]          SLLI 18, 18, 3
 394  [16, 14, 14, 23]         SLLI 14, 14, 23
 395  [10, 14, 14, 18]         OR 14, 14, 18
 396  [2, 15, 4, 29]           SRLI 15, 4, 29
 397  [16, 17, 19, 3]          SLLI 17, 19, 3
 398  [2, 18, 16, 29]          SRLI 18, 16, 29
 399  [10, 18, 17, 18]         OR 18, 17, 18
 400  [16, 17, 16, 3]          SLLI 17, 16, 3
 401  [11, 9, 6, 20]           XOR 9, 6, 20
 402  [3, 9, 0, 470]           BR 9, 0, 470
 403  [8, 20, 6, 20]           SUB 20, 6, 20
 404  [0, 21, 0, 64]           ADDI 21, 0, 64
 405  [17, 9, 20, 21]          SLTU 9, 20, 21
 406  [3, 9, 1, 419]           BR 9, 1, 419
 407  [0, 18, 0, 0]            ADDI 18, 0, 0
 408  [10, 16, 16, 19]         OR 16, 16, 19
 409  [19, 17, 16, 0]          SNEZ 17, 16, 0
 410  [4, 0, 470]              LINK 0, 470
 411  [0, 4, 0, 0]             ADDI 4, 0, 0
 412  [0, 5, 0, 2146959360]    ADDI 5, 0, 2146959360
 413  [5, 1]                   JREG 1
 414  [10, 13, 4, 18]          OR 13, 4, 18
 415  [3, 13, 1, 539]          BR 13, 1, 539
 416  [9, 4, 6, 12]            AND 4, 6, 12
 417  [9, 5, 7, 8]             AND 5, 7, 8
 418  [5, 1]                   JREG 1
 419  [0, 2, 2, -16]           ADDI 2, 2, -16
 420  [7, 3, 2, 12]            SW 3, 2, 12
 421  [7, 22, 2, 8]            SW 22, 2, 8
 422  [7, 23, 2, 4]            SW 23, 2, 4
 423  [7, 24, 2, 0]            SW 24, 2, 0
 424  [0, 21, 20, -32]         ADDI 21, 20, -32
 425  [15, 16, 18, 20]         SRL 16, 18, 20
 426  [2, 9, 21, 31]           SRLI 9, 21, 31
 427  [3, 9, 1, 430]           BR 9, 1, 430
 428  [0, 19, 16, 0]           ADDI 19, 16, 0
 429  [4, 0, 435]              LINK 0, 435
 430  [15, 19, 17, 20]         SRL 19, 17, 20
 431  [12, 3, 20, -1]          XORI 3, 20, -1
 432  [16, 22, 18, 1]          SLLI 22, 18, 1
 433  [14, 3, 22, 3]           SLL 3, 22, 3
 434  [10, 19, 19, 3]          OR 19, 19, 3
 435  [2, 9, 21, 31]           SRLI 9, 21, 31
 436  [8, 9, 0, 9]             SUB 9, 0, 9
 437  [16, 9, 9, 1]            SLLI 9, 9, 1
 438  [2, 21, 21, 31]          SRLI 21, 21, 31
 439  [10, 21, 21, 9]          OR 21, 21, 9
 440  [8, 23, 0, 20]           SUB 23, 0, 20
 441  [0, 3, 0, 32]            ADDI 3, 0, 32
 442  [8, 3, 3, 20]            SUB 3, 3, 20
 443  [14, 22, 17, 23]         SLL 22, 17, 23
 444  [2, 9, 3, 31]            SRLI 9, 3, 31
 445  [3, 9, 1, 448]           BR 9, 1, 448
 446  [0, 17, 22, 0]           ADDI 17, 22, 0
 447  [4, 0, 455]              LINK 0, 455
 448  [0, 24, 0, 64]           ADDI 24, 0, 64
 449  [8, 20, 24, 20]          SUB 20, 24, 20
 450  [14, 18, 18, 23]         SLL 18, 18, 23
 451  [12, 20, 20, -1]         XORI 20, 20, -1
 452  [2, 17, 17, 1]           SRLI 17, 17, 1
 453  [15, 17, 17, 20]         SRL 17, 17, 20
 454  [10, 17, 18, 17]         OR 17, 18, 17
 455  [9, 18, 21, 16]          AND 18, 21, 16
 456  [2, 9, 3, 31]            SRLI 9, 3, 31
 457  [8, 9, 0, 9]             SUB 9, 0, 9
 458  [16, 9, 9, 1]            SLLI 9, 9, 1
 459  [2, 3, 3, 31]            SRLI 3, 3, 31
 460  [10, 3, 3, 9]            OR 3, 3, 9
 461  [9, 3, 3, 22]            AND 3, 3, 22
 462  [10, 16, 3, 17]          OR 16, 3, 17
 463  [19, 16, 16, 0]          SNEZ 16, 16, 0
 464  [10, 17, 19, 16]         OR 17, 19, 16
 465  [6, 3, 2, 12]            LW 3, 2, 12
 466  [6, 22, 2, 8]            LW 22, 2, 8
 467  [6, 23, 2, 4]            LW 23, 2, 4
 468  [6, 24, 2, 0]            LW 24, 2, 0
 469  [0, 2, 2, 16]            ADDI 2, 2, 16
 470  [9, 5, 5, 12]            AND 5, 5, 12
 471  [10, 12, 14, 15]         OR 12, 14, 15
 472  [11, 7, 7, 8]            XOR 7, 7, 8
 473  [16, 4, 4, 3]            SLLI 4, 4, 3
 474  [2, 9, 7, 31]            SRLI 9, 7, 31
 475  [3, 9, 1, 497]           BR 9, 1, 497
 476  [20, 4, 17, 4]           ADD 4, 17, 4
 477  [17, 7, 4, 17]           SLTU 7, 4, 17
 478  [20, 12, 18, 12]         ADD 12, 18, 12
 479  [20, 7, 12, 7]           ADD 7, 12, 7
 480  [2, 8, 7, 24]            SRLI 8, 7, 24
 481  [3, 8, 0, 520]           BR 8, 0, 520
 482  [2, 4, 4, 1]             SRLI 4, 4, 1
 483  [16, 12, 7, 31]          SLLI 12, 7, 31
 484  [2, 8, 7, 1]             SRLI 8, 7, 1
 485  [1, 7, 17, 1]            ANDI 7, 17, 1
 486  [10, 4, 4, 7]            OR 4, 4, 7
 487  [10, 4, 4, 12]           OR 4, 4, 12
 488  [0, 6, 6, 1]             ADDI 6, 6, 1
 489  [0, 12, 0, 2047]         ADDI 12, 0, 2047
 490  [0, 7, 8, 0]             ADDI 7, 8, 0
 491  [17, 9, 6, 12]           SLTU 9, 6, 12
 492  [3, 9, 1, 520]           BR 9, 1, 520
 493  [0, 4, 0, 0]             ADDI 4, 0, 0
 494  [0, 6, 0, 2146435072]    ADDI 6, 0, 2146435072
 495  [10, 5, 5, 6]            OR 5, 5, 6
 496  [5, 1]                   JREG 1
 497  [17, 7, 4, 17]           SLTU 7, 4, 17
 498  [8, 8, 12, 18]           SUB 8, 12, 18
 499  [8, 7, 8, 7]             SUB 7, 8, 7
 500  [8, 4, 4, 17]            SUB 4, 4, 17
 501  [10, 8, 4, 7]            OR 8, 4, 7
 502  [3, 8, 0, 540]           BR 8, 0, 540
 503  [0, 8, 0, 2]             ADDI 8, 0, 2
 504  [17, 9, 13, 8]           SLTU 9, 13, 8
 505  [3, 9, 1, 520]           BR 9, 1, 520
 506  [2, 8, 7, 23]            SRLI 8, 7, 23
 507  [3, 8, 1, 520]           BR 8, 1, 520
 508  [0, 12, 0, 2]            ADDI 12, 0, 2
 509  [2, 8, 4, 31]            SRLI 8, 4, 31
 510  [16, 13, 7, 1]           SLLI 13, 7, 1
 511  [10, 8, 13, 8]           OR 8, 13, 8
 512  [0, 6, 6, -1]            ADDI 6, 6, -1
 513  [16, 4, 4, 1]            SLLI 4, 4, 1
 514  [17, 9, 6, 12]           SLTU 9, 6, 12
 515  [3, 9, 1, 489]           BR 9, 1, 489
 516  [2, 13, 7, 22]           SRLI 13, 7, 22
 517  [0, 7, 8, 0]             ADDI 7, 8, 0
 518  [3, 13, 0, 509]          BR 13, 0, 509
 519  [4, 0, 489]              LINK 0, 489
 520  [0, 6, 6, -1]            ADDI 6, 6, -1
 521  [16, 6, 6, 20]           SLLI 6, 6, 20
 522  [1, 12, 4, 7]            ANDI 12, 4, 7
 523  [0, 8, 0, 1]             ADDI 8, 0, 1
 524  [0, 13, 0, 4]            ADDI 13, 0, 4
 525  [2, 4, 4, 3]             SRLI 4, 4, 3
 526  [17, 9, 13, 12]          SLTU 9, 13, 12
 527  [3, 9, 1, 531]           BR 9, 1, 531
 528  [0, 12, 12, -4]          ADDI 12, 12, -4
 529  [18, 8, 12, 0]           SEQZ 8, 12, 0
 530  [9, 8, 4, 8]             AND 8, 4, 8
 531  [16, 12, 7, 29]          SLLI 12, 7, 29
 532  [10, 12, 4, 12]          OR 12, 4, 12
 533  [2, 7, 7, 3]             SRLI 7, 7, 3
 534  [20, 6, 6, 7]            ADD 6, 6, 7
 535  [20, 4, 12, 8]           ADD 4, 12, 8
 536  [17, 7, 4, 12]           SLTU 7, 4, 12
 537  [20, 6, 6, 7]            ADD 6, 6, 7
 538  [10, 5, 6, 5]            OR 5, 6, 5
 539  [5, 1]                   JREG 1
 540  [0, 4, 0, 0]             ADDI 4, 0, 0
 541  [0, 5, 0, 0]             ADDI 5, 0, 0
 542  [5, 1]                   JREG 1
 543  [0, 6, 4, 0]             ADDI 6, 4, 0
 544  [0, 4, 0, 0]             ADDI 4, 0, 0
 545  [2, 9, 5, 31]            SRLI 9, 5, 31
 546  [3, 9, 1, 571]           BR 9, 1, 571
 547  [16, 7, 5, 1]            SLLI 7, 5, 1
 548  [2, 7, 7, 21]            SRLI 7, 7, 21
 549  [0, 8, 0, 1023]          ADDI 8, 0, 1023
 550  [17, 9, 7, 8]            SLTU 9, 7, 8
 551  [3, 9, 1, 571]           BR 9, 1, 571
 552  [0, 8, 0, 1054]          ADDI 8, 0, 1054
 553  [0, 4, 0, -1]            ADDI 4, 0, -1
 554  [17, 9, 8, 7]            SLTU 9, 8, 7
 555  [3, 9, 1, 571]           BR 9, 1, 571
 556  [0, 4, 0, 1048576]       ADDI 4, 0, 1048576
 557  [0, 8, 4, -1]            ADDI 8, 4, -1
 558  [9, 5, 5, 8]             AND 5, 5, 8
 559  [19, 4, 6, 0]            SNEZ 4, 6, 0
 560  [20, 5, 5, 4]            ADD 5, 5, 4
 561  [0, 4, 6, -1]            ADDI 4, 6, -1
 562  [0, 4, 4, 1]             ADDI 4, 4, 1
 563  [18, 6, 4, 0]            SEQZ 6, 4, 0
 564  [20, 8, 6, 8]            ADD 8, 6, 8
 565  [0, 6, 0, 1043]          ADDI 6, 0, 1043
 566  [8, 6, 6, 7]             SUB 6, 6, 7
 567  [20, 5, 5, 8]            ADD 5, 5, 8
 568  [2, 9, 6, 31]            SRLI 9, 6, 31
 569  [3, 9, 1, 572]           BR 9, 1, 572
 570  [15, 4, 5, 6]            SRL 4, 5, 6
 571  [5, 1]                   JREG 1
 572  [0, 6, 0, 1075]          ADDI 6, 0, 1075
 573  [8, 6, 6, 7]             SUB 6, 6, 7
 574  [12, 7, 6, -1]           XORI 7, 6, -1
 575  [16, 5, 5, 1]            SLLI 5, 5, 1
 576  [14, 5, 5, 7]            SLL 5, 5, 7
 577  [15, 4, 4, 6]            SRL 4, 4, 6
 578  [10, 4, 4, 5]            OR 4, 4, 5
 579  [5, 1]                   JREG 1
```

<a id="listing-38"></a>
### Compiled listing 38

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [0, 6, 0, 1]             ADDI 6, 0, 1
  13  [3, 5, 0, 15]            BR 5, 0, 15
  14  [0, 6, 0, 100]           ADDI 6, 0, 100
  15  [0, 2, 2, -400]          ADDI 2, 2, -400
  16  [0, 7, 0, 0]             ADDI 7, 0, 0
  17  [0, 8, 2, 0]             ADDI 8, 2, 0
  18  [0, 12, 0, 99]           ADDI 12, 0, 99
  19  [4, 0, 24]               LINK 0, 24
  20  [0, 7, 7, 1]             ADDI 7, 7, 1
  21  [7, 14, 13, 0]           SW 14, 13, 0
  22  [11, 9, 7, 6]            XOR 9, 7, 6
  23  [3, 9, 0, 38]            BR 9, 0, 38
  24  [16, 13, 7, 2]           SLLI 13, 7, 2
  25  [20, 13, 8, 13]          ADD 13, 8, 13
  26  [7, 7, 13, 0]            SW 7, 13, 0
  27  [6, 14, 13, 0]           LW 14, 13, 0
  28  [0, 15, 0, 0]            ADDI 15, 0, 0
  29  [0, 16, 15, 0]           ADDI 16, 15, 0
  30  [20, 14, 14, 4]          ADD 14, 14, 4
  31  [16, 15, 4, 1]           SLLI 15, 4, 1
  32  [11, 4, 15, 4]           XOR 4, 15, 4
  33  [3, 5, 1, 20]            BR 5, 1, 20
  34  [0, 15, 16, 1]           ADDI 15, 16, 1
  35  [17, 9, 16, 12]          SLTU 9, 16, 12
  36  [3, 9, 1, 29]            BR 9, 1, 29
  37  [4, 0, 20]               LINK 0, 20
  38  [0, 4, 0, 0]             ADDI 4, 0, 0
  39  [16, 6, 6, 2]            SLLI 6, 6, 2
  40  [0, 5, 2, 0]             ADDI 5, 2, 0
  41  [20, 6, 5, 6]            ADD 6, 5, 6
  42  [0, 7, 0, 1]             ADDI 7, 0, 1
  43  [6, 8, 5, 0]             LW 8, 5, 0
  44  [21, 8, 8, 7]            MUL 8, 8, 7
  45  [20, 4, 8, 4]            ADD 4, 8, 4
  46  [0, 5, 5, 4]             ADDI 5, 5, 4
  47  [0, 7, 7, 1]             ADDI 7, 7, 1
  48  [11, 9, 5, 6]            XOR 9, 5, 6
  49  [3, 9, 1, 43]            BR 9, 1, 43
  50  [0, 2, 2, 400]           ADDI 2, 2, 400
  51  [5, 1]                   JREG 1
```

<a id="listing-39"></a>
### Compiled listing 39

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [0, 2, 2, -32]           ADDI 2, 2, -32
  13  [7, 4, 2, 0]             SW 4, 2, 0
  14  [0, 6, 4, 1]             ADDI 6, 4, 1
  15  [7, 6, 2, 4]             SW 6, 2, 4
  16  [0, 6, 4, 2]             ADDI 6, 4, 2
  17  [7, 6, 2, 8]             SW 6, 2, 8
  18  [0, 6, 4, 3]             ADDI 6, 4, 3
  19  [7, 6, 2, 12]            SW 6, 2, 12
  20  [0, 6, 4, 4]             ADDI 6, 4, 4
  21  [7, 6, 2, 16]            SW 6, 2, 16
  22  [0, 6, 4, 5]             ADDI 6, 4, 5
  23  [7, 6, 2, 20]            SW 6, 2, 20
  24  [0, 6, 4, 6]             ADDI 6, 4, 6
  25  [7, 6, 2, 24]            SW 6, 2, 24
  26  [0, 6, 4, 7]             ADDI 6, 4, 7
  27  [7, 6, 2, 28]            SW 6, 2, 28
  28  [6, 16, 2, 0]            LW 16, 2, 0
  29  [6, 15, 2, 4]            LW 15, 2, 4
  30  [6, 14, 2, 8]            LW 14, 2, 8
  31  [6, 13, 2, 12]           LW 13, 2, 12
  32  [6, 12, 2, 16]           LW 12, 2, 16
  33  [6, 8, 2, 20]            LW 8, 2, 20
  34  [6, 7, 2, 24]            LW 7, 2, 24
  35  [6, 6, 2, 28]            LW 6, 2, 28
  36  [3, 5, 0, 49]            BR 5, 0, 49
  37  [20, 16, 16, 4]          ADD 16, 16, 4
  38  [20, 15, 15, 4]          ADD 15, 15, 4
  39  [20, 14, 14, 4]          ADD 14, 14, 4
  40  [20, 13, 13, 4]          ADD 13, 13, 4
  41  [20, 12, 12, 4]          ADD 12, 12, 4
  42  [20, 8, 8, 4]            ADD 8, 8, 4
  43  [20, 7, 7, 4]            ADD 7, 7, 4
  44  [20, 6, 6, 4]            ADD 6, 6, 4
  45  [16, 17, 4, 1]           SLLI 17, 4, 1
  46  [0, 5, 5, -1]            ADDI 5, 5, -1
  47  [11, 4, 17, 4]           XOR 4, 17, 4
  48  [3, 5, 1, 37]            BR 5, 1, 37
  49  [0, 4, 0, 0]             ADDI 4, 0, 0
  50  [7, 16, 2, 0]            SW 16, 2, 0
  51  [7, 15, 2, 4]            SW 15, 2, 4
  52  [7, 14, 2, 8]            SW 14, 2, 8
  53  [7, 13, 2, 12]           SW 13, 2, 12
  54  [7, 12, 2, 16]           SW 12, 2, 16
  55  [7, 8, 2, 20]            SW 8, 2, 20
  56  [7, 7, 2, 24]            SW 7, 2, 24
  57  [7, 6, 2, 28]            SW 6, 2, 28
  58  [0, 5, 0, 1]             ADDI 5, 0, 1
  59  [0, 6, 2, 0]             ADDI 6, 2, 0
  60  [0, 7, 0, 9]             ADDI 7, 0, 9
  61  [6, 8, 6, 0]             LW 8, 6, 0
  62  [21, 8, 8, 5]            MUL 8, 8, 5
  63  [20, 4, 8, 4]            ADD 4, 8, 4
  64  [0, 5, 5, 1]             ADDI 5, 5, 1
  65  [0, 6, 6, 4]             ADDI 6, 6, 4
  66  [11, 9, 5, 7]            XOR 9, 5, 7
  67  [3, 9, 1, 61]            BR 9, 1, 61
  68  [0, 2, 2, 32]            ADDI 2, 2, 32
  69  [5, 1]                   JREG 1
```

<a id="listing-40"></a>
### Compiled listing 40

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [0, 2, 2, -16]           ADDI 2, 2, -16
  13  [7, 0, 2, 12]            SW 0, 2, 12
  14  [3, 5, 0, 20]            BR 5, 0, 20
  15  [0, 5, 5, -1]            ADDI 5, 5, -1
  16  [25, 4, 2, 12]           ADDM 4, 2, 12
  17  [16, 6, 4, 1]            SLLI 6, 4, 1
  18  [11, 4, 6, 4]            XOR 4, 6, 4
  19  [3, 5, 1, 15]            BR 5, 1, 15
  20  [6, 4, 2, 12]            LW 4, 2, 12
  21  [0, 2, 2, 16]            ADDI 2, 2, 16
  22  [5, 1]                   JREG 1
```

<a id="listing-41"></a>
### Compiled listing 41

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [0, 6, 0, 1]             ADDI 6, 0, 1
  13  [3, 5, 0, 15]            BR 5, 0, 15
  14  [0, 6, 0, 100]           ADDI 6, 0, 100
  15  [0, 2, 2, -400]          ADDI 2, 2, -400
  16  [0, 7, 0, 0]             ADDI 7, 0, 0
  17  [0, 8, 2, 0]             ADDI 8, 2, 0
  18  [0, 12, 0, 99]           ADDI 12, 0, 99
  19  [4, 0, 23]               LINK 0, 23
  20  [0, 7, 7, 1]             ADDI 7, 7, 1
  21  [11, 9, 7, 6]            XOR 9, 7, 6
  22  [3, 9, 0, 36]            BR 9, 0, 36
  23  [0, 14, 0, 0]            ADDI 14, 0, 0
  24  [16, 13, 7, 2]           SLLI 13, 7, 2
  25  [20, 13, 8, 13]          ADD 13, 8, 13
  26  [7, 7, 13, 0]            SW 7, 13, 0
  27  [25, 4, 13, 0]           ADDM 4, 13, 0
  28  [0, 15, 14, 0]           ADDI 15, 14, 0
  29  [16, 14, 4, 1]           SLLI 14, 4, 1
  30  [11, 4, 14, 4]           XOR 4, 14, 4
  31  [3, 5, 1, 20]            BR 5, 1, 20
  32  [0, 14, 15, 1]           ADDI 14, 15, 1
  33  [17, 9, 15, 12]          SLTU 9, 15, 12
  34  [3, 9, 1, 27]            BR 9, 1, 27
  35  [4, 0, 20]               LINK 0, 20
  36  [0, 4, 0, 0]             ADDI 4, 0, 0
  37  [16, 6, 6, 2]            SLLI 6, 6, 2
  38  [0, 5, 2, 0]             ADDI 5, 2, 0
  39  [20, 6, 5, 6]            ADD 6, 5, 6
  40  [0, 7, 0, 1]             ADDI 7, 0, 1
  41  [6, 8, 5, 0]             LW 8, 5, 0
  42  [21, 8, 8, 7]            MUL 8, 8, 7
  43  [20, 4, 8, 4]            ADD 4, 8, 4
  44  [0, 5, 5, 4]             ADDI 5, 5, 4
  45  [0, 7, 7, 1]             ADDI 7, 7, 1
  46  [11, 9, 5, 6]            XOR 9, 5, 6
  47  [3, 9, 1, 41]            BR 9, 1, 41
  48  [0, 2, 2, 400]           ADDI 2, 2, 400
  49  [5, 1]                   JREG 1
```

<a id="listing-42"></a>
### Compiled listing 42

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [0, 2, 2, -32]           ADDI 2, 2, -32
  13  [7, 4, 2, 0]             SW 4, 2, 0
  14  [0, 6, 4, 1]             ADDI 6, 4, 1
  15  [7, 6, 2, 4]             SW 6, 2, 4
  16  [0, 6, 4, 2]             ADDI 6, 4, 2
  17  [7, 6, 2, 8]             SW 6, 2, 8
  18  [0, 6, 4, 3]             ADDI 6, 4, 3
  19  [7, 6, 2, 12]            SW 6, 2, 12
  20  [0, 6, 4, 4]             ADDI 6, 4, 4
  21  [7, 6, 2, 16]            SW 6, 2, 16
  22  [0, 6, 4, 5]             ADDI 6, 4, 5
  23  [7, 6, 2, 20]            SW 6, 2, 20
  24  [0, 6, 4, 6]             ADDI 6, 4, 6
  25  [7, 6, 2, 24]            SW 6, 2, 24
  26  [0, 6, 4, 7]             ADDI 6, 4, 7
  27  [7, 6, 2, 28]            SW 6, 2, 28
  28  [3, 5, 0, 49]            BR 5, 0, 49
  29  [0, 6, 2, 4]             ADDI 6, 2, 4
  30  [0, 7, 2, 8]             ADDI 7, 2, 8
  31  [0, 8, 2, 12]            ADDI 8, 2, 12
  32  [0, 12, 2, 16]           ADDI 12, 2, 16
  33  [0, 13, 2, 20]           ADDI 13, 2, 20
  34  [0, 14, 2, 24]           ADDI 14, 2, 24
  35  [0, 15, 2, 28]           ADDI 15, 2, 28
  36  [0, 16, 2, 0]            ADDI 16, 2, 0
  37  [25, 4, 16, 0]           ADDM 4, 16, 0
  38  [25, 4, 6, 0]            ADDM 4, 6, 0
  39  [25, 4, 7, 0]            ADDM 4, 7, 0
  40  [25, 4, 8, 0]            ADDM 4, 8, 0
  41  [25, 4, 12, 0]           ADDM 4, 12, 0
  42  [25, 4, 13, 0]           ADDM 4, 13, 0
  43  [25, 4, 14, 0]           ADDM 4, 14, 0
  44  [25, 4, 15, 0]           ADDM 4, 15, 0
  45  [16, 17, 4, 1]           SLLI 17, 4, 1
  46  [0, 5, 5, -1]            ADDI 5, 5, -1
  47  [11, 4, 17, 4]           XOR 4, 17, 4
  48  [3, 5, 1, 37]            BR 5, 1, 37
  49  [0, 4, 0, 0]             ADDI 4, 0, 0
  50  [0, 5, 0, 1]             ADDI 5, 0, 1
  51  [0, 6, 2, 0]             ADDI 6, 2, 0
  52  [0, 7, 0, 9]             ADDI 7, 0, 9
  53  [6, 8, 6, 0]             LW 8, 6, 0
  54  [21, 8, 8, 5]            MUL 8, 8, 5
  55  [20, 4, 8, 4]            ADD 4, 8, 4
  56  [0, 5, 5, 1]             ADDI 5, 5, 1
  57  [0, 6, 6, 4]             ADDI 6, 6, 4
  58  [11, 9, 5, 7]            XOR 9, 5, 7
  59  [3, 9, 1, 53]            BR 9, 1, 53
  60  [0, 2, 2, 32]            ADDI 2, 2, 32
  61  [5, 1]                   JREG 1
```

<a id="listing-43"></a>
### Compiled listing 43

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [0, 6, 0, 1]             ADDI 6, 0, 1
  13  [3, 5, 0, 15]            BR 5, 0, 15
  14  [0, 6, 0, 100]           ADDI 6, 0, 100
  15  [0, 2, 2, -400]          ADDI 2, 2, -400
  16  [0, 7, 0, 0]             ADDI 7, 0, 0
  17  [0, 8, 2, 0]             ADDI 8, 2, 0
  18  [0, 12, 0, 99]           ADDI 12, 0, 99
  19  [4, 0, 23]               LINK 0, 23
  20  [0, 7, 7, 1]             ADDI 7, 7, 1
  21  [11, 9, 7, 6]            XOR 9, 7, 6
  22  [3, 9, 0, 37]            BR 9, 0, 37
  23  [16, 13, 7, 2]           SLLI 13, 7, 2
  24  [20, 13, 8, 13]          ADD 13, 8, 13
  25  [7, 7, 13, 0]            SW 7, 13, 0
  26  [25, 0, 13]              MBIND 0, 13
  27  [0, 13, 0, 0]            ADDI 13, 0, 0
  28  [28, 0, 4]               MADD 0, 4
  29  [0, 14, 13, 0]           ADDI 14, 13, 0
  30  [16, 13, 4, 1]           SLLI 13, 4, 1
  31  [11, 4, 13, 4]           XOR 4, 13, 4
  32  [3, 5, 1, 20]            BR 5, 1, 20
  33  [0, 13, 14, 1]           ADDI 13, 14, 1
  34  [17, 9, 14, 12]          SLTU 9, 14, 12
  35  [3, 9, 1, 28]            BR 9, 1, 28
  36  [4, 0, 20]               LINK 0, 20
  37  [0, 4, 0, 0]             ADDI 4, 0, 0
  38  [16, 6, 6, 2]            SLLI 6, 6, 2
  39  [0, 5, 2, 0]             ADDI 5, 2, 0
  40  [20, 6, 5, 6]            ADD 6, 5, 6
  41  [0, 7, 0, 1]             ADDI 7, 0, 1
  42  [6, 8, 5, 0]             LW 8, 5, 0
  43  [21, 8, 8, 7]            MUL 8, 8, 7
  44  [20, 4, 8, 4]            ADD 4, 8, 4
  45  [0, 5, 5, 4]             ADDI 5, 5, 4
  46  [0, 7, 7, 1]             ADDI 7, 7, 1
  47  [11, 9, 5, 6]            XOR 9, 5, 6
  48  [3, 9, 1, 42]            BR 9, 1, 42
  49  [0, 2, 2, 400]           ADDI 2, 2, 400
  50  [5, 1]                   JREG 1
```

<a id="listing-44"></a>
### Compiled listing 44

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [0, 2, 2, -32]           ADDI 2, 2, -32
  13  [7, 4, 2, 0]             SW 4, 2, 0
  14  [0, 6, 4, 1]             ADDI 6, 4, 1
  15  [0, 7, 2, 4]             ADDI 7, 2, 4
  16  [7, 6, 2, 4]             SW 6, 2, 4
  17  [0, 6, 4, 2]             ADDI 6, 4, 2
  18  [0, 8, 2, 8]             ADDI 8, 2, 8
  19  [7, 6, 2, 8]             SW 6, 2, 8
  20  [0, 6, 4, 3]             ADDI 6, 4, 3
  21  [0, 12, 2, 12]           ADDI 12, 2, 12
  22  [7, 6, 2, 12]            SW 6, 2, 12
  23  [0, 6, 4, 4]             ADDI 6, 4, 4
  24  [0, 13, 2, 16]           ADDI 13, 2, 16
  25  [7, 6, 2, 16]            SW 6, 2, 16
  26  [0, 6, 4, 5]             ADDI 6, 4, 5
  27  [0, 14, 2, 20]           ADDI 14, 2, 20
  28  [7, 6, 2, 20]            SW 6, 2, 20
  29  [0, 6, 4, 6]             ADDI 6, 4, 6
  30  [0, 15, 2, 24]           ADDI 15, 2, 24
  31  [7, 6, 2, 24]            SW 6, 2, 24
  32  [0, 6, 4, 7]             ADDI 6, 4, 7
  33  [0, 16, 2, 28]           ADDI 16, 2, 28
  34  [7, 6, 2, 28]            SW 6, 2, 28
  35  [0, 6, 2, 0]             ADDI 6, 2, 0
  36  [25, 0, 6]               MBIND 0, 6
  37  [25, 1, 7]               MBIND 1, 7
  38  [25, 2, 8]               MBIND 2, 8
  39  [25, 3, 12]              MBIND 3, 12
  40  [25, 4, 13]              MBIND 4, 13
  41  [25, 5, 14]              MBIND 5, 14
  42  [25, 6, 15]              MBIND 6, 15
  43  [25, 7, 16]              MBIND 7, 16
  44  [3, 5, 0, 57]            BR 5, 0, 57
  45  [28, 0, 4]               MADD 0, 4
  46  [28, 1, 4]               MADD 1, 4
  47  [28, 2, 4]               MADD 2, 4
  48  [28, 3, 4]               MADD 3, 4
  49  [28, 4, 4]               MADD 4, 4
  50  [28, 5, 4]               MADD 5, 4
  51  [28, 6, 4]               MADD 6, 4
  52  [28, 7, 4]               MADD 7, 4
  53  [16, 7, 4, 1]            SLLI 7, 4, 1
  54  [0, 5, 5, -1]            ADDI 5, 5, -1
  55  [11, 4, 7, 4]            XOR 4, 7, 4
  56  [3, 5, 1, 45]            BR 5, 1, 45
  57  [0, 4, 0, 0]             ADDI 4, 0, 0
  58  [0, 5, 0, 1]             ADDI 5, 0, 1
  59  [0, 7, 0, 9]             ADDI 7, 0, 9
  60  [6, 8, 6, 0]             LW 8, 6, 0
  61  [21, 8, 8, 5]            MUL 8, 8, 5
  62  [20, 4, 8, 4]            ADD 4, 8, 4
  63  [0, 5, 5, 1]             ADDI 5, 5, 1
  64  [0, 6, 6, 4]             ADDI 6, 6, 4
  65  [11, 9, 5, 7]            XOR 9, 5, 7
  66  [3, 9, 1, 60]            BR 9, 1, 60
  67  [0, 2, 2, 32]            ADDI 2, 2, 32
  68  [5, 1]                   JREG 1
```

<a id="listing-45"></a>
### Compiled listing 45

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [0, 6, 0, 1]             ADDI 6, 0, 1
  13  [3, 5, 0, 15]            BR 5, 0, 15
  14  [0, 6, 0, 100]           ADDI 6, 0, 100
  15  [0, 2, 2, -400]          ADDI 2, 2, -400
  16  [0, 7, 0, 0]             ADDI 7, 0, 0
  17  [0, 8, 2, 0]             ADDI 8, 2, 0
  18  [0, 12, 0, 99]           ADDI 12, 0, 99
  19  [4, 0, 24]               LINK 0, 24
  20  [29, 0]                  MFLUSH 0
  21  [0, 7, 7, 1]             ADDI 7, 7, 1
  22  [11, 9, 7, 6]            XOR 9, 7, 6
  23  [3, 9, 0, 38]            BR 9, 0, 38
  24  [16, 13, 7, 2]           SLLI 13, 7, 2
  25  [20, 13, 8, 13]          ADD 13, 8, 13
  26  [7, 7, 13, 0]            SW 7, 13, 0
  27  [25, 0, 13]              MBIND 0, 13
  28  [0, 13, 0, 0]            ADDI 13, 0, 0
  29  [28, 0, 4]               MADD 0, 4
  30  [0, 14, 13, 0]           ADDI 14, 13, 0
  31  [16, 13, 4, 1]           SLLI 13, 4, 1
  32  [11, 4, 13, 4]           XOR 4, 13, 4
  33  [3, 5, 1, 20]            BR 5, 1, 20
  34  [0, 13, 14, 1]           ADDI 13, 14, 1
  35  [17, 9, 14, 12]          SLTU 9, 14, 12
  36  [3, 9, 1, 29]            BR 9, 1, 29
  37  [4, 0, 20]               LINK 0, 20
  38  [0, 4, 0, 0]             ADDI 4, 0, 0
  39  [16, 6, 6, 2]            SLLI 6, 6, 2
  40  [0, 5, 2, 0]             ADDI 5, 2, 0
  41  [20, 6, 5, 6]            ADD 6, 5, 6
  42  [0, 7, 0, 1]             ADDI 7, 0, 1
  43  [6, 8, 5, 0]             LW 8, 5, 0
  44  [21, 8, 8, 7]            MUL 8, 8, 7
  45  [20, 4, 8, 4]            ADD 4, 8, 4
  46  [0, 5, 5, 4]             ADDI 5, 5, 4
  47  [0, 7, 7, 1]             ADDI 7, 7, 1
  48  [11, 9, 5, 6]            XOR 9, 5, 6
  49  [3, 9, 1, 43]            BR 9, 1, 43
  50  [0, 2, 2, 400]           ADDI 2, 2, 400
  51  [5, 1]                   JREG 1
```

<a id="listing-46"></a>
### Compiled listing 46

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 3, 4, 0]             ADDI 3, 4, 0
   4  [6, 4, 4, 0]             LW 4, 4, 0
   5  [6, 5, 3, 4]             LW 5, 3, 4
   6  [4, 1, 12]               LINK 1, 12
   7  [7, 4, 3, 8]             SW 4, 3, 8
   8  [6, 1, 2, 12]            LW 1, 2, 12
   9  [6, 3, 2, 8]             LW 3, 2, 8
  10  [0, 2, 2, 16]            ADDI 2, 2, 16
  11  [5, 1]                   JREG 1
  12  [0, 2, 2, -32]           ADDI 2, 2, -32
  13  [7, 4, 2, 0]             SW 4, 2, 0
  14  [0, 6, 4, 1]             ADDI 6, 4, 1
  15  [0, 7, 2, 4]             ADDI 7, 2, 4
  16  [7, 6, 2, 4]             SW 6, 2, 4
  17  [0, 6, 4, 2]             ADDI 6, 4, 2
  18  [0, 8, 2, 8]             ADDI 8, 2, 8
  19  [7, 6, 2, 8]             SW 6, 2, 8
  20  [0, 6, 4, 3]             ADDI 6, 4, 3
  21  [0, 12, 2, 12]           ADDI 12, 2, 12
  22  [7, 6, 2, 12]            SW 6, 2, 12
  23  [0, 6, 4, 4]             ADDI 6, 4, 4
  24  [0, 13, 2, 16]           ADDI 13, 2, 16
  25  [7, 6, 2, 16]            SW 6, 2, 16
  26  [0, 6, 4, 5]             ADDI 6, 4, 5
  27  [0, 14, 2, 20]           ADDI 14, 2, 20
  28  [7, 6, 2, 20]            SW 6, 2, 20
  29  [0, 6, 4, 6]             ADDI 6, 4, 6
  30  [0, 15, 2, 24]           ADDI 15, 2, 24
  31  [7, 6, 2, 24]            SW 6, 2, 24
  32  [0, 6, 4, 7]             ADDI 6, 4, 7
  33  [0, 16, 2, 28]           ADDI 16, 2, 28
  34  [7, 6, 2, 28]            SW 6, 2, 28
  35  [0, 6, 2, 0]             ADDI 6, 2, 0
  36  [25, 0, 6]               MBIND 0, 6
  37  [25, 1, 7]               MBIND 1, 7
  38  [25, 2, 8]               MBIND 2, 8
  39  [25, 3, 12]              MBIND 3, 12
  40  [25, 4, 13]              MBIND 4, 13
  41  [25, 5, 14]              MBIND 5, 14
  42  [25, 6, 15]              MBIND 6, 15
  43  [25, 7, 16]              MBIND 7, 16
  44  [3, 5, 0, 57]            BR 5, 0, 57
  45  [28, 0, 4]               MADD 0, 4
  46  [28, 1, 4]               MADD 1, 4
  47  [28, 2, 4]               MADD 2, 4
  48  [28, 3, 4]               MADD 3, 4
  49  [28, 4, 4]               MADD 4, 4
  50  [28, 5, 4]               MADD 5, 4
  51  [28, 6, 4]               MADD 6, 4
  52  [28, 7, 4]               MADD 7, 4
  53  [16, 7, 4, 1]            SLLI 7, 4, 1
  54  [0, 5, 5, -1]            ADDI 5, 5, -1
  55  [11, 4, 7, 4]            XOR 4, 7, 4
  56  [3, 5, 1, 45]            BR 5, 1, 45
  57  [29, 0]                  MFLUSH 0
  58  [29, 1]                  MFLUSH 1
  59  [29, 2]                  MFLUSH 2
  60  [29, 3]                  MFLUSH 3
  61  [29, 4]                  MFLUSH 4
  62  [29, 5]                  MFLUSH 5
  63  [29, 6]                  MFLUSH 6
  64  [29, 7]                  MFLUSH 7
  65  [0, 4, 0, 0]             ADDI 4, 0, 0
  66  [0, 5, 0, 1]             ADDI 5, 0, 1
  67  [0, 7, 0, 9]             ADDI 7, 0, 9
  68  [6, 8, 6, 0]             LW 8, 6, 0
  69  [21, 8, 8, 5]            MUL 8, 8, 5
  70  [20, 4, 8, 4]            ADD 4, 8, 4
  71  [0, 5, 5, 1]             ADDI 5, 5, 1
  72  [0, 6, 6, 4]             ADDI 6, 6, 4
  73  [11, 9, 5, 7]            XOR 9, 5, 7
  74  [3, 9, 1, 68]            BR 9, 1, 68
  75  [0, 2, 2, 32]            ADDI 2, 2, 32
  76  [5, 1]                   JREG 1
```

<a id="listing-47"></a>
### Compiled listing 47

Address | encoded fields | decoded instruction and operands

```text
   0  [3, 5, 0, 14]            BR 5, 0, 14
   1  [0, 6, 4, 0]             ADDI 6, 4, 0
   2  [0, 4, 0, 1]             ADDI 4, 0, 1
   3  [4, 0, 8]                LINK 0, 8
   4  [21, 4, 7, 4]            MUL 4, 7, 4
   5  [2, 5, 5, 1]             SRLI 5, 5, 1
   6  [21, 6, 6, 6]            MUL 6, 6, 6
   7  [3, 5, 0, 13]            BR 5, 0, 13
   8  [1, 8, 5, 1]             ANDI 8, 5, 1
   9  [0, 7, 6, 0]             ADDI 7, 6, 0
  10  [3, 8, 1, 4]             BR 8, 1, 4
  11  [0, 7, 0, 1]             ADDI 7, 0, 1
  12  [4, 0, 4]                LINK 0, 4
  13  [5, 1]                   JREG 1
  14  [0, 4, 0, 1]             ADDI 4, 0, 1
  15  [5, 1]                   JREG 1
  16  [0, 2, 2, -16]           ADDI 2, 2, -16
  17  [7, 1, 2, 12]            SW 1, 2, 12
  18  [7, 3, 2, 8]             SW 3, 2, 8
  19  [0, 4, 0, 0]             ADDI 4, 0, 0
  20  [25, 4, 4]               IN 4, 4
  21  [0, 3, 4, 0]             ADDI 3, 4, 0
  22  [0, 4, 0, 1]             ADDI 4, 0, 1
  23  [25, 4, 4]               IN 4, 4
  24  [0, 5, 4, 0]             ADDI 5, 4, 0
  25  [0, 4, 3, 0]             ADDI 4, 3, 0
  26  [4, 1, 0]                LINK 1, 0
  27  [0, 5, 4, 0]             ADDI 5, 4, 0
  28  [0, 4, 0, 2]             ADDI 4, 0, 2
  29  [26, 5, 4]               OUT 5, 4
  30  [6, 1, 2, 12]            LW 1, 2, 12
  31  [6, 3, 2, 8]             LW 3, 2, 8
  32  [0, 2, 2, 16]            ADDI 2, 2, 16
  33  [5, 1]                   JREG 1
```

<a id="listing-48"></a>
### Compiled listing 48

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [25, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [25, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [26, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 2, 2, -16]           ADDI 2, 2, -16
  19  [11, 12, 4, 5]           XOR 12, 4, 5
  20  [19, 13, 12, 0]          SNEZ 13, 12, 0
  21  [17, 14, 4, 5]           SLTU 14, 4, 5
  22  [12, 15, 14, 1]          XORI 15, 14, 1
  23  [17, 16, 5, 4]           SLTU 16, 5, 4
  24  [12, 17, 16, 1]          XORI 17, 16, 1
  25  [7, 4, 2, 12]            SW 4, 2, 12
  26  [7, 5, 2, 8]             SW 5, 2, 8
  27  [6, 8, 2, 12]            LW 8, 2, 12
  28  [6, 6, 2, 8]             LW 6, 2, 8
  29  [13, 7, 5, 1]            ORI 7, 5, 1
  30  [23, 18, 4, 7]           DIVU 18, 4, 7
  31  [21, 19, 18, 7]          MUL 19, 18, 7
  32  [8, 19, 4, 19]           SUB 19, 4, 19
  33  [20, 20, 5, 4]           ADD 20, 5, 4
  34  [8, 21, 4, 5]            SUB 21, 4, 5
  35  [21, 20, 20, 21]         MUL 20, 20, 21
  36  [11, 18, 18, 20]         XOR 18, 18, 20
  37  [11, 18, 18, 19]         XOR 18, 18, 19
  38  [14, 19, 4, 5]           SLL 19, 4, 5
  39  [15, 20, 4, 5]           SRL 20, 4, 5
  40  [10, 19, 19, 20]         OR 19, 19, 20
  41  [12, 20, 4, -1]          XORI 20, 4, -1
  42  [9, 20, 20, 5]           AND 20, 20, 5
  43  [8, 21, 0, 5]            SUB 21, 0, 5
  44  [10, 21, 21, 4]          OR 21, 21, 4
  45  [11, 20, 20, 21]         XOR 20, 20, 21
  46  [20, 19, 19, 20]         ADD 19, 19, 20
  47  [20, 18, 19, 18]         ADD 18, 19, 18
  48  [16, 16, 16, 1]          SLLI 16, 16, 1
  49  [10, 14, 16, 14]         OR 14, 16, 14
  50  [16, 17, 17, 2]          SLLI 17, 17, 2
  51  [10, 14, 14, 17]         OR 14, 14, 17
  52  [16, 15, 15, 3]          SLLI 15, 15, 3
  53  [10, 14, 14, 15]         OR 14, 14, 15
  54  [11, 14, 18, 14]         XOR 14, 18, 14
  55  [18, 12, 12, 0]          SEQZ 12, 12, 0
  56  [16, 13, 13, 1]          SLLI 13, 13, 1
  57  [10, 12, 13, 12]         OR 12, 13, 12
  58  [20, 12, 14, 12]         ADD 12, 14, 12
  59  [3, 4, 0, 62]            BR 4, 0, 62
  60  [0, 8, 8, 1]             ADDI 8, 8, 1
  61  [3, 8, 1, 65]            BR 8, 1, 65
  62  [3, 5, 1, 66]            BR 5, 1, 66
  63  [0, 6, 6, -1]            ADDI 6, 6, -1
  64  [3, 6, 0, 66]            BR 6, 0, 66
  65  [11, 12, 8, 12]          XOR 12, 8, 12
  66  [1, 13, 5, 31]           ANDI 13, 5, 31
  67  [0, 14, 5, 0]            ADDI 14, 5, 0
  68  [3, 4, 0, 70]            BR 4, 0, 70
  69  [0, 14, 6, 0]            ADDI 14, 6, 0
  70  [20, 12, 12, 14]         ADD 12, 12, 14
  71  [8, 14, 5, 4]            SUB 14, 5, 4
  72  [20, 8, 14, 8]           ADD 8, 14, 8
  73  [21, 8, 8, 7]            MUL 8, 8, 7
  74  [23, 7, 8, 7]            DIVU 7, 8, 7
  75  [13, 8, 4, 1]            ORI 8, 4, 1
  76  [24, 7, 7, 8]            REMU 7, 7, 8
  77  [0, 8, 0, -1]            ADDI 8, 0, -1
  78  [15, 8, 8, 13]           SRL 8, 8, 13
  79  [9, 4, 8, 4]             AND 4, 8, 4
  80  [9, 4, 4, 7]             AND 4, 4, 7
  81  [10, 4, 4, 5]            OR 4, 4, 5
  82  [11, 4, 4, 6]            XOR 4, 4, 6
  83  [0, 7, 4, 1]             ADDI 7, 4, 1
  84  [11, 6, 7, 6]            XOR 6, 7, 6
  85  [20, 6, 12, 6]           ADD 6, 12, 6
  86  [16, 5, 5, 16]           SLLI 5, 5, 16
  87  [2, 5, 5, 16]            SRLI 5, 5, 16
  88  [11, 5, 6, 5]            XOR 5, 6, 5
  89  [20, 4, 4, 5]            ADD 4, 4, 5
  90  [0, 4, 4, 13]            ADDI 4, 4, 13
  91  [0, 2, 2, 16]            ADDI 2, 2, 16
  92  [5, 1]                   JREG 1
```

<a id="listing-49"></a>
### Compiled listing 49

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [25, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [25, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [26, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 2, 2, -32]           ADDI 2, 2, -32
  19  [7, 1, 2, 28]            SW 1, 2, 28
  20  [7, 3, 2, 24]            SW 3, 2, 24
  21  [7, 22, 2, 20]           SW 22, 2, 20
  22  [7, 23, 2, 16]           SW 23, 2, 16
  23  [7, 24, 2, 12]           SW 24, 2, 12
  24  [7, 25, 2, 8]            SW 25, 2, 8
  25  [0, 22, 5, 0]            ADDI 22, 5, 0
  26  [0, 23, 4, 0]            ADDI 23, 4, 0
  27  [0, 4, 0, 65536]         ADDI 4, 0, 65536
  28  [0, 4, 4, -1]            ADDI 4, 4, -1
  29  [9, 5, 23, 4]            AND 5, 23, 4
  30  [0, 6, 0, 4294934528]    ADDI 6, 0, 4294934528
  31  [20, 5, 5, 6]            ADD 5, 5, 6
  32  [9, 4, 22, 4]            AND 4, 22, 4
  33  [0, 24, 4, 1]            ADDI 24, 4, 1
  34  [22, 4, 5, 24]           MULH 4, 5, 24
  35  [21, 5, 5, 24]           MUL 5, 5, 24
  36  [0, 3, 5, 17]            ADDI 3, 5, 17
  37  [17, 5, 3, 5]            SLTU 5, 3, 5
  38  [20, 5, 4, 5]            ADD 5, 4, 5
  39  [0, 4, 3, 0]             ADDI 4, 3, 0
  40  [0, 6, 24, 0]            ADDI 6, 24, 0
  41  [0, 7, 0, 0]             ADDI 7, 0, 0
  42  [4, 1, 73]               LINK 1, 73
  43  [0, 25, 4, 0]            ADDI 25, 4, 0
  44  [21, 24, 4, 24]          MUL 24, 4, 24
  45  [1, 4, 23, 255]          ANDI 4, 23, 255
  46  [4, 1, 135]              LINK 1, 135
  47  [0, 23, 4, 0]            ADDI 23, 4, 0
  48  [1, 4, 22, 15]           ANDI 4, 22, 15
  49  [0, 4, 4, 1]             ADDI 4, 4, 1
  50  [4, 1, 135]              LINK 1, 135
  51  [0, 5, 4, 0]             ADDI 5, 4, 0
  52  [0, 4, 23, 0]            ADDI 4, 23, 0
  53  [4, 1, 162]              LINK 1, 162
  54  [4, 1, 297]              LINK 1, 297
  55  [0, 7, 0, 1073217536]    ADDI 7, 0, 1073217536
  56  [0, 6, 0, 0]             ADDI 6, 0, 0
  57  [4, 1, 336]              LINK 1, 336
  58  [0, 6, 4, 0]             ADDI 6, 4, 0
  59  [0, 7, 5, 0]             ADDI 7, 5, 0
  60  [4, 1, 336]              LINK 1, 336
  61  [20, 3, 3, 25]           ADD 3, 3, 25
  62  [8, 3, 3, 24]            SUB 3, 3, 24
  63  [4, 1, 549]              LINK 1, 549
  64  [11, 4, 3, 4]            XOR 4, 3, 4
  65  [6, 1, 2, 28]            LW 1, 2, 28
  66  [6, 3, 2, 24]            LW 3, 2, 24
  67  [6, 22, 2, 20]           LW 22, 2, 20
  68  [6, 23, 2, 16]           LW 23, 2, 16
  69  [6, 24, 2, 12]           LW 24, 2, 12
  70  [6, 25, 2, 8]            LW 25, 2, 8
  71  [0, 2, 2, 32]            ADDI 2, 2, 32
  72  [5, 1]                   JREG 1
  73  [2, 9, 5, 31]            SRLI 9, 5, 31
  74  [3, 9, 1, 83]            BR 9, 1, 83
  75  [0, 13, 5, 0]            ADDI 13, 5, 0
  76  [2, 9, 7, 31]            SRLI 9, 7, 31
  77  [3, 9, 0, 89]            BR 9, 0, 89
  78  [19, 8, 6, 0]            SNEZ 8, 6, 0
  79  [8, 6, 0, 6]             SUB 6, 0, 6
  80  [8, 12, 0, 7]            SUB 12, 0, 7
  81  [8, 14, 12, 8]           SUB 14, 12, 8
  82  [4, 0, 90]               LINK 0, 90
  83  [19, 8, 4, 0]            SNEZ 8, 4, 0
  84  [8, 4, 0, 4]             SUB 4, 0, 4
  85  [8, 12, 0, 5]            SUB 12, 0, 5
  86  [8, 13, 12, 8]           SUB 13, 12, 8
  87  [2, 9, 7, 31]            SRLI 9, 7, 31
  88  [3, 9, 1, 78]            BR 9, 1, 78
  89  [0, 14, 7, 0]            ADDI 14, 7, 0
  90  [0, 17, 0, 0]            ADDI 17, 0, 0
  91  [0, 16, 0, 0]            ADDI 16, 0, 0
  92  [0, 8, 0, 0]             ADDI 8, 0, 0
  93  [0, 12, 0, 0]            ADDI 12, 0, 0
  94  [0, 15, 0, 64]           ADDI 15, 0, 64
  95  [16, 18, 17, 1]          SLLI 18, 17, 1
  96  [2, 19, 13, 31]          SRLI 19, 13, 31
  97  [2, 17, 17, 31]          SRLI 17, 17, 31
  98  [16, 16, 16, 1]          SLLI 16, 16, 1
  99  [10, 16, 16, 17]         OR 16, 16, 17
 100  [10, 17, 18, 19]         OR 17, 18, 19
 101  [11, 9, 16, 14]          XOR 9, 16, 14
 102  [3, 9, 0, 105]           BR 9, 0, 105
 103  [17, 18, 16, 14]         SLTU 18, 16, 14
 104  [4, 0, 106]              LINK 0, 106
 105  [17, 18, 17, 6]          SLTU 18, 17, 6
 106  [2, 19, 4, 31]           SRLI 19, 4, 31
 107  [16, 13, 13, 1]          SLLI 13, 13, 1
 108  [10, 13, 13, 19]         OR 13, 13, 19
 109  [16, 4, 4, 1]            SLLI 4, 4, 1
 110  [2, 19, 8, 31]           SRLI 19, 8, 31
 111  [16, 12, 12, 1]          SLLI 12, 12, 1
 112  [10, 12, 12, 19]         OR 12, 12, 19
 113  [16, 8, 8, 1]            SLLI 8, 8, 1
 114  [12, 18, 18, 1]          XORI 18, 18, 1
 115  [10, 8, 8, 18]           OR 8, 8, 18
 116  [8, 18, 0, 18]           SUB 18, 0, 18
 117  [9, 19, 18, 14]          AND 19, 18, 14
 118  [9, 18, 18, 6]           AND 18, 18, 6
 119  [17, 20, 17, 18]         SLTU 20, 17, 18
 120  [8, 16, 16, 19]          SUB 16, 16, 19
 121  [8, 16, 16, 20]          SUB 16, 16, 20
 122  [0, 15, 15, -1]          ADDI 15, 15, -1
 123  [8, 17, 17, 18]          SUB 17, 17, 18
 124  [3, 15, 1, 95]           BR 15, 1, 95
 125  [11, 5, 7, 5]            XOR 5, 7, 5
 126  [2, 9, 5, 31]            SRLI 9, 5, 31
 127  [3, 9, 0, 132]           BR 9, 0, 132
 128  [19, 4, 8, 0]            SNEZ 4, 8, 0
 129  [8, 12, 0, 12]           SUB 12, 0, 12
 130  [8, 12, 12, 4]           SUB 12, 12, 4
 131  [8, 8, 0, 8]             SUB 8, 0, 8
 132  [0, 4, 8, 0]             ADDI 4, 8, 0
 133  [0, 5, 12, 0]            ADDI 5, 12, 0
 134  [5, 1]                   JREG 1
 135  [3, 4, 0, 161]           BR 4, 0, 161
 136  [0, 5, 0, 260046848]     ADDI 5, 0, 260046848
 137  [2, 9, 4, 31]            SRLI 9, 4, 31
 138  [3, 9, 1, 144]           BR 9, 1, 144
 139  [0, 6, 0, 4286578688]    ADDI 6, 0, 4286578688
 140  [16, 4, 4, 1]            SLLI 4, 4, 1
 141  [20, 5, 5, 6]            ADD 5, 5, 6
 142  [2, 9, 4, 31]            SRLI 9, 4, 31
 143  [3, 9, 0, 140]           BR 9, 0, 140
 144  [1, 6, 4, 31]            ANDI 6, 4, 31
 145  [19, 6, 6, 0]            SNEZ 6, 6, 0
 146  [16, 7, 4, 24]           SLLI 7, 4, 24
 147  [2, 7, 7, 29]            SRLI 7, 7, 29
 148  [10, 7, 7, 6]            OR 7, 7, 6
 149  [0, 6, 0, 1]             ADDI 6, 0, 1
 150  [0, 8, 0, 4]             ADDI 8, 0, 4
 151  [2, 4, 4, 8]             SRLI 4, 4, 8
 152  [17, 9, 8, 7]            SLTU 9, 8, 7
 153  [3, 9, 1, 157]           BR 9, 1, 157
 154  [0, 7, 7, -4]            ADDI 7, 7, -4
 155  [18, 6, 7, 0]            SEQZ 6, 7, 0
 156  [9, 6, 4, 6]             AND 6, 4, 6
 157  [20, 4, 5, 4]            ADD 4, 5, 4
 158  [0, 5, 0, 1056964608]    ADDI 5, 0, 1056964608
 159  [20, 5, 6, 5]            ADD 5, 6, 5
 160  [20, 4, 4, 5]            ADD 4, 4, 5
 161  [5, 1]                   JREG 1
 162  [0, 6, 4, 0]             ADDI 6, 4, 0
 163  [0, 12, 0, 2147483648]   ADDI 12, 0, 2147483648
 164  [0, 13, 12, -1]          ADDI 13, 12, -1
 165  [9, 7, 4, 13]            AND 7, 4, 13
 166  [0, 14, 0, 2139095040]   ADDI 14, 0, 2139095040
 167  [0, 4, 0, 2143289344]    ADDI 4, 0, 2143289344
 168  [17, 9, 14, 7]           SLTU 9, 14, 7
 169  [3, 9, 1, 181]           BR 9, 1, 181
 170  [9, 8, 5, 13]            AND 8, 5, 13
 171  [17, 9, 14, 8]           SLTU 9, 14, 8
 172  [3, 9, 1, 181]           BR 9, 1, 181
 173  [10, 14, 5, 6]           OR 14, 5, 6
 174  [9, 13, 14, 13]          AND 13, 14, 13
 175  [3, 13, 0, 181]          BR 13, 0, 181
 176  [0, 13, 0, 2139095040]   ADDI 13, 0, 2139095040
 177  [11, 9, 7, 13]           XOR 9, 7, 13
 178  [3, 9, 1, 182]           BR 9, 1, 182
 179  [11, 9, 8, 13]           XOR 9, 8, 13
 180  [3, 9, 1, 182]           BR 9, 1, 182
 181  [5, 1]                   JREG 1
 182  [11, 4, 5, 6]            XOR 4, 5, 6
 183  [9, 4, 4, 12]            AND 4, 4, 12
 184  [11, 9, 7, 13]           XOR 9, 7, 13
 185  [3, 9, 0, 243]           BR 9, 0, 243
 186  [3, 8, 0, 243]           BR 8, 0, 243
 187  [3, 7, 0, 181]           BR 7, 0, 181
 188  [0, 12, 0, 2139095040]   ADDI 12, 0, 2139095040
 189  [11, 9, 8, 12]           XOR 9, 8, 12
 190  [3, 9, 0, 181]           BR 9, 0, 181
 191  [0, 12, 0, 8388608]      ADDI 12, 0, 8388608
 192  [0, 13, 12, -1]          ADDI 13, 12, -1
 193  [2, 7, 7, 23]            SRLI 7, 7, 23
 194  [9, 6, 6, 13]            AND 6, 6, 13
 195  [3, 7, 0, 198]           BR 7, 0, 198
 196  [10, 12, 6, 12]          OR 12, 6, 12
 197  [4, 0, 205]              LINK 0, 205
 198  [0, 7, 0, 1]             ADDI 7, 0, 1
 199  [16, 12, 6, 1]           SLLI 12, 6, 1
 200  [16, 14, 6, 9]           SLLI 14, 6, 9
 201  [0, 7, 7, -1]            ADDI 7, 7, -1
 202  [0, 6, 12, 0]            ADDI 6, 12, 0
 203  [2, 9, 14, 31]           SRLI 9, 14, 31
 204  [3, 9, 0, 199]           BR 9, 0, 199
 205  [2, 6, 8, 23]            SRLI 6, 8, 23
 206  [9, 8, 5, 13]            AND 8, 5, 13
 207  [3, 6, 0, 211]           BR 6, 0, 211
 208  [0, 5, 0, 8388608]       ADDI 5, 0, 8388608
 209  [10, 5, 8, 5]            OR 5, 8, 5
 210  [4, 0, 218]              LINK 0, 218
 211  [0, 6, 0, 1]             ADDI 6, 0, 1
 212  [16, 5, 8, 1]            SLLI 5, 8, 1
 213  [16, 13, 8, 9]           SLLI 13, 8, 9
 214  [0, 6, 6, -1]            ADDI 6, 6, -1
 215  [0, 8, 5, 0]             ADDI 8, 5, 0
 216  [2, 9, 13, 31]           SRLI 9, 13, 31
 217  [3, 9, 0, 212]           BR 9, 0, 212
 218  [0, 13, 0, 0]            ADDI 13, 0, 0
 219  [17, 8, 12, 5]           SLTU 8, 12, 5
 220  [14, 12, 12, 8]          SLL 12, 12, 8
 221  [12, 8, 8, 127]          XORI 8, 8, 127
 222  [0, 14, 0, 27]           ADDI 14, 0, 27
 223  [16, 13, 13, 1]          SLLI 13, 13, 1
 224  [17, 15, 12, 5]          SLTU 15, 12, 5
 225  [12, 16, 15, 1]          XORI 16, 15, 1
 226  [0, 15, 15, -1]          ADDI 15, 15, -1
 227  [9, 15, 15, 5]           AND 15, 15, 5
 228  [8, 12, 12, 15]          SUB 12, 12, 15
 229  [10, 13, 13, 16]         OR 13, 13, 16
 230  [0, 14, 14, -1]          ADDI 14, 14, -1
 231  [16, 12, 12, 1]          SLLI 12, 12, 1
 232  [3, 14, 1, 223]          BR 14, 1, 223
 233  [8, 6, 7, 6]             SUB 6, 7, 6
 234  [20, 6, 6, 8]            ADD 6, 6, 8
 235  [19, 5, 12, 0]           SNEZ 5, 12, 0
 236  [10, 5, 13, 5]           OR 5, 13, 5
 237  [3, 6, 0, 246]           BR 6, 0, 246
 238  [2, 9, 6, 31]            SRLI 9, 6, 31
 239  [3, 9, 1, 246]           BR 9, 1, 246
 240  [0, 7, 0, 255]           ADDI 7, 0, 255
 241  [17, 9, 6, 7]            SLTU 9, 6, 7
 242  [3, 9, 1, 281]           BR 9, 1, 281
 243  [0, 5, 0, 2139095040]    ADDI 5, 0, 2139095040
 244  [10, 4, 4, 5]            OR 4, 4, 5
 245  [5, 1]                   JREG 1
 246  [0, 7, 0, 1]             ADDI 7, 0, 1
 247  [8, 7, 7, 6]             SUB 7, 7, 6
 248  [0, 8, 0, 64]            ADDI 8, 0, 64
 249  [17, 9, 7, 8]            SLTU 9, 7, 8
 250  [3, 9, 1, 253]           BR 9, 1, 253
 251  [19, 5, 5, 0]            SNEZ 5, 5, 0
 252  [4, 0, 280]              LINK 0, 280
 253  [15, 8, 5, 7]            SRL 8, 5, 7
 254  [0, 7, 7, -32]           ADDI 7, 7, -32
 255  [2, 9, 7, 31]            SRLI 9, 7, 31
 256  [8, 9, 0, 9]             SUB 9, 0, 9
 257  [16, 9, 9, 1]            SLLI 9, 9, 1
 258  [2, 7, 7, 31]            SRLI 7, 7, 31
 259  [10, 7, 7, 9]            OR 7, 7, 9
 260  [9, 7, 7, 8]             AND 7, 7, 8
 261  [0, 8, 6, 31]            ADDI 8, 6, 31
 262  [0, 12, 6, 63]           ADDI 12, 6, 63
 263  [2, 9, 8, 31]            SRLI 9, 8, 31
 264  [3, 9, 1, 267]           BR 9, 1, 267
 265  [14, 6, 5, 8]            SLL 6, 5, 8
 266  [4, 0, 270]              LINK 0, 270
 267  [8, 6, 0, 6]             SUB 6, 0, 6
 268  [2, 13, 5, 1]            SRLI 13, 5, 1
 269  [15, 6, 13, 6]           SRL 6, 13, 6
 270  [14, 5, 5, 12]           SLL 5, 5, 12
 271  [2, 9, 8, 31]            SRLI 9, 8, 31
 272  [8, 9, 0, 9]             SUB 9, 0, 9
 273  [16, 9, 9, 1]            SLLI 9, 9, 1
 274  [2, 8, 8, 31]            SRLI 8, 8, 31
 275  [10, 8, 8, 9]            OR 8, 8, 9
 276  [9, 5, 8, 5]             AND 5, 8, 5
 277  [10, 5, 5, 6]            OR 5, 5, 6
 278  [19, 5, 5, 0]            SNEZ 5, 5, 0
 279  [10, 5, 7, 5]            OR 5, 7, 5
 280  [0, 6, 0, 1]             ADDI 6, 0, 1
 281  [16, 6, 6, 23]           SLLI 6, 6, 23
 282  [1, 7, 5, 7]             ANDI 7, 5, 7
 283  [0, 9, 0, 5]             ADDI 9, 0, 5
 284  [17, 7, 7, 9]            SLTU 7, 7, 9
 285  [12, 7, 7, 1]            XORI 7, 7, 1
 286  [1, 8, 5, 15]            ANDI 8, 5, 15
 287  [0, 8, 8, -12]           ADDI 8, 8, -12
 288  [18, 8, 8, 0]            SEQZ 8, 8, 0
 289  [10, 7, 7, 8]            OR 7, 7, 8
 290  [2, 5, 5, 3]             SRLI 5, 5, 3
 291  [20, 5, 5, 6]            ADD 5, 5, 6
 292  [0, 6, 0, 4286578688]    ADDI 6, 0, 4286578688
 293  [20, 5, 5, 6]            ADD 5, 5, 6
 294  [20, 5, 5, 7]            ADD 5, 5, 7
 295  [10, 4, 5, 4]            OR 4, 5, 4
 296  [5, 1]                   JREG 1
 297  [0, 6, 4, 0]             ADDI 6, 4, 0
 298  [0, 8, 0, 8388608]       ADDI 8, 0, 8388608
 299  [0, 8, 8, -2]            ADDI 8, 8, -2
 300  [0, 5, 0, 2147483648]    ADDI 5, 0, 2147483648
 301  [9, 5, 4, 5]             AND 5, 4, 5
 302  [16, 12, 4, 1]           SLLI 12, 4, 1
 303  [2, 4, 12, 24]           SRLI 4, 12, 24
 304  [0, 7, 8, 1]             ADDI 7, 8, 1
 305  [0, 13, 0, 255]          ADDI 13, 0, 255
 306  [9, 7, 6, 7]             AND 7, 6, 7
 307  [11, 9, 4, 13]           XOR 9, 4, 13
 308  [3, 9, 1, 318]           BR 9, 1, 318
 309  [16, 4, 6, 29]           SLLI 4, 6, 29
 310  [2, 6, 6, 3]             SRLI 6, 6, 3
 311  [19, 7, 7, 0]            SNEZ 7, 7, 0
 312  [16, 7, 7, 19]           SLLI 7, 7, 19
 313  [10, 5, 6, 5]            OR 5, 6, 5
 314  [0, 6, 0, 2146435072]    ADDI 6, 0, 2146435072
 315  [10, 5, 5, 6]            OR 5, 5, 6
 316  [10, 5, 5, 7]            OR 5, 5, 7
 317  [5, 1]                   JREG 1
 318  [3, 12, 0, 334]          BR 12, 0, 334
 319  [3, 4, 1, 327]           BR 4, 1, 327
 320  [0, 4, 0, 1]             ADDI 4, 0, 1
 321  [16, 6, 7, 9]            SLLI 6, 7, 9
 322  [16, 7, 7, 1]            SLLI 7, 7, 1
 323  [0, 4, 4, -1]            ADDI 4, 4, -1
 324  [2, 9, 6, 31]            SRLI 9, 6, 31
 325  [3, 9, 0, 321]           BR 9, 0, 321
 326  [9, 7, 7, 8]             AND 7, 7, 8
 327  [0, 4, 4, 896]           ADDI 4, 4, 896
 328  [16, 6, 4, 20]           SLLI 6, 4, 20
 329  [16, 4, 7, 29]           SLLI 4, 7, 29
 330  [2, 7, 7, 3]             SRLI 7, 7, 3
 331  [10, 6, 6, 7]            OR 6, 6, 7
 332  [10, 5, 6, 5]            OR 5, 6, 5
 333  [5, 1]                   JREG 1
 334  [0, 4, 0, 0]             ADDI 4, 0, 0
 335  [5, 1]                   JREG 1
 336  [0, 8, 5, 0]             ADDI 8, 5, 0
 337  [0, 14, 0, 2147483648]   ADDI 14, 0, 2147483648
 338  [0, 14, 14, -1]          ADDI 14, 14, -1
 339  [9, 5, 5, 14]            AND 5, 5, 14
 340  [9, 13, 7, 14]           AND 13, 7, 14
 341  [0, 12, 4, 0]            ADDI 12, 4, 0
 342  [11, 9, 5, 13]           XOR 9, 5, 13
 343  [3, 9, 0, 346]           BR 9, 0, 346
 344  [17, 13, 5, 13]          SLTU 13, 5, 13
 345  [4, 0, 347]              LINK 0, 347
 346  [17, 13, 12, 6]          SLTU 13, 12, 6
 347  [0, 16, 12, 0]           ADDI 16, 12, 0
 348  [0, 15, 8, 0]            ADDI 15, 8, 0
 349  [0, 4, 6, 0]             ADDI 4, 6, 0
 350  [0, 5, 7, 0]             ADDI 5, 7, 0
 351  [3, 13, 1, 356]          BR 13, 1, 356
 352  [0, 16, 6, 0]            ADDI 16, 6, 0
 353  [0, 15, 7, 0]            ADDI 15, 7, 0
 354  [0, 4, 12, 0]            ADDI 4, 12, 0
 355  [0, 5, 8, 0]             ADDI 5, 8, 0
 356  [9, 18, 5, 14]           AND 18, 5, 14
 357  [2, 13, 18, 20]          SRLI 13, 18, 20
 358  [0, 19, 0, 2047]         ADDI 19, 0, 2047
 359  [9, 17, 15, 14]          AND 17, 15, 14
 360  [17, 9, 13, 19]          SLTU 9, 13, 19
 361  [3, 9, 1, 380]           BR 9, 1, 380
 362  [0, 6, 0, 2146435072]    ADDI 6, 0, 2146435072
 363  [11, 12, 18, 6]          XOR 12, 18, 6
 364  [10, 12, 4, 12]          OR 12, 4, 12
 365  [3, 12, 1, 417]          BR 12, 1, 417
 366  [11, 6, 17, 6]           XOR 6, 17, 6
 367  [10, 6, 16, 6]           OR 6, 16, 6
 368  [19, 6, 6, 0]            SNEZ 6, 6, 0
 369  [11, 7, 7, 8]            XOR 7, 7, 8
 370  [12, 10, 7, 2147483648]  XORI 10, 7, 2147483648
 371  [0, 9, 0, 2147483648]    ADDI 9, 0, 2147483648
 372  [17, 7, 10, 9]           SLTU 7, 10, 9
 373  [12, 7, 7, 1]            XORI 7, 7, 1
 374  [10, 6, 7, 6]            OR 6, 7, 6
 375  [3, 6, 1, 377]           BR 6, 1, 377
 376  [0, 5, 0, 2146959360]    ADDI 5, 0, 2146959360
 377  [8, 6, 0, 6]             SUB 6, 0, 6
 378  [9, 4, 6, 4]             AND 4, 6, 4
 379  [5, 1]                   JREG 1
 380  [10, 19, 16, 17]         OR 19, 16, 17
 381  [3, 19, 0, 420]          BR 19, 0, 420
 382  [0, 6, 0, -1]            ADDI 6, 0, -1
 383  [0, 6, 6, 1]             ADDI 6, 6, 1
 384  [18, 12, 6, 0]           SEQZ 12, 6, 0
 385  [20, 12, 12, 14]         ADD 12, 12, 14
 386  [19, 14, 13, 0]          SNEZ 14, 13, 0
 387  [2, 20, 17, 20]          SRLI 20, 17, 20
 388  [19, 6, 20, 0]           SNEZ 6, 20, 0
 389  [0, 17, 0, 1048576]      ADDI 17, 0, 1048576
 390  [0, 17, 17, -1]          ADDI 17, 17, -1
 391  [9, 18, 5, 17]           AND 18, 5, 17
 392  [9, 15, 15, 17]          AND 15, 15, 17
 393  [16, 6, 6, 20]           SLLI 6, 6, 20
 394  [10, 19, 6, 15]          OR 19, 6, 15
 395  [18, 6, 13, 0]           SEQZ 6, 13, 0
 396  [20, 6, 13, 6]           ADD 6, 13, 6
 397  [18, 15, 20, 0]          SEQZ 15, 20, 0
 398  [20, 20, 20, 15]         ADD 20, 20, 15
 399  [16, 18, 18, 3]          SLLI 18, 18, 3
 400  [16, 14, 14, 23]         SLLI 14, 14, 23
 401  [10, 14, 14, 18]         OR 14, 14, 18
 402  [2, 15, 4, 29]           SRLI 15, 4, 29
 403  [16, 17, 19, 3]          SLLI 17, 19, 3
 404  [2, 18, 16, 29]          SRLI 18, 16, 29
 405  [10, 18, 17, 18]         OR 18, 17, 18
 406  [16, 17, 16, 3]          SLLI 17, 16, 3
 407  [11, 9, 6, 20]           XOR 9, 6, 20
 408  [3, 9, 0, 476]           BR 9, 0, 476
 409  [8, 20, 6, 20]           SUB 20, 6, 20
 410  [0, 21, 0, 64]           ADDI 21, 0, 64
 411  [17, 9, 20, 21]          SLTU 9, 20, 21
 412  [3, 9, 1, 425]           BR 9, 1, 425
 413  [0, 18, 0, 0]            ADDI 18, 0, 0
 414  [10, 16, 16, 19]         OR 16, 16, 19
 415  [19, 17, 16, 0]          SNEZ 17, 16, 0
 416  [4, 0, 476]              LINK 0, 476
 417  [0, 4, 0, 0]             ADDI 4, 0, 0
 418  [0, 5, 0, 2146959360]    ADDI 5, 0, 2146959360
 419  [5, 1]                   JREG 1
 420  [10, 13, 4, 18]          OR 13, 4, 18
 421  [3, 13, 1, 545]          BR 13, 1, 545
 422  [9, 4, 6, 12]            AND 4, 6, 12
 423  [9, 5, 7, 8]             AND 5, 7, 8
 424  [5, 1]                   JREG 1
 425  [0, 2, 2, -16]           ADDI 2, 2, -16
 426  [7, 3, 2, 12]            SW 3, 2, 12
 427  [7, 22, 2, 8]            SW 22, 2, 8
 428  [7, 23, 2, 4]            SW 23, 2, 4
 429  [7, 24, 2, 0]            SW 24, 2, 0
 430  [0, 21, 20, -32]         ADDI 21, 20, -32
 431  [15, 16, 18, 20]         SRL 16, 18, 20
 432  [2, 9, 21, 31]           SRLI 9, 21, 31
 433  [3, 9, 1, 436]           BR 9, 1, 436
 434  [0, 19, 16, 0]           ADDI 19, 16, 0
 435  [4, 0, 441]              LINK 0, 441
 436  [15, 19, 17, 20]         SRL 19, 17, 20
 437  [12, 3, 20, -1]          XORI 3, 20, -1
 438  [16, 22, 18, 1]          SLLI 22, 18, 1
 439  [14, 3, 22, 3]           SLL 3, 22, 3
 440  [10, 19, 19, 3]          OR 19, 19, 3
 441  [2, 9, 21, 31]           SRLI 9, 21, 31
 442  [8, 9, 0, 9]             SUB 9, 0, 9
 443  [16, 9, 9, 1]            SLLI 9, 9, 1
 444  [2, 21, 21, 31]          SRLI 21, 21, 31
 445  [10, 21, 21, 9]          OR 21, 21, 9
 446  [8, 23, 0, 20]           SUB 23, 0, 20
 447  [0, 3, 0, 32]            ADDI 3, 0, 32
 448  [8, 3, 3, 20]            SUB 3, 3, 20
 449  [14, 22, 17, 23]         SLL 22, 17, 23
 450  [2, 9, 3, 31]            SRLI 9, 3, 31
 451  [3, 9, 1, 454]           BR 9, 1, 454
 452  [0, 17, 22, 0]           ADDI 17, 22, 0
 453  [4, 0, 461]              LINK 0, 461
 454  [0, 24, 0, 64]           ADDI 24, 0, 64
 455  [8, 20, 24, 20]          SUB 20, 24, 20
 456  [14, 18, 18, 23]         SLL 18, 18, 23
 457  [12, 20, 20, -1]         XORI 20, 20, -1
 458  [2, 17, 17, 1]           SRLI 17, 17, 1
 459  [15, 17, 17, 20]         SRL 17, 17, 20
 460  [10, 17, 18, 17]         OR 17, 18, 17
 461  [9, 18, 21, 16]          AND 18, 21, 16
 462  [2, 9, 3, 31]            SRLI 9, 3, 31
 463  [8, 9, 0, 9]             SUB 9, 0, 9
 464  [16, 9, 9, 1]            SLLI 9, 9, 1
 465  [2, 3, 3, 31]            SRLI 3, 3, 31
 466  [10, 3, 3, 9]            OR 3, 3, 9
 467  [9, 3, 3, 22]            AND 3, 3, 22
 468  [10, 16, 3, 17]          OR 16, 3, 17
 469  [19, 16, 16, 0]          SNEZ 16, 16, 0
 470  [10, 17, 19, 16]         OR 17, 19, 16
 471  [6, 3, 2, 12]            LW 3, 2, 12
 472  [6, 22, 2, 8]            LW 22, 2, 8
 473  [6, 23, 2, 4]            LW 23, 2, 4
 474  [6, 24, 2, 0]            LW 24, 2, 0
 475  [0, 2, 2, 16]            ADDI 2, 2, 16
 476  [9, 5, 5, 12]            AND 5, 5, 12
 477  [10, 12, 14, 15]         OR 12, 14, 15
 478  [11, 7, 7, 8]            XOR 7, 7, 8
 479  [16, 4, 4, 3]            SLLI 4, 4, 3
 480  [2, 9, 7, 31]            SRLI 9, 7, 31
 481  [3, 9, 1, 503]           BR 9, 1, 503
 482  [20, 4, 17, 4]           ADD 4, 17, 4
 483  [17, 7, 4, 17]           SLTU 7, 4, 17
 484  [20, 12, 18, 12]         ADD 12, 18, 12
 485  [20, 7, 12, 7]           ADD 7, 12, 7
 486  [2, 8, 7, 24]            SRLI 8, 7, 24
 487  [3, 8, 0, 526]           BR 8, 0, 526
 488  [2, 4, 4, 1]             SRLI 4, 4, 1
 489  [16, 12, 7, 31]          SLLI 12, 7, 31
 490  [2, 8, 7, 1]             SRLI 8, 7, 1
 491  [1, 7, 17, 1]            ANDI 7, 17, 1
 492  [10, 4, 4, 7]            OR 4, 4, 7
 493  [10, 4, 4, 12]           OR 4, 4, 12
 494  [0, 6, 6, 1]             ADDI 6, 6, 1
 495  [0, 12, 0, 2047]         ADDI 12, 0, 2047
 496  [0, 7, 8, 0]             ADDI 7, 8, 0
 497  [17, 9, 6, 12]           SLTU 9, 6, 12
 498  [3, 9, 1, 526]           BR 9, 1, 526
 499  [0, 4, 0, 0]             ADDI 4, 0, 0
 500  [0, 6, 0, 2146435072]    ADDI 6, 0, 2146435072
 501  [10, 5, 5, 6]            OR 5, 5, 6
 502  [5, 1]                   JREG 1
 503  [17, 7, 4, 17]           SLTU 7, 4, 17
 504  [8, 8, 12, 18]           SUB 8, 12, 18
 505  [8, 7, 8, 7]             SUB 7, 8, 7
 506  [8, 4, 4, 17]            SUB 4, 4, 17
 507  [10, 8, 4, 7]            OR 8, 4, 7
 508  [3, 8, 0, 546]           BR 8, 0, 546
 509  [0, 8, 0, 2]             ADDI 8, 0, 2
 510  [17, 9, 13, 8]           SLTU 9, 13, 8
 511  [3, 9, 1, 526]           BR 9, 1, 526
 512  [2, 8, 7, 23]            SRLI 8, 7, 23
 513  [3, 8, 1, 526]           BR 8, 1, 526
 514  [0, 12, 0, 2]            ADDI 12, 0, 2
 515  [2, 8, 4, 31]            SRLI 8, 4, 31
 516  [16, 13, 7, 1]           SLLI 13, 7, 1
 517  [10, 8, 13, 8]           OR 8, 13, 8
 518  [0, 6, 6, -1]            ADDI 6, 6, -1
 519  [16, 4, 4, 1]            SLLI 4, 4, 1
 520  [17, 9, 6, 12]           SLTU 9, 6, 12
 521  [3, 9, 1, 495]           BR 9, 1, 495
 522  [2, 13, 7, 22]           SRLI 13, 7, 22
 523  [0, 7, 8, 0]             ADDI 7, 8, 0
 524  [3, 13, 0, 515]          BR 13, 0, 515
 525  [4, 0, 495]              LINK 0, 495
 526  [0, 6, 6, -1]            ADDI 6, 6, -1
 527  [16, 6, 6, 20]           SLLI 6, 6, 20
 528  [1, 12, 4, 7]            ANDI 12, 4, 7
 529  [0, 8, 0, 1]             ADDI 8, 0, 1
 530  [0, 13, 0, 4]            ADDI 13, 0, 4
 531  [2, 4, 4, 3]             SRLI 4, 4, 3
 532  [17, 9, 13, 12]          SLTU 9, 13, 12
 533  [3, 9, 1, 537]           BR 9, 1, 537
 534  [0, 12, 12, -4]          ADDI 12, 12, -4
 535  [18, 8, 12, 0]           SEQZ 8, 12, 0
 536  [9, 8, 4, 8]             AND 8, 4, 8
 537  [16, 12, 7, 29]          SLLI 12, 7, 29
 538  [10, 12, 4, 12]          OR 12, 4, 12
 539  [2, 7, 7, 3]             SRLI 7, 7, 3
 540  [20, 6, 6, 7]            ADD 6, 6, 7
 541  [20, 4, 12, 8]           ADD 4, 12, 8
 542  [17, 7, 4, 12]           SLTU 7, 4, 12
 543  [20, 6, 6, 7]            ADD 6, 6, 7
 544  [10, 5, 6, 5]            OR 5, 6, 5
 545  [5, 1]                   JREG 1
 546  [0, 4, 0, 0]             ADDI 4, 0, 0
 547  [0, 5, 0, 0]             ADDI 5, 0, 0
 548  [5, 1]                   JREG 1
 549  [0, 6, 4, 0]             ADDI 6, 4, 0
 550  [0, 4, 0, 0]             ADDI 4, 0, 0
 551  [2, 9, 5, 31]            SRLI 9, 5, 31
 552  [3, 9, 1, 577]           BR 9, 1, 577
 553  [16, 7, 5, 1]            SLLI 7, 5, 1
 554  [2, 7, 7, 21]            SRLI 7, 7, 21
 555  [0, 8, 0, 1023]          ADDI 8, 0, 1023
 556  [17, 9, 7, 8]            SLTU 9, 7, 8
 557  [3, 9, 1, 577]           BR 9, 1, 577
 558  [0, 8, 0, 1054]          ADDI 8, 0, 1054
 559  [0, 4, 0, -1]            ADDI 4, 0, -1
 560  [17, 9, 8, 7]            SLTU 9, 8, 7
 561  [3, 9, 1, 577]           BR 9, 1, 577
 562  [0, 4, 0, 1048576]       ADDI 4, 0, 1048576
 563  [0, 8, 4, -1]            ADDI 8, 4, -1
 564  [9, 5, 5, 8]             AND 5, 5, 8
 565  [19, 4, 6, 0]            SNEZ 4, 6, 0
 566  [20, 5, 5, 4]            ADD 5, 5, 4
 567  [0, 4, 6, -1]            ADDI 4, 6, -1
 568  [0, 4, 4, 1]             ADDI 4, 4, 1
 569  [18, 6, 4, 0]            SEQZ 6, 4, 0
 570  [20, 8, 6, 8]            ADD 8, 6, 8
 571  [0, 6, 0, 1043]          ADDI 6, 0, 1043
 572  [8, 6, 6, 7]             SUB 6, 6, 7
 573  [20, 5, 5, 8]            ADD 5, 5, 8
 574  [2, 9, 6, 31]            SRLI 9, 6, 31
 575  [3, 9, 1, 578]           BR 9, 1, 578
 576  [15, 4, 5, 6]            SRL 4, 5, 6
 577  [5, 1]                   JREG 1
 578  [0, 6, 0, 1075]          ADDI 6, 0, 1075
 579  [8, 6, 6, 7]             SUB 6, 6, 7
 580  [12, 7, 6, -1]           XORI 7, 6, -1
 581  [16, 5, 5, 1]            SLLI 5, 5, 1
 582  [14, 5, 5, 7]            SLL 5, 5, 7
 583  [15, 4, 4, 6]            SRL 4, 4, 6
 584  [10, 4, 4, 5]            OR 4, 4, 5
 585  [5, 1]                   JREG 1
```

<a id="listing-50"></a>
### Compiled listing 50

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [25, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [25, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [26, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 6, 0, 0]             ADDI 6, 0, 0
  19  [3, 5, 0, 25]            BR 5, 0, 25
  20  [0, 5, 5, -1]            ADDI 5, 5, -1
  21  [20, 6, 6, 4]            ADD 6, 6, 4
  22  [16, 7, 4, 1]            SLLI 7, 4, 1
  23  [11, 4, 7, 4]            XOR 4, 7, 4
  24  [3, 5, 1, 20]            BR 5, 1, 20
  25  [0, 4, 6, 0]             ADDI 4, 6, 0
  26  [5, 1]                   JREG 1
```

<a id="listing-51"></a>
### Compiled listing 51

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [25, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [25, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [26, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 2, 2, -16]           ADDI 2, 2, -16
  19  [7, 0, 2, 12]            SW 0, 2, 12
  20  [3, 5, 0, 28]            BR 5, 0, 28
  21  [6, 6, 2, 12]            LW 6, 2, 12
  22  [0, 5, 5, -1]            ADDI 5, 5, -1
  23  [20, 6, 6, 4]            ADD 6, 6, 4
  24  [7, 6, 2, 12]            SW 6, 2, 12
  25  [16, 6, 4, 1]            SLLI 6, 4, 1
  26  [11, 4, 6, 4]            XOR 4, 6, 4
  27  [3, 5, 1, 21]            BR 5, 1, 21
  28  [6, 4, 2, 12]            LW 4, 2, 12
  29  [0, 2, 2, 16]            ADDI 2, 2, 16
  30  [5, 1]                   JREG 1
```

<a id="listing-52"></a>
### Compiled listing 52

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [25, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [25, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [26, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 6, 0, 1]             ADDI 6, 0, 1
  19  [3, 5, 0, 21]            BR 5, 0, 21
  20  [0, 6, 0, 100]           ADDI 6, 0, 100
  21  [0, 2, 2, -400]          ADDI 2, 2, -400
  22  [0, 7, 0, 0]             ADDI 7, 0, 0
  23  [0, 8, 2, 0]             ADDI 8, 2, 0
  24  [0, 12, 0, 99]           ADDI 12, 0, 99
  25  [4, 0, 30]               LINK 0, 30
  26  [0, 7, 7, 1]             ADDI 7, 7, 1
  27  [7, 14, 13, 0]           SW 14, 13, 0
  28  [11, 9, 7, 6]            XOR 9, 7, 6
  29  [3, 9, 0, 44]            BR 9, 0, 44
  30  [16, 13, 7, 2]           SLLI 13, 7, 2
  31  [20, 13, 8, 13]          ADD 13, 8, 13
  32  [7, 7, 13, 0]            SW 7, 13, 0
  33  [6, 14, 13, 0]           LW 14, 13, 0
  34  [0, 15, 0, 0]            ADDI 15, 0, 0
  35  [0, 16, 15, 0]           ADDI 16, 15, 0
  36  [20, 14, 14, 4]          ADD 14, 14, 4
  37  [16, 15, 4, 1]           SLLI 15, 4, 1
  38  [11, 4, 15, 4]           XOR 4, 15, 4
  39  [3, 5, 1, 26]            BR 5, 1, 26
  40  [0, 15, 16, 1]           ADDI 15, 16, 1
  41  [17, 9, 16, 12]          SLTU 9, 16, 12
  42  [3, 9, 1, 35]            BR 9, 1, 35
  43  [4, 0, 26]               LINK 0, 26
  44  [0, 4, 0, 0]             ADDI 4, 0, 0
  45  [16, 6, 6, 2]            SLLI 6, 6, 2
  46  [0, 5, 2, 0]             ADDI 5, 2, 0
  47  [20, 6, 5, 6]            ADD 6, 5, 6
  48  [0, 7, 0, 1]             ADDI 7, 0, 1
  49  [6, 8, 5, 0]             LW 8, 5, 0
  50  [21, 8, 8, 7]            MUL 8, 8, 7
  51  [20, 4, 8, 4]            ADD 4, 8, 4
  52  [0, 5, 5, 4]             ADDI 5, 5, 4
  53  [0, 7, 7, 1]             ADDI 7, 7, 1
  54  [11, 9, 5, 6]            XOR 9, 5, 6
  55  [3, 9, 1, 49]            BR 9, 1, 49
  56  [0, 2, 2, 400]           ADDI 2, 2, 400
  57  [5, 1]                   JREG 1
```

<a id="listing-53"></a>
### Compiled listing 53

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [25, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [25, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [26, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 2, 2, -32]           ADDI 2, 2, -32
  19  [7, 4, 2, 0]             SW 4, 2, 0
  20  [0, 6, 4, 1]             ADDI 6, 4, 1
  21  [7, 6, 2, 4]             SW 6, 2, 4
  22  [0, 6, 4, 2]             ADDI 6, 4, 2
  23  [7, 6, 2, 8]             SW 6, 2, 8
  24  [0, 6, 4, 3]             ADDI 6, 4, 3
  25  [7, 6, 2, 12]            SW 6, 2, 12
  26  [0, 6, 4, 4]             ADDI 6, 4, 4
  27  [7, 6, 2, 16]            SW 6, 2, 16
  28  [0, 6, 4, 5]             ADDI 6, 4, 5
  29  [7, 6, 2, 20]            SW 6, 2, 20
  30  [0, 6, 4, 6]             ADDI 6, 4, 6
  31  [7, 6, 2, 24]            SW 6, 2, 24
  32  [0, 6, 4, 7]             ADDI 6, 4, 7
  33  [7, 6, 2, 28]            SW 6, 2, 28
  34  [6, 16, 2, 0]            LW 16, 2, 0
  35  [6, 15, 2, 4]            LW 15, 2, 4
  36  [6, 14, 2, 8]            LW 14, 2, 8
  37  [6, 13, 2, 12]           LW 13, 2, 12
  38  [6, 12, 2, 16]           LW 12, 2, 16
  39  [6, 8, 2, 20]            LW 8, 2, 20
  40  [6, 7, 2, 24]            LW 7, 2, 24
  41  [6, 6, 2, 28]            LW 6, 2, 28
  42  [3, 5, 0, 55]            BR 5, 0, 55
  43  [20, 16, 16, 4]          ADD 16, 16, 4
  44  [20, 15, 15, 4]          ADD 15, 15, 4
  45  [20, 14, 14, 4]          ADD 14, 14, 4
  46  [20, 13, 13, 4]          ADD 13, 13, 4
  47  [20, 12, 12, 4]          ADD 12, 12, 4
  48  [20, 8, 8, 4]            ADD 8, 8, 4
  49  [20, 7, 7, 4]            ADD 7, 7, 4
  50  [20, 6, 6, 4]            ADD 6, 6, 4
  51  [16, 17, 4, 1]           SLLI 17, 4, 1
  52  [0, 5, 5, -1]            ADDI 5, 5, -1
  53  [11, 4, 17, 4]           XOR 4, 17, 4
  54  [3, 5, 1, 43]            BR 5, 1, 43
  55  [0, 4, 0, 0]             ADDI 4, 0, 0
  56  [7, 16, 2, 0]            SW 16, 2, 0
  57  [7, 15, 2, 4]            SW 15, 2, 4
  58  [7, 14, 2, 8]            SW 14, 2, 8
  59  [7, 13, 2, 12]           SW 13, 2, 12
  60  [7, 12, 2, 16]           SW 12, 2, 16
  61  [7, 8, 2, 20]            SW 8, 2, 20
  62  [7, 7, 2, 24]            SW 7, 2, 24
  63  [7, 6, 2, 28]            SW 6, 2, 28
  64  [0, 5, 0, 1]             ADDI 5, 0, 1
  65  [0, 6, 2, 0]             ADDI 6, 2, 0
  66  [0, 7, 0, 9]             ADDI 7, 0, 9
  67  [6, 8, 6, 0]             LW 8, 6, 0
  68  [21, 8, 8, 5]            MUL 8, 8, 5
  69  [20, 4, 8, 4]            ADD 4, 8, 4
  70  [0, 5, 5, 1]             ADDI 5, 5, 1
  71  [0, 6, 6, 4]             ADDI 6, 6, 4
  72  [11, 9, 5, 7]            XOR 9, 5, 7
  73  [3, 9, 1, 67]            BR 9, 1, 67
  74  [0, 2, 2, 32]            ADDI 2, 2, 32
  75  [5, 1]                   JREG 1
```

<a id="listing-54"></a>
### Compiled listing 54

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [25, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [25, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [26, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [9, 4, 5, 4]             AND 4, 5, 4
  19  [5, 1]                   JREG 1
```

<a id="listing-55"></a>
### Compiled listing 55

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [25, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [25, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [26, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [10, 4, 5, 4]            OR 4, 5, 4
  19  [5, 1]                   JREG 1
```

<a id="listing-56"></a>
### Compiled listing 56

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [25, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [25, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [26, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [11, 4, 5, 4]            XOR 4, 5, 4
  19  [5, 1]                   JREG 1
```

<a id="listing-57"></a>
### Compiled listing 57

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [25, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [25, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [26, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 2, 2, -16]           ADDI 2, 2, -16
  19  [7, 0, 2, 12]            SW 0, 2, 12
  20  [3, 5, 0, 26]            BR 5, 0, 26
  21  [0, 5, 5, -1]            ADDI 5, 5, -1
  22  [27, 4, 2, 12]           ADDM 4, 2, 12
  23  [16, 6, 4, 1]            SLLI 6, 4, 1
  24  [11, 4, 6, 4]            XOR 4, 6, 4
  25  [3, 5, 1, 21]            BR 5, 1, 21
  26  [6, 4, 2, 12]            LW 4, 2, 12
  27  [0, 2, 2, 16]            ADDI 2, 2, 16
  28  [5, 1]                   JREG 1
```

<a id="listing-58"></a>
### Compiled listing 58

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [25, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [25, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [26, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 6, 0, 1]             ADDI 6, 0, 1
  19  [3, 5, 0, 21]            BR 5, 0, 21
  20  [0, 6, 0, 100]           ADDI 6, 0, 100
  21  [0, 2, 2, -400]          ADDI 2, 2, -400
  22  [0, 7, 0, 0]             ADDI 7, 0, 0
  23  [0, 8, 2, 0]             ADDI 8, 2, 0
  24  [0, 12, 0, 99]           ADDI 12, 0, 99
  25  [4, 0, 29]               LINK 0, 29
  26  [0, 7, 7, 1]             ADDI 7, 7, 1
  27  [11, 9, 7, 6]            XOR 9, 7, 6
  28  [3, 9, 0, 42]            BR 9, 0, 42
  29  [0, 14, 0, 0]            ADDI 14, 0, 0
  30  [16, 13, 7, 2]           SLLI 13, 7, 2
  31  [20, 13, 8, 13]          ADD 13, 8, 13
  32  [7, 7, 13, 0]            SW 7, 13, 0
  33  [27, 4, 13, 0]           ADDM 4, 13, 0
  34  [0, 15, 14, 0]           ADDI 15, 14, 0
  35  [16, 14, 4, 1]           SLLI 14, 4, 1
  36  [11, 4, 14, 4]           XOR 4, 14, 4
  37  [3, 5, 1, 26]            BR 5, 1, 26
  38  [0, 14, 15, 1]           ADDI 14, 15, 1
  39  [17, 9, 15, 12]          SLTU 9, 15, 12
  40  [3, 9, 1, 33]            BR 9, 1, 33
  41  [4, 0, 26]               LINK 0, 26
  42  [0, 4, 0, 0]             ADDI 4, 0, 0
  43  [16, 6, 6, 2]            SLLI 6, 6, 2
  44  [0, 5, 2, 0]             ADDI 5, 2, 0
  45  [20, 6, 5, 6]            ADD 6, 5, 6
  46  [0, 7, 0, 1]             ADDI 7, 0, 1
  47  [6, 8, 5, 0]             LW 8, 5, 0
  48  [21, 8, 8, 7]            MUL 8, 8, 7
  49  [20, 4, 8, 4]            ADD 4, 8, 4
  50  [0, 5, 5, 4]             ADDI 5, 5, 4
  51  [0, 7, 7, 1]             ADDI 7, 7, 1
  52  [11, 9, 5, 6]            XOR 9, 5, 6
  53  [3, 9, 1, 47]            BR 9, 1, 47
  54  [0, 2, 2, 400]           ADDI 2, 2, 400
  55  [5, 1]                   JREG 1
```

<a id="listing-59"></a>
### Compiled listing 59

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [25, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [25, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [26, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 2, 2, -32]           ADDI 2, 2, -32
  19  [7, 4, 2, 0]             SW 4, 2, 0
  20  [0, 6, 4, 1]             ADDI 6, 4, 1
  21  [7, 6, 2, 4]             SW 6, 2, 4
  22  [0, 6, 4, 2]             ADDI 6, 4, 2
  23  [7, 6, 2, 8]             SW 6, 2, 8
  24  [0, 6, 4, 3]             ADDI 6, 4, 3
  25  [7, 6, 2, 12]            SW 6, 2, 12
  26  [0, 6, 4, 4]             ADDI 6, 4, 4
  27  [7, 6, 2, 16]            SW 6, 2, 16
  28  [0, 6, 4, 5]             ADDI 6, 4, 5
  29  [7, 6, 2, 20]            SW 6, 2, 20
  30  [0, 6, 4, 6]             ADDI 6, 4, 6
  31  [7, 6, 2, 24]            SW 6, 2, 24
  32  [0, 6, 4, 7]             ADDI 6, 4, 7
  33  [7, 6, 2, 28]            SW 6, 2, 28
  34  [3, 5, 0, 55]            BR 5, 0, 55
  35  [0, 6, 2, 4]             ADDI 6, 2, 4
  36  [0, 7, 2, 8]             ADDI 7, 2, 8
  37  [0, 8, 2, 12]            ADDI 8, 2, 12
  38  [0, 12, 2, 16]           ADDI 12, 2, 16
  39  [0, 13, 2, 20]           ADDI 13, 2, 20
  40  [0, 14, 2, 24]           ADDI 14, 2, 24
  41  [0, 15, 2, 28]           ADDI 15, 2, 28
  42  [0, 16, 2, 0]            ADDI 16, 2, 0
  43  [27, 4, 16, 0]           ADDM 4, 16, 0
  44  [27, 4, 6, 0]            ADDM 4, 6, 0
  45  [27, 4, 7, 0]            ADDM 4, 7, 0
  46  [27, 4, 8, 0]            ADDM 4, 8, 0
  47  [27, 4, 12, 0]           ADDM 4, 12, 0
  48  [27, 4, 13, 0]           ADDM 4, 13, 0
  49  [27, 4, 14, 0]           ADDM 4, 14, 0
  50  [27, 4, 15, 0]           ADDM 4, 15, 0
  51  [16, 17, 4, 1]           SLLI 17, 4, 1
  52  [0, 5, 5, -1]            ADDI 5, 5, -1
  53  [11, 4, 17, 4]           XOR 4, 17, 4
  54  [3, 5, 1, 43]            BR 5, 1, 43
  55  [0, 4, 0, 0]             ADDI 4, 0, 0
  56  [0, 5, 0, 1]             ADDI 5, 0, 1
  57  [0, 6, 2, 0]             ADDI 6, 2, 0
  58  [0, 7, 0, 9]             ADDI 7, 0, 9
  59  [6, 8, 6, 0]             LW 8, 6, 0
  60  [21, 8, 8, 5]            MUL 8, 8, 5
  61  [20, 4, 8, 4]            ADD 4, 8, 4
  62  [0, 5, 5, 1]             ADDI 5, 5, 1
  63  [0, 6, 6, 4]             ADDI 6, 6, 4
  64  [11, 9, 5, 7]            XOR 9, 5, 7
  65  [3, 9, 1, 59]            BR 9, 1, 59
  66  [0, 2, 2, 32]            ADDI 2, 2, 32
  67  [5, 1]                   JREG 1
```

<a id="listing-60"></a>
### Compiled listing 60

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [25, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [25, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [26, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 6, 0, 1]             ADDI 6, 0, 1
  19  [3, 5, 0, 21]            BR 5, 0, 21
  20  [0, 6, 0, 100]           ADDI 6, 0, 100
  21  [0, 2, 2, -400]          ADDI 2, 2, -400
  22  [0, 7, 0, 0]             ADDI 7, 0, 0
  23  [0, 8, 2, 0]             ADDI 8, 2, 0
  24  [0, 12, 0, 99]           ADDI 12, 0, 99
  25  [4, 0, 29]               LINK 0, 29
  26  [0, 7, 7, 1]             ADDI 7, 7, 1
  27  [11, 9, 7, 6]            XOR 9, 7, 6
  28  [3, 9, 0, 43]            BR 9, 0, 43
  29  [16, 13, 7, 2]           SLLI 13, 7, 2
  30  [20, 13, 8, 13]          ADD 13, 8, 13
  31  [7, 7, 13, 0]            SW 7, 13, 0
  32  [27, 0, 13]              MBIND 0, 13
  33  [0, 13, 0, 0]            ADDI 13, 0, 0
  34  [30, 0, 4]               MADD 0, 4
  35  [0, 14, 13, 0]           ADDI 14, 13, 0
  36  [16, 13, 4, 1]           SLLI 13, 4, 1
  37  [11, 4, 13, 4]           XOR 4, 13, 4
  38  [3, 5, 1, 26]            BR 5, 1, 26
  39  [0, 13, 14, 1]           ADDI 13, 14, 1
  40  [17, 9, 14, 12]          SLTU 9, 14, 12
  41  [3, 9, 1, 34]            BR 9, 1, 34
  42  [4, 0, 26]               LINK 0, 26
  43  [0, 4, 0, 0]             ADDI 4, 0, 0
  44  [16, 6, 6, 2]            SLLI 6, 6, 2
  45  [0, 5, 2, 0]             ADDI 5, 2, 0
  46  [20, 6, 5, 6]            ADD 6, 5, 6
  47  [0, 7, 0, 1]             ADDI 7, 0, 1
  48  [6, 8, 5, 0]             LW 8, 5, 0
  49  [21, 8, 8, 7]            MUL 8, 8, 7
  50  [20, 4, 8, 4]            ADD 4, 8, 4
  51  [0, 5, 5, 4]             ADDI 5, 5, 4
  52  [0, 7, 7, 1]             ADDI 7, 7, 1
  53  [11, 9, 5, 6]            XOR 9, 5, 6
  54  [3, 9, 1, 48]            BR 9, 1, 48
  55  [0, 2, 2, 400]           ADDI 2, 2, 400
  56  [5, 1]                   JREG 1
```

<a id="listing-61"></a>
### Compiled listing 61

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [25, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [25, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [26, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 2, 2, -32]           ADDI 2, 2, -32
  19  [7, 4, 2, 0]             SW 4, 2, 0
  20  [0, 6, 4, 1]             ADDI 6, 4, 1
  21  [0, 7, 2, 4]             ADDI 7, 2, 4
  22  [7, 6, 2, 4]             SW 6, 2, 4
  23  [0, 6, 4, 2]             ADDI 6, 4, 2
  24  [0, 8, 2, 8]             ADDI 8, 2, 8
  25  [7, 6, 2, 8]             SW 6, 2, 8
  26  [0, 6, 4, 3]             ADDI 6, 4, 3
  27  [0, 12, 2, 12]           ADDI 12, 2, 12
  28  [7, 6, 2, 12]            SW 6, 2, 12
  29  [0, 6, 4, 4]             ADDI 6, 4, 4
  30  [0, 13, 2, 16]           ADDI 13, 2, 16
  31  [7, 6, 2, 16]            SW 6, 2, 16
  32  [0, 6, 4, 5]             ADDI 6, 4, 5
  33  [0, 14, 2, 20]           ADDI 14, 2, 20
  34  [7, 6, 2, 20]            SW 6, 2, 20
  35  [0, 6, 4, 6]             ADDI 6, 4, 6
  36  [0, 15, 2, 24]           ADDI 15, 2, 24
  37  [7, 6, 2, 24]            SW 6, 2, 24
  38  [0, 6, 4, 7]             ADDI 6, 4, 7
  39  [0, 16, 2, 28]           ADDI 16, 2, 28
  40  [7, 6, 2, 28]            SW 6, 2, 28
  41  [0, 6, 2, 0]             ADDI 6, 2, 0
  42  [27, 0, 6]               MBIND 0, 6
  43  [27, 1, 7]               MBIND 1, 7
  44  [27, 2, 8]               MBIND 2, 8
  45  [27, 3, 12]              MBIND 3, 12
  46  [27, 4, 13]              MBIND 4, 13
  47  [27, 5, 14]              MBIND 5, 14
  48  [27, 6, 15]              MBIND 6, 15
  49  [27, 7, 16]              MBIND 7, 16
  50  [3, 5, 0, 63]            BR 5, 0, 63
  51  [30, 0, 4]               MADD 0, 4
  52  [30, 1, 4]               MADD 1, 4
  53  [30, 2, 4]               MADD 2, 4
  54  [30, 3, 4]               MADD 3, 4
  55  [30, 4, 4]               MADD 4, 4
  56  [30, 5, 4]               MADD 5, 4
  57  [30, 6, 4]               MADD 6, 4
  58  [30, 7, 4]               MADD 7, 4
  59  [16, 7, 4, 1]            SLLI 7, 4, 1
  60  [0, 5, 5, -1]            ADDI 5, 5, -1
  61  [11, 4, 7, 4]            XOR 4, 7, 4
  62  [3, 5, 1, 51]            BR 5, 1, 51
  63  [0, 4, 0, 0]             ADDI 4, 0, 0
  64  [0, 5, 0, 1]             ADDI 5, 0, 1
  65  [0, 7, 0, 9]             ADDI 7, 0, 9
  66  [6, 8, 6, 0]             LW 8, 6, 0
  67  [21, 8, 8, 5]            MUL 8, 8, 5
  68  [20, 4, 8, 4]            ADD 4, 8, 4
  69  [0, 5, 5, 1]             ADDI 5, 5, 1
  70  [0, 6, 6, 4]             ADDI 6, 6, 4
  71  [11, 9, 5, 7]            XOR 9, 5, 7
  72  [3, 9, 1, 66]            BR 9, 1, 66
  73  [0, 2, 2, 32]            ADDI 2, 2, 32
  74  [5, 1]                   JREG 1
```

<a id="listing-62"></a>
### Compiled listing 62

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [25, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [25, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [26, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 6, 0, 1]             ADDI 6, 0, 1
  19  [3, 5, 0, 21]            BR 5, 0, 21
  20  [0, 6, 0, 100]           ADDI 6, 0, 100
  21  [0, 2, 2, -400]          ADDI 2, 2, -400
  22  [0, 7, 0, 0]             ADDI 7, 0, 0
  23  [0, 8, 2, 0]             ADDI 8, 2, 0
  24  [0, 12, 0, 99]           ADDI 12, 0, 99
  25  [4, 0, 30]               LINK 0, 30
  26  [31, 0]                  MFLUSH 0
  27  [0, 7, 7, 1]             ADDI 7, 7, 1
  28  [11, 9, 7, 6]            XOR 9, 7, 6
  29  [3, 9, 0, 44]            BR 9, 0, 44
  30  [16, 13, 7, 2]           SLLI 13, 7, 2
  31  [20, 13, 8, 13]          ADD 13, 8, 13
  32  [7, 7, 13, 0]            SW 7, 13, 0
  33  [27, 0, 13]              MBIND 0, 13
  34  [0, 13, 0, 0]            ADDI 13, 0, 0
  35  [30, 0, 4]               MADD 0, 4
  36  [0, 14, 13, 0]           ADDI 14, 13, 0
  37  [16, 13, 4, 1]           SLLI 13, 4, 1
  38  [11, 4, 13, 4]           XOR 4, 13, 4
  39  [3, 5, 1, 26]            BR 5, 1, 26
  40  [0, 13, 14, 1]           ADDI 13, 14, 1
  41  [17, 9, 14, 12]          SLTU 9, 14, 12
  42  [3, 9, 1, 35]            BR 9, 1, 35
  43  [4, 0, 26]               LINK 0, 26
  44  [0, 4, 0, 0]             ADDI 4, 0, 0
  45  [16, 6, 6, 2]            SLLI 6, 6, 2
  46  [0, 5, 2, 0]             ADDI 5, 2, 0
  47  [20, 6, 5, 6]            ADD 6, 5, 6
  48  [0, 7, 0, 1]             ADDI 7, 0, 1
  49  [6, 8, 5, 0]             LW 8, 5, 0
  50  [21, 8, 8, 7]            MUL 8, 8, 7
  51  [20, 4, 8, 4]            ADD 4, 8, 4
  52  [0, 5, 5, 4]             ADDI 5, 5, 4
  53  [0, 7, 7, 1]             ADDI 7, 7, 1
  54  [11, 9, 5, 6]            XOR 9, 5, 6
  55  [3, 9, 1, 49]            BR 9, 1, 49
  56  [0, 2, 2, 400]           ADDI 2, 2, 400
  57  [5, 1]                   JREG 1
```

<a id="listing-63"></a>
### Compiled listing 63

Address | encoded fields | decoded instruction and operands

```text
   0  [0, 2, 2, -16]           ADDI 2, 2, -16
   1  [7, 1, 2, 12]            SW 1, 2, 12
   2  [7, 3, 2, 8]             SW 3, 2, 8
   3  [0, 4, 0, 0]             ADDI 4, 0, 0
   4  [25, 4, 4]               IN 4, 4
   5  [0, 3, 4, 0]             ADDI 3, 4, 0
   6  [0, 4, 0, 1]             ADDI 4, 0, 1
   7  [25, 4, 4]               IN 4, 4
   8  [0, 5, 4, 0]             ADDI 5, 4, 0
   9  [0, 4, 3, 0]             ADDI 4, 3, 0
  10  [4, 1, 18]               LINK 1, 18
  11  [0, 5, 4, 0]             ADDI 5, 4, 0
  12  [0, 4, 0, 2]             ADDI 4, 0, 2
  13  [26, 5, 4]               OUT 5, 4
  14  [6, 1, 2, 12]            LW 1, 2, 12
  15  [6, 3, 2, 8]             LW 3, 2, 8
  16  [0, 2, 2, 16]            ADDI 2, 2, 16
  17  [5, 1]                   JREG 1
  18  [0, 2, 2, -32]           ADDI 2, 2, -32
  19  [7, 4, 2, 0]             SW 4, 2, 0
  20  [0, 6, 4, 1]             ADDI 6, 4, 1
  21  [0, 7, 2, 4]             ADDI 7, 2, 4
  22  [7, 6, 2, 4]             SW 6, 2, 4
  23  [0, 6, 4, 2]             ADDI 6, 4, 2
  24  [0, 8, 2, 8]             ADDI 8, 2, 8
  25  [7, 6, 2, 8]             SW 6, 2, 8
  26  [0, 6, 4, 3]             ADDI 6, 4, 3
  27  [0, 12, 2, 12]           ADDI 12, 2, 12
  28  [7, 6, 2, 12]            SW 6, 2, 12
  29  [0, 6, 4, 4]             ADDI 6, 4, 4
  30  [0, 13, 2, 16]           ADDI 13, 2, 16
  31  [7, 6, 2, 16]            SW 6, 2, 16
  32  [0, 6, 4, 5]             ADDI 6, 4, 5
  33  [0, 14, 2, 20]           ADDI 14, 2, 20
  34  [7, 6, 2, 20]            SW 6, 2, 20
  35  [0, 6, 4, 6]             ADDI 6, 4, 6
  36  [0, 15, 2, 24]           ADDI 15, 2, 24
  37  [7, 6, 2, 24]            SW 6, 2, 24
  38  [0, 6, 4, 7]             ADDI 6, 4, 7
  39  [0, 16, 2, 28]           ADDI 16, 2, 28
  40  [7, 6, 2, 28]            SW 6, 2, 28
  41  [0, 6, 2, 0]             ADDI 6, 2, 0
  42  [27, 0, 6]               MBIND 0, 6
  43  [27, 1, 7]               MBIND 1, 7
  44  [27, 2, 8]               MBIND 2, 8
  45  [27, 3, 12]              MBIND 3, 12
  46  [27, 4, 13]              MBIND 4, 13
  47  [27, 5, 14]              MBIND 5, 14
  48  [27, 6, 15]              MBIND 6, 15
  49  [27, 7, 16]              MBIND 7, 16
  50  [3, 5, 0, 63]            BR 5, 0, 63
  51  [30, 0, 4]               MADD 0, 4
  52  [30, 1, 4]               MADD 1, 4
  53  [30, 2, 4]               MADD 2, 4
  54  [30, 3, 4]               MADD 3, 4
  55  [30, 4, 4]               MADD 4, 4
  56  [30, 5, 4]               MADD 5, 4
  57  [30, 6, 4]               MADD 6, 4
  58  [30, 7, 4]               MADD 7, 4
  59  [16, 7, 4, 1]            SLLI 7, 4, 1
  60  [0, 5, 5, -1]            ADDI 5, 5, -1
  61  [11, 4, 7, 4]            XOR 4, 7, 4
  62  [3, 5, 1, 51]            BR 5, 1, 51
  63  [31, 0]                  MFLUSH 0
  64  [31, 1]                  MFLUSH 1
  65  [31, 2]                  MFLUSH 2
  66  [31, 3]                  MFLUSH 3
  67  [31, 4]                  MFLUSH 4
  68  [31, 5]                  MFLUSH 5
  69  [31, 6]                  MFLUSH 6
  70  [31, 7]                  MFLUSH 7
  71  [0, 4, 0, 0]             ADDI 4, 0, 0
  72  [0, 5, 0, 1]             ADDI 5, 0, 1
  73  [0, 7, 0, 9]             ADDI 7, 0, 9
  74  [6, 8, 6, 0]             LW 8, 6, 0
  75  [21, 8, 8, 5]            MUL 8, 8, 5
  76  [20, 4, 8, 4]            ADD 4, 8, 4
  77  [0, 5, 5, 1]             ADDI 5, 5, 1
  78  [0, 6, 6, 4]             ADDI 6, 6, 4
  79  [11, 9, 5, 7]            XOR 9, 5, 7
  80  [3, 9, 1, 74]            BR 9, 1, 74
  81  [0, 2, 2, 32]            ADDI 2, 2, 32
  82  [5, 1]                   JREG 1
```
