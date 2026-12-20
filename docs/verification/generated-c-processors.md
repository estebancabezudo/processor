# Generated processors running C

Experiment at revision `00e6cb0` with Clang 19.1.7. All 16 generated machines use 32-bit words. Ten compiled the [same C program](../../examples/power.c) and passed all six [configured cases](../../c-search.json). The program reads two words from a peripheral, computes a power modulo 2³² and writes one result.

## Qualified processors

Select a processor to see its opcode map, entry address, full program and execution counts. ISA size counts available operations. Program words count instructions stored once. Executed instructions include every loop iteration, call and I/O operation across the six runs. Tied machines share a rank.

| Rank | Processor and listing | Writable registers | ISA size | Program words | Executed instructions |
|---:|---|---:|---:|---:|---:|
| 1 | [w32-r11-mmio-ADD-MUL](#w32-r11-mmio-add-mul) | 11 | 10 | 28 | 244 |
| 1 | [w32-r11-mmio-MUL](#w32-r11-mmio-mul) | 11 | 9 | 28 | 244 |
| 1 | [w32-r8-mmio-ADD-MUL](#w32-r8-mmio-add-mul) | 8 | 10 | 28 | 244 |
| 1 | [w32-r8-mmio-MUL](#w32-r8-mmio-mul) | 8 | 9 | 28 | 244 |
| 5 | [w32-r11-ports-ADD-MUL](#w32-r11-ports-add-mul) | 11 | 12 | 34 | 280 |
| 5 | [w32-r11-ports-MUL](#w32-r11-ports-mul) | 11 | 11 | 34 | 280 |
| 5 | [w32-r8-ports-ADD-MUL](#w32-r8-ports-add-mul) | 8 | 12 | 34 | 280 |
| 5 | [w32-r8-ports-MUL](#w32-r8-ports-mul) | 8 | 11 | 34 | 280 |
| 9 | [w32-r11-mmio-ADD](#w32-r11-mmio-add) | 11 | 9 | 46 | 1374 |
| 10 | [w32-r11-ports-ADD](#w32-r11-ports-add) | 11 | 11 | 52 | 1410 |

## Rejected processors

All six stopped at compilation of the multiplication. No executable was emitted. The current shift-and-add lowering needs ADD and three scratch registers beyond the eight allocated by the ABI.

| Processor | Writable registers | ISA size | Compiler limitation |
|---|---:|---:|---|
| `w32-r8-mmio-base` | 8 | 8 | No native MUL or register-to-register ADD. |
| `w32-r8-ports-base` | 8 | 10 | No native MUL or register-to-register ADD. |
| `w32-r11-mmio-base` | 11 | 8 | No native MUL or register-to-register ADD. |
| `w32-r11-ports-base` | 11 | 10 | No native MUL or register-to-register ADD. |
| `w32-r8-mmio-ADD` | 8 | 9 | ADD available, insufficient scratch registers for this lowering. |
| `w32-r8-ports-ADD` | 8 | 11 | ADD available, insufficient scratch registers for this lowering. |

## Reading the listings

The first integer in each encoded word indexes that processor’s opcode map. In assembly, ADD and MUL take destination and two source registers. ADDI, ANDI and SRLI use an immediate for addition, masking and logical right shift. BR takes a register, a zero/nonzero selector (0/1) and an absolute target PC. LINK saves the next PC in its first operand and jumps to its second. JREG jumps to a register. LW and SW load or store one word at a base register plus a byte offset. IN reads a port into a destination register. OUT writes its first register to the port numbered by its second. Program addresses count logical words. The experiment measures neither clock time nor transistor count.

### w32-r11-mmio-ADD-MUL

32-bit registers R1–R11 are writable. R0 reads as zero. I/O uses memory-mapped registers. Execution starts at PC 16.

Opcode map: `0 ADDI`, `1 ANDI`, `2 SRLI`, `3 BR`, `4 LINK`, `5 JREG`, `6 LW`, `7 SW`, `8 ADD`, `9 MUL`.

| Base | Exponent | Device output | Executed instructions |
|---:|---:|---:|---:|
| 3 | 5 | 243 | 40 |
| 2 | 10 | 1024 | 49 |
| 7 | 0 | 1 | 15 |
| 0 | 5 | 0 | 40 |
| 2 | 32 | 0 | 69 |
| 4294967295 | 3 | 4294967295 | 31 |

```text
PC   Encoded word         Assembly
 0   [3, 5, 0, 14]        BR R5, 0, 14
 1   [0, 6, 4, 0]         ADDI R6, R4, 0
 2   [0, 4, 0, 1]         ADDI R4, R0, 1
 3   [4, 0, 8]            LINK R0, 8
 4   [9, 4, 7, 4]         MUL R4, R7, R4
 5   [2, 5, 5, 1]         SRLI R5, R5, 1
 6   [9, 6, 6, 6]         MUL R6, R6, R6
 7   [3, 5, 0, 13]        BR R5, 0, 13
 8   [1, 8, 5, 1]         ANDI R8, R5, 1
 9   [0, 7, 6, 0]         ADDI R7, R6, 0
10   [3, 8, 1, 4]         BR R8, 1, 4
11   [0, 7, 0, 1]         ADDI R7, R0, 1
12   [4, 0, 4]            LINK R0, 4
13   [5, 1]               JREG R1
14   [0, 4, 0, 1]         ADDI R4, R0, 1
15   [5, 1]               JREG R1
16   [0, 2, 2, -16]       ADDI R2, R2, -16
17   [7, 1, 2, 12]        SW R1, R2, 12
18   [7, 3, 2, 8]         SW R3, R2, 8
19   [0, 3, 4, 0]         ADDI R3, R4, 0
20   [6, 4, 4, 0]         LW R4, R4, 0
21   [6, 5, 3, 4]         LW R5, R3, 4
22   [4, 1, 0]            LINK R1, 0
23   [7, 4, 3, 8]         SW R4, R3, 8
24   [6, 1, 2, 12]        LW R1, R2, 12
25   [6, 3, 2, 8]         LW R3, R2, 8
26   [0, 2, 2, 16]        ADDI R2, R2, 16
27   [5, 1]               JREG R1
```

### w32-r11-mmio-MUL

32-bit registers R1–R11 are writable. R0 reads as zero. I/O uses memory-mapped registers. Execution starts at PC 16.

Opcode map: `0 ADDI`, `1 ANDI`, `2 SRLI`, `3 BR`, `4 LINK`, `5 JREG`, `6 LW`, `7 SW`, `8 MUL`.

| Base | Exponent | Device output | Executed instructions |
|---:|---:|---:|---:|
| 3 | 5 | 243 | 40 |
| 2 | 10 | 1024 | 49 |
| 7 | 0 | 1 | 15 |
| 0 | 5 | 0 | 40 |
| 2 | 32 | 0 | 69 |
| 4294967295 | 3 | 4294967295 | 31 |

```text
PC   Encoded word         Assembly
 0   [3, 5, 0, 14]        BR R5, 0, 14
 1   [0, 6, 4, 0]         ADDI R6, R4, 0
 2   [0, 4, 0, 1]         ADDI R4, R0, 1
 3   [4, 0, 8]            LINK R0, 8
 4   [8, 4, 7, 4]         MUL R4, R7, R4
 5   [2, 5, 5, 1]         SRLI R5, R5, 1
 6   [8, 6, 6, 6]         MUL R6, R6, R6
 7   [3, 5, 0, 13]        BR R5, 0, 13
 8   [1, 8, 5, 1]         ANDI R8, R5, 1
 9   [0, 7, 6, 0]         ADDI R7, R6, 0
10   [3, 8, 1, 4]         BR R8, 1, 4
11   [0, 7, 0, 1]         ADDI R7, R0, 1
12   [4, 0, 4]            LINK R0, 4
13   [5, 1]               JREG R1
14   [0, 4, 0, 1]         ADDI R4, R0, 1
15   [5, 1]               JREG R1
16   [0, 2, 2, -16]       ADDI R2, R2, -16
17   [7, 1, 2, 12]        SW R1, R2, 12
18   [7, 3, 2, 8]         SW R3, R2, 8
19   [0, 3, 4, 0]         ADDI R3, R4, 0
20   [6, 4, 4, 0]         LW R4, R4, 0
21   [6, 5, 3, 4]         LW R5, R3, 4
22   [4, 1, 0]            LINK R1, 0
23   [7, 4, 3, 8]         SW R4, R3, 8
24   [6, 1, 2, 12]        LW R1, R2, 12
25   [6, 3, 2, 8]         LW R3, R2, 8
26   [0, 2, 2, 16]        ADDI R2, R2, 16
27   [5, 1]               JREG R1
```

### w32-r8-mmio-ADD-MUL

32-bit registers R1–R8 are writable. R0 reads as zero. I/O uses memory-mapped registers. Execution starts at PC 16.

Opcode map: `0 ADDI`, `1 ANDI`, `2 SRLI`, `3 BR`, `4 LINK`, `5 JREG`, `6 LW`, `7 SW`, `8 ADD`, `9 MUL`.

| Base | Exponent | Device output | Executed instructions |
|---:|---:|---:|---:|
| 3 | 5 | 243 | 40 |
| 2 | 10 | 1024 | 49 |
| 7 | 0 | 1 | 15 |
| 0 | 5 | 0 | 40 |
| 2 | 32 | 0 | 69 |
| 4294967295 | 3 | 4294967295 | 31 |

```text
PC   Encoded word         Assembly
 0   [3, 5, 0, 14]        BR R5, 0, 14
 1   [0, 6, 4, 0]         ADDI R6, R4, 0
 2   [0, 4, 0, 1]         ADDI R4, R0, 1
 3   [4, 0, 8]            LINK R0, 8
 4   [9, 4, 7, 4]         MUL R4, R7, R4
 5   [2, 5, 5, 1]         SRLI R5, R5, 1
 6   [9, 6, 6, 6]         MUL R6, R6, R6
 7   [3, 5, 0, 13]        BR R5, 0, 13
 8   [1, 8, 5, 1]         ANDI R8, R5, 1
 9   [0, 7, 6, 0]         ADDI R7, R6, 0
10   [3, 8, 1, 4]         BR R8, 1, 4
11   [0, 7, 0, 1]         ADDI R7, R0, 1
12   [4, 0, 4]            LINK R0, 4
13   [5, 1]               JREG R1
14   [0, 4, 0, 1]         ADDI R4, R0, 1
15   [5, 1]               JREG R1
16   [0, 2, 2, -16]       ADDI R2, R2, -16
17   [7, 1, 2, 12]        SW R1, R2, 12
18   [7, 3, 2, 8]         SW R3, R2, 8
19   [0, 3, 4, 0]         ADDI R3, R4, 0
20   [6, 4, 4, 0]         LW R4, R4, 0
21   [6, 5, 3, 4]         LW R5, R3, 4
22   [4, 1, 0]            LINK R1, 0
23   [7, 4, 3, 8]         SW R4, R3, 8
24   [6, 1, 2, 12]        LW R1, R2, 12
25   [6, 3, 2, 8]         LW R3, R2, 8
26   [0, 2, 2, 16]        ADDI R2, R2, 16
27   [5, 1]               JREG R1
```

### w32-r8-mmio-MUL

32-bit registers R1–R8 are writable. R0 reads as zero. I/O uses memory-mapped registers. Execution starts at PC 16.

Opcode map: `0 ADDI`, `1 ANDI`, `2 SRLI`, `3 BR`, `4 LINK`, `5 JREG`, `6 LW`, `7 SW`, `8 MUL`.

| Base | Exponent | Device output | Executed instructions |
|---:|---:|---:|---:|
| 3 | 5 | 243 | 40 |
| 2 | 10 | 1024 | 49 |
| 7 | 0 | 1 | 15 |
| 0 | 5 | 0 | 40 |
| 2 | 32 | 0 | 69 |
| 4294967295 | 3 | 4294967295 | 31 |

```text
PC   Encoded word         Assembly
 0   [3, 5, 0, 14]        BR R5, 0, 14
 1   [0, 6, 4, 0]         ADDI R6, R4, 0
 2   [0, 4, 0, 1]         ADDI R4, R0, 1
 3   [4, 0, 8]            LINK R0, 8
 4   [8, 4, 7, 4]         MUL R4, R7, R4
 5   [2, 5, 5, 1]         SRLI R5, R5, 1
 6   [8, 6, 6, 6]         MUL R6, R6, R6
 7   [3, 5, 0, 13]        BR R5, 0, 13
 8   [1, 8, 5, 1]         ANDI R8, R5, 1
 9   [0, 7, 6, 0]         ADDI R7, R6, 0
10   [3, 8, 1, 4]         BR R8, 1, 4
11   [0, 7, 0, 1]         ADDI R7, R0, 1
12   [4, 0, 4]            LINK R0, 4
13   [5, 1]               JREG R1
14   [0, 4, 0, 1]         ADDI R4, R0, 1
15   [5, 1]               JREG R1
16   [0, 2, 2, -16]       ADDI R2, R2, -16
17   [7, 1, 2, 12]        SW R1, R2, 12
18   [7, 3, 2, 8]         SW R3, R2, 8
19   [0, 3, 4, 0]         ADDI R3, R4, 0
20   [6, 4, 4, 0]         LW R4, R4, 0
21   [6, 5, 3, 4]         LW R5, R3, 4
22   [4, 1, 0]            LINK R1, 0
23   [7, 4, 3, 8]         SW R4, R3, 8
24   [6, 1, 2, 12]        LW R1, R2, 12
25   [6, 3, 2, 8]         LW R3, R2, 8
26   [0, 2, 2, 16]        ADDI R2, R2, 16
27   [5, 1]               JREG R1
```

### w32-r11-ports-ADD-MUL

32-bit registers R1–R11 are writable. R0 reads as zero. I/O uses dedicated ports. Execution starts at PC 16.

Opcode map: `0 ADDI`, `1 ANDI`, `2 SRLI`, `3 BR`, `4 LINK`, `5 JREG`, `6 LW`, `7 SW`, `8 ADD`, `9 MUL`, `10 IN`, `11 OUT`.

| Base | Exponent | Device output | Executed instructions |
|---:|---:|---:|---:|
| 3 | 5 | 243 | 46 |
| 2 | 10 | 1024 | 55 |
| 7 | 0 | 1 | 21 |
| 0 | 5 | 0 | 46 |
| 2 | 32 | 0 | 75 |
| 4294967295 | 3 | 4294967295 | 37 |

```text
PC   Encoded word         Assembly
 0   [3, 5, 0, 14]        BR R5, 0, 14
 1   [0, 6, 4, 0]         ADDI R6, R4, 0
 2   [0, 4, 0, 1]         ADDI R4, R0, 1
 3   [4, 0, 8]            LINK R0, 8
 4   [9, 4, 7, 4]         MUL R4, R7, R4
 5   [2, 5, 5, 1]         SRLI R5, R5, 1
 6   [9, 6, 6, 6]         MUL R6, R6, R6
 7   [3, 5, 0, 13]        BR R5, 0, 13
 8   [1, 8, 5, 1]         ANDI R8, R5, 1
 9   [0, 7, 6, 0]         ADDI R7, R6, 0
10   [3, 8, 1, 4]         BR R8, 1, 4
11   [0, 7, 0, 1]         ADDI R7, R0, 1
12   [4, 0, 4]            LINK R0, 4
13   [5, 1]               JREG R1
14   [0, 4, 0, 1]         ADDI R4, R0, 1
15   [5, 1]               JREG R1
16   [0, 2, 2, -16]       ADDI R2, R2, -16
17   [7, 1, 2, 12]        SW R1, R2, 12
18   [7, 3, 2, 8]         SW R3, R2, 8
19   [0, 4, 0, 0]         ADDI R4, R0, 0
20   [10, 4, 4]           IN R4, R4
21   [0, 3, 4, 0]         ADDI R3, R4, 0
22   [0, 4, 0, 1]         ADDI R4, R0, 1
23   [10, 4, 4]           IN R4, R4
24   [0, 5, 4, 0]         ADDI R5, R4, 0
25   [0, 4, 3, 0]         ADDI R4, R3, 0
26   [4, 1, 0]            LINK R1, 0
27   [0, 5, 4, 0]         ADDI R5, R4, 0
28   [0, 4, 0, 2]         ADDI R4, R0, 2
29   [11, 5, 4]           OUT R5, R4
30   [6, 1, 2, 12]        LW R1, R2, 12
31   [6, 3, 2, 8]         LW R3, R2, 8
32   [0, 2, 2, 16]        ADDI R2, R2, 16
33   [5, 1]               JREG R1
```

### w32-r11-ports-MUL

32-bit registers R1–R11 are writable. R0 reads as zero. I/O uses dedicated ports. Execution starts at PC 16.

Opcode map: `0 ADDI`, `1 ANDI`, `2 SRLI`, `3 BR`, `4 LINK`, `5 JREG`, `6 LW`, `7 SW`, `8 MUL`, `9 IN`, `10 OUT`.

| Base | Exponent | Device output | Executed instructions |
|---:|---:|---:|---:|
| 3 | 5 | 243 | 46 |
| 2 | 10 | 1024 | 55 |
| 7 | 0 | 1 | 21 |
| 0 | 5 | 0 | 46 |
| 2 | 32 | 0 | 75 |
| 4294967295 | 3 | 4294967295 | 37 |

```text
PC   Encoded word         Assembly
 0   [3, 5, 0, 14]        BR R5, 0, 14
 1   [0, 6, 4, 0]         ADDI R6, R4, 0
 2   [0, 4, 0, 1]         ADDI R4, R0, 1
 3   [4, 0, 8]            LINK R0, 8
 4   [8, 4, 7, 4]         MUL R4, R7, R4
 5   [2, 5, 5, 1]         SRLI R5, R5, 1
 6   [8, 6, 6, 6]         MUL R6, R6, R6
 7   [3, 5, 0, 13]        BR R5, 0, 13
 8   [1, 8, 5, 1]         ANDI R8, R5, 1
 9   [0, 7, 6, 0]         ADDI R7, R6, 0
10   [3, 8, 1, 4]         BR R8, 1, 4
11   [0, 7, 0, 1]         ADDI R7, R0, 1
12   [4, 0, 4]            LINK R0, 4
13   [5, 1]               JREG R1
14   [0, 4, 0, 1]         ADDI R4, R0, 1
15   [5, 1]               JREG R1
16   [0, 2, 2, -16]       ADDI R2, R2, -16
17   [7, 1, 2, 12]        SW R1, R2, 12
18   [7, 3, 2, 8]         SW R3, R2, 8
19   [0, 4, 0, 0]         ADDI R4, R0, 0
20   [9, 4, 4]            IN R4, R4
21   [0, 3, 4, 0]         ADDI R3, R4, 0
22   [0, 4, 0, 1]         ADDI R4, R0, 1
23   [9, 4, 4]            IN R4, R4
24   [0, 5, 4, 0]         ADDI R5, R4, 0
25   [0, 4, 3, 0]         ADDI R4, R3, 0
26   [4, 1, 0]            LINK R1, 0
27   [0, 5, 4, 0]         ADDI R5, R4, 0
28   [0, 4, 0, 2]         ADDI R4, R0, 2
29   [10, 5, 4]           OUT R5, R4
30   [6, 1, 2, 12]        LW R1, R2, 12
31   [6, 3, 2, 8]         LW R3, R2, 8
32   [0, 2, 2, 16]        ADDI R2, R2, 16
33   [5, 1]               JREG R1
```

### w32-r8-ports-ADD-MUL

32-bit registers R1–R8 are writable. R0 reads as zero. I/O uses dedicated ports. Execution starts at PC 16.

Opcode map: `0 ADDI`, `1 ANDI`, `2 SRLI`, `3 BR`, `4 LINK`, `5 JREG`, `6 LW`, `7 SW`, `8 ADD`, `9 MUL`, `10 IN`, `11 OUT`.

| Base | Exponent | Device output | Executed instructions |
|---:|---:|---:|---:|
| 3 | 5 | 243 | 46 |
| 2 | 10 | 1024 | 55 |
| 7 | 0 | 1 | 21 |
| 0 | 5 | 0 | 46 |
| 2 | 32 | 0 | 75 |
| 4294967295 | 3 | 4294967295 | 37 |

```text
PC   Encoded word         Assembly
 0   [3, 5, 0, 14]        BR R5, 0, 14
 1   [0, 6, 4, 0]         ADDI R6, R4, 0
 2   [0, 4, 0, 1]         ADDI R4, R0, 1
 3   [4, 0, 8]            LINK R0, 8
 4   [9, 4, 7, 4]         MUL R4, R7, R4
 5   [2, 5, 5, 1]         SRLI R5, R5, 1
 6   [9, 6, 6, 6]         MUL R6, R6, R6
 7   [3, 5, 0, 13]        BR R5, 0, 13
 8   [1, 8, 5, 1]         ANDI R8, R5, 1
 9   [0, 7, 6, 0]         ADDI R7, R6, 0
10   [3, 8, 1, 4]         BR R8, 1, 4
11   [0, 7, 0, 1]         ADDI R7, R0, 1
12   [4, 0, 4]            LINK R0, 4
13   [5, 1]               JREG R1
14   [0, 4, 0, 1]         ADDI R4, R0, 1
15   [5, 1]               JREG R1
16   [0, 2, 2, -16]       ADDI R2, R2, -16
17   [7, 1, 2, 12]        SW R1, R2, 12
18   [7, 3, 2, 8]         SW R3, R2, 8
19   [0, 4, 0, 0]         ADDI R4, R0, 0
20   [10, 4, 4]           IN R4, R4
21   [0, 3, 4, 0]         ADDI R3, R4, 0
22   [0, 4, 0, 1]         ADDI R4, R0, 1
23   [10, 4, 4]           IN R4, R4
24   [0, 5, 4, 0]         ADDI R5, R4, 0
25   [0, 4, 3, 0]         ADDI R4, R3, 0
26   [4, 1, 0]            LINK R1, 0
27   [0, 5, 4, 0]         ADDI R5, R4, 0
28   [0, 4, 0, 2]         ADDI R4, R0, 2
29   [11, 5, 4]           OUT R5, R4
30   [6, 1, 2, 12]        LW R1, R2, 12
31   [6, 3, 2, 8]         LW R3, R2, 8
32   [0, 2, 2, 16]        ADDI R2, R2, 16
33   [5, 1]               JREG R1
```

### w32-r8-ports-MUL

32-bit registers R1–R8 are writable. R0 reads as zero. I/O uses dedicated ports. Execution starts at PC 16.

Opcode map: `0 ADDI`, `1 ANDI`, `2 SRLI`, `3 BR`, `4 LINK`, `5 JREG`, `6 LW`, `7 SW`, `8 MUL`, `9 IN`, `10 OUT`.

| Base | Exponent | Device output | Executed instructions |
|---:|---:|---:|---:|
| 3 | 5 | 243 | 46 |
| 2 | 10 | 1024 | 55 |
| 7 | 0 | 1 | 21 |
| 0 | 5 | 0 | 46 |
| 2 | 32 | 0 | 75 |
| 4294967295 | 3 | 4294967295 | 37 |

```text
PC   Encoded word         Assembly
 0   [3, 5, 0, 14]        BR R5, 0, 14
 1   [0, 6, 4, 0]         ADDI R6, R4, 0
 2   [0, 4, 0, 1]         ADDI R4, R0, 1
 3   [4, 0, 8]            LINK R0, 8
 4   [8, 4, 7, 4]         MUL R4, R7, R4
 5   [2, 5, 5, 1]         SRLI R5, R5, 1
 6   [8, 6, 6, 6]         MUL R6, R6, R6
 7   [3, 5, 0, 13]        BR R5, 0, 13
 8   [1, 8, 5, 1]         ANDI R8, R5, 1
 9   [0, 7, 6, 0]         ADDI R7, R6, 0
10   [3, 8, 1, 4]         BR R8, 1, 4
11   [0, 7, 0, 1]         ADDI R7, R0, 1
12   [4, 0, 4]            LINK R0, 4
13   [5, 1]               JREG R1
14   [0, 4, 0, 1]         ADDI R4, R0, 1
15   [5, 1]               JREG R1
16   [0, 2, 2, -16]       ADDI R2, R2, -16
17   [7, 1, 2, 12]        SW R1, R2, 12
18   [7, 3, 2, 8]         SW R3, R2, 8
19   [0, 4, 0, 0]         ADDI R4, R0, 0
20   [9, 4, 4]            IN R4, R4
21   [0, 3, 4, 0]         ADDI R3, R4, 0
22   [0, 4, 0, 1]         ADDI R4, R0, 1
23   [9, 4, 4]            IN R4, R4
24   [0, 5, 4, 0]         ADDI R5, R4, 0
25   [0, 4, 3, 0]         ADDI R4, R3, 0
26   [4, 1, 0]            LINK R1, 0
27   [0, 5, 4, 0]         ADDI R5, R4, 0
28   [0, 4, 0, 2]         ADDI R4, R0, 2
29   [10, 5, 4]           OUT R5, R4
30   [6, 1, 2, 12]        LW R1, R2, 12
31   [6, 3, 2, 8]         LW R3, R2, 8
32   [0, 2, 2, 16]        ADDI R2, R2, 16
33   [5, 1]               JREG R1
```

### w32-r11-mmio-ADD

32-bit registers R1–R11 are writable. R0 reads as zero. I/O uses memory-mapped registers. Execution starts at PC 34.

Opcode map: `0 ADDI`, `1 ANDI`, `2 SRLI`, `3 BR`, `4 LINK`, `5 JREG`, `6 LW`, `7 SW`, `8 ADD`.

| Base | Exponent | Device output | Executed instructions |
|---:|---:|---:|---:|
| 3 | 5 | 243 | 178 |
| 2 | 10 | 1024 | 243 |
| 7 | 0 | 1 | 15 |
| 0 | 5 | 0 | 65 |
| 2 | 32 | 0 | 368 |
| 4294967295 | 3 | 4294967295 | 505 |

```text
PC   Encoded word         Assembly
 0   [3, 5, 0, 32]        BR R5, 0, 32
 1   [0, 6, 4, 0]         ADDI R6, R4, 0
 2   [0, 4, 0, 1]         ADDI R4, R0, 1
 3   [4, 0, 26]           LINK R0, 26
 4   [0, 9, 7, 0]         ADDI R9, R7, 0
 5   [0, 10, 4, 0]        ADDI R10, R4, 0
 6   [0, 4, 0, 0]         ADDI R4, R0, 0
 7   [3, 10, 0, 14]       BR R10, 0, 14
 8   [1, 11, 10, 1]       ANDI R11, R10, 1
 9   [3, 11, 0, 11]       BR R11, 0, 11
10   [8, 4, 4, 9]         ADD R4, R4, R9
11   [8, 9, 9, 9]         ADD R9, R9, R9
12   [2, 10, 10, 1]       SRLI R10, R10, 1
13   [4, 0, 7]            LINK R0, 7
14   [2, 5, 5, 1]         SRLI R5, R5, 1
15   [0, 9, 6, 0]         ADDI R9, R6, 0
16   [0, 10, 6, 0]        ADDI R10, R6, 0
17   [0, 6, 0, 0]         ADDI R6, R0, 0
18   [3, 10, 0, 25]       BR R10, 0, 25
19   [1, 11, 10, 1]       ANDI R11, R10, 1
20   [3, 11, 0, 22]       BR R11, 0, 22
21   [8, 6, 6, 9]         ADD R6, R6, R9
22   [8, 9, 9, 9]         ADD R9, R9, R9
23   [2, 10, 10, 1]       SRLI R10, R10, 1
24   [4, 0, 18]           LINK R0, 18
25   [3, 5, 0, 31]        BR R5, 0, 31
26   [1, 8, 5, 1]         ANDI R8, R5, 1
27   [0, 7, 6, 0]         ADDI R7, R6, 0
28   [3, 8, 1, 4]         BR R8, 1, 4
29   [0, 7, 0, 1]         ADDI R7, R0, 1
30   [4, 0, 4]            LINK R0, 4
31   [5, 1]               JREG R1
32   [0, 4, 0, 1]         ADDI R4, R0, 1
33   [5, 1]               JREG R1
34   [0, 2, 2, -16]       ADDI R2, R2, -16
35   [7, 1, 2, 12]        SW R1, R2, 12
36   [7, 3, 2, 8]         SW R3, R2, 8
37   [0, 3, 4, 0]         ADDI R3, R4, 0
38   [6, 4, 4, 0]         LW R4, R4, 0
39   [6, 5, 3, 4]         LW R5, R3, 4
40   [4, 1, 0]            LINK R1, 0
41   [7, 4, 3, 8]         SW R4, R3, 8
42   [6, 1, 2, 12]        LW R1, R2, 12
43   [6, 3, 2, 8]         LW R3, R2, 8
44   [0, 2, 2, 16]        ADDI R2, R2, 16
45   [5, 1]               JREG R1
```

### w32-r11-ports-ADD

32-bit registers R1–R11 are writable. R0 reads as zero. I/O uses dedicated ports. Execution starts at PC 34.

Opcode map: `0 ADDI`, `1 ANDI`, `2 SRLI`, `3 BR`, `4 LINK`, `5 JREG`, `6 LW`, `7 SW`, `8 ADD`, `9 IN`, `10 OUT`.

| Base | Exponent | Device output | Executed instructions |
|---:|---:|---:|---:|
| 3 | 5 | 243 | 184 |
| 2 | 10 | 1024 | 249 |
| 7 | 0 | 1 | 21 |
| 0 | 5 | 0 | 71 |
| 2 | 32 | 0 | 374 |
| 4294967295 | 3 | 4294967295 | 511 |

```text
PC   Encoded word         Assembly
 0   [3, 5, 0, 32]        BR R5, 0, 32
 1   [0, 6, 4, 0]         ADDI R6, R4, 0
 2   [0, 4, 0, 1]         ADDI R4, R0, 1
 3   [4, 0, 26]           LINK R0, 26
 4   [0, 9, 7, 0]         ADDI R9, R7, 0
 5   [0, 10, 4, 0]        ADDI R10, R4, 0
 6   [0, 4, 0, 0]         ADDI R4, R0, 0
 7   [3, 10, 0, 14]       BR R10, 0, 14
 8   [1, 11, 10, 1]       ANDI R11, R10, 1
 9   [3, 11, 0, 11]       BR R11, 0, 11
10   [8, 4, 4, 9]         ADD R4, R4, R9
11   [8, 9, 9, 9]         ADD R9, R9, R9
12   [2, 10, 10, 1]       SRLI R10, R10, 1
13   [4, 0, 7]            LINK R0, 7
14   [2, 5, 5, 1]         SRLI R5, R5, 1
15   [0, 9, 6, 0]         ADDI R9, R6, 0
16   [0, 10, 6, 0]        ADDI R10, R6, 0
17   [0, 6, 0, 0]         ADDI R6, R0, 0
18   [3, 10, 0, 25]       BR R10, 0, 25
19   [1, 11, 10, 1]       ANDI R11, R10, 1
20   [3, 11, 0, 22]       BR R11, 0, 22
21   [8, 6, 6, 9]         ADD R6, R6, R9
22   [8, 9, 9, 9]         ADD R9, R9, R9
23   [2, 10, 10, 1]       SRLI R10, R10, 1
24   [4, 0, 18]           LINK R0, 18
25   [3, 5, 0, 31]        BR R5, 0, 31
26   [1, 8, 5, 1]         ANDI R8, R5, 1
27   [0, 7, 6, 0]         ADDI R7, R6, 0
28   [3, 8, 1, 4]         BR R8, 1, 4
29   [0, 7, 0, 1]         ADDI R7, R0, 1
30   [4, 0, 4]            LINK R0, 4
31   [5, 1]               JREG R1
32   [0, 4, 0, 1]         ADDI R4, R0, 1
33   [5, 1]               JREG R1
34   [0, 2, 2, -16]       ADDI R2, R2, -16
35   [7, 1, 2, 12]        SW R1, R2, 12
36   [7, 3, 2, 8]         SW R3, R2, 8
37   [0, 4, 0, 0]         ADDI R4, R0, 0
38   [9, 4, 4]            IN R4, R4
39   [0, 3, 4, 0]         ADDI R3, R4, 0
40   [0, 4, 0, 1]         ADDI R4, R0, 1
41   [9, 4, 4]            IN R4, R4
42   [0, 5, 4, 0]         ADDI R5, R4, 0
43   [0, 4, 3, 0]         ADDI R4, R3, 0
44   [4, 1, 0]            LINK R1, 0
45   [0, 5, 4, 0]         ADDI R5, R4, 0
46   [0, 4, 0, 2]         ADDI R4, R0, 2
47   [10, 5, 4]           OUT R5, R4
48   [6, 1, 2, 12]        LW R1, R2, 12
49   [6, 3, 2, 8]         LW R3, R2, 8
50   [0, 2, 2, 16]        ADDI R2, R2, 16
51   [5, 1]               JREG R1
```
