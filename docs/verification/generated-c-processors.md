# Generated processors running C

Experiment at revision `00e6cb0` with Clang 19.1.7. All 16 generated machines use 32-bit words. Ten compiled the [same C program](../../examples/power.c) and passed all six [configured cases](../../c-search-power.json). The program reads two words from a peripheral, computes a power modulo 2³² and writes one result.

For definitions of registers, instruction words, opcodes and execution counts, see the [guide to reading processor reports](numeric-qualifiers.md#how-to-read-this-report). This historical ranking uses executed instruction counts. The [candidate ID format](numeric-qualifiers.md#candidate-id) also applies here.

## Qualified processors

Select a processor to see its instructions, register roles, entry address, full program and execution counts. ISA size counts available operations. Program words count instructions stored once. Executed instructions include every loop iteration, call and I/O operation across the six runs. Tied machines share a rank.

| Rank | Processor and listing | Writable registers | ISA size | Program words | Executed instructions |
|---:|---|---:|---:|---:|---:|
| 1 | [32b-11r-10i-Andrea](#32b-11r-10i-andrea) | 11 | 10 | 28 | 244 |
| 1 | [32b-11r-9i-Amalia](#32b-11r-9i-amalia) | 11 | 9 | 28 | 244 |
| 1 | [32b-8r-10i-Andrea](#32b-8r-10i-andrea) | 8 | 10 | 28 | 244 |
| 1 | [32b-8r-9i-Amalia](#32b-8r-9i-amalia) | 8 | 9 | 28 | 244 |
| 5 | [32b-11r-12i-Angela](#32b-11r-12i-angela) | 11 | 12 | 34 | 280 |
| 5 | [32b-11r-11i-Amelia](#32b-11r-11i-amelia) | 11 | 11 | 34 | 280 |
| 5 | [32b-8r-12i-Angela](#32b-8r-12i-angela) | 8 | 12 | 34 | 280 |
| 5 | [32b-8r-11i-Amelia](#32b-8r-11i-amelia) | 8 | 11 | 34 | 280 |
| 9 | [32b-11r-9i-Alicia](#32b-11r-9i-alicia) | 11 | 9 | 46 | 1374 |
| 10 | [32b-11r-11i-Alma](#32b-11r-11i-alma) | 11 | 11 | 52 | 1410 |

## Rejected processors

All six stopped at compilation of the multiplication. No executable was emitted. The current shift-and-add lowering needs ADD and three scratch registers beyond the eight allocated by the ABI.

| Processor | Writable registers | ISA size | Compiler limitation |
|---|---:|---:|---|
| [32b-8r-8i-Ana](#32b-8r-8i-ana) | 8 | 8 | No native MUL or register-to-register ADD. |
| [32b-8r-10i-Alba](#32b-8r-10i-alba) | 8 | 10 | No native MUL or register-to-register ADD. |
| [32b-11r-8i-Ana](#32b-11r-8i-ana) | 11 | 8 | No native MUL or register-to-register ADD. |
| [32b-11r-10i-Alba](#32b-11r-10i-alba) | 11 | 10 | No native MUL or register-to-register ADD. |
| [32b-8r-9i-Alicia](#32b-8r-9i-alicia) | 8 | 9 | ADD available, insufficient scratch registers for this lowering. |
| [32b-8r-11i-Alma](#32b-8r-11i-alma) | 8 | 11 | ADD available, insufficient scratch registers for this lowering. |

## Reading the listings

The first integer in each encoded word indexes that processor’s opcode map. In assembly, ADD and MUL take destination and two source registers. ADDI, ANDI and SRLI use an immediate for addition, masking and logical right shift. BR takes a register, a zero/nonzero selector (0/1) and an absolute target PC. LINK saves the next PC in its first operand and jumps to its second. JREG jumps to a register. LW and SW load or store one word at a base register plus a byte offset. IN reads a port into a destination register. OUT writes its first register to the port numbered by its second. Program addresses count logical words. The experiment measures neither clock time nor transistor count.

<a id="w32-r11-mmio-add-mul"></a>

### 32b-11r-10i-Andrea

32-bit registers R1–R11 are writable. R0 reads as zero. I/O uses memory-mapped registers. Execution starts at PC 16.

| Opcode | Instruction and operands | Effect |
|---:|---|---|
| 0 | `ADDI dst, src, imm` | Add the immediate to src and write the low 32 bits to dst. A zero immediate copies src. |
| 1 | `ANDI dst, src, mask` | Keep the bits of src selected by the immediate mask and write the result to dst. |
| 2 | `SRLI dst, src, count` | Shift src right by count bits, filling with zeros, and write to dst. |
| 3 | `BR src, test, target` | Jump to target if src is zero (test = 0) or nonzero (test = 1). Otherwise continue at the next word. |
| 4 | `LINK dst, target` | Save the next instruction address in dst and jump to target. R0 discards the link. |
| 5 | `JREG src` | Jump to the address in src. The emulator ends execution at the return sentinel 0xFFFFFFFF. |
| 6 | `LW dst, base, offset` | Load a 32-bit word from the aligned byte address base + offset into dst. Addresses 0x1000 and 0x1004 supply the peripheral inputs. |
| 7 | `SW src, base, offset` | Store the 32-bit word in src at the aligned byte address base + offset. Address 0x1008 accepts the peripheral result. |
| 8 | `ADD dst, left, right` | Add both source registers and write the low 32 bits to dst. |
| 9 | `MUL dst, left, right` | Multiply both source registers and write the low 32 bits to dst. |

| Register | Compiler alias | Purpose |
|---|---|---|
| R0 | zero | Constant zero. Writes are discarded. |
| R1 | ra | Return address for a call. Initially holds the emulator return sentinel 0xFFFFFFFF. |
| R2 | sp | Stack pointer. Starts at byte address 256, just above stack RAM. |
| R3 | s0 | Callee-saved general register. Preserves the peripheral address across the call. |
| R4 | a0 | First argument and function return value. Holds the peripheral address 0x1000 at entry. Holds the base argument and later the running result. |
| R5 | a1 | Second argument. Holds the remaining exponent. |
| R6 | a2 | General temporary. Holds the base being squared. |
| R7 | a3 | General temporary. Holds the selected factor (the current base or 1). |
| R8 | a4 | General temporary. Holds the low bit of the exponent for the conditional branch. |
| R9 | — | Writable temporary. Unused in this compiled program. |
| R10 | — | Writable temporary. Unused in this compiled program. |
| R11 | — | Writable temporary. Unused in this compiled program. |
| PC | — | Separate program counter. Holds the word address of the next instruction to fetch. |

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

<a id="w32-r11-mmio-mul"></a>

### 32b-11r-9i-Amalia

32-bit registers R1–R11 are writable. R0 reads as zero. I/O uses memory-mapped registers. Execution starts at PC 16.

| Opcode | Instruction and operands | Effect |
|---:|---|---|
| 0 | `ADDI dst, src, imm` | Add the immediate to src and write the low 32 bits to dst. A zero immediate copies src. |
| 1 | `ANDI dst, src, mask` | Keep the bits of src selected by the immediate mask and write the result to dst. |
| 2 | `SRLI dst, src, count` | Shift src right by count bits, filling with zeros, and write to dst. |
| 3 | `BR src, test, target` | Jump to target if src is zero (test = 0) or nonzero (test = 1). Otherwise continue at the next word. |
| 4 | `LINK dst, target` | Save the next instruction address in dst and jump to target. R0 discards the link. |
| 5 | `JREG src` | Jump to the address in src. The emulator ends execution at the return sentinel 0xFFFFFFFF. |
| 6 | `LW dst, base, offset` | Load a 32-bit word from the aligned byte address base + offset into dst. Addresses 0x1000 and 0x1004 supply the peripheral inputs. |
| 7 | `SW src, base, offset` | Store the 32-bit word in src at the aligned byte address base + offset. Address 0x1008 accepts the peripheral result. |
| 8 | `MUL dst, left, right` | Multiply both source registers and write the low 32 bits to dst. |

| Register | Compiler alias | Purpose |
|---|---|---|
| R0 | zero | Constant zero. Writes are discarded. |
| R1 | ra | Return address for a call. Initially holds the emulator return sentinel 0xFFFFFFFF. |
| R2 | sp | Stack pointer. Starts at byte address 256, just above stack RAM. |
| R3 | s0 | Callee-saved general register. Preserves the peripheral address across the call. |
| R4 | a0 | First argument and function return value. Holds the peripheral address 0x1000 at entry. Holds the base argument and later the running result. |
| R5 | a1 | Second argument. Holds the remaining exponent. |
| R6 | a2 | General temporary. Holds the base being squared. |
| R7 | a3 | General temporary. Holds the selected factor (the current base or 1). |
| R8 | a4 | General temporary. Holds the low bit of the exponent for the conditional branch. |
| R9 | — | Writable temporary. Unused in this compiled program. |
| R10 | — | Writable temporary. Unused in this compiled program. |
| R11 | — | Writable temporary. Unused in this compiled program. |
| PC | — | Separate program counter. Holds the word address of the next instruction to fetch. |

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

<a id="w32-r8-mmio-add-mul"></a>

### 32b-8r-10i-Andrea

32-bit registers R1–R8 are writable. R0 reads as zero. I/O uses memory-mapped registers. Execution starts at PC 16.

| Opcode | Instruction and operands | Effect |
|---:|---|---|
| 0 | `ADDI dst, src, imm` | Add the immediate to src and write the low 32 bits to dst. A zero immediate copies src. |
| 1 | `ANDI dst, src, mask` | Keep the bits of src selected by the immediate mask and write the result to dst. |
| 2 | `SRLI dst, src, count` | Shift src right by count bits, filling with zeros, and write to dst. |
| 3 | `BR src, test, target` | Jump to target if src is zero (test = 0) or nonzero (test = 1). Otherwise continue at the next word. |
| 4 | `LINK dst, target` | Save the next instruction address in dst and jump to target. R0 discards the link. |
| 5 | `JREG src` | Jump to the address in src. The emulator ends execution at the return sentinel 0xFFFFFFFF. |
| 6 | `LW dst, base, offset` | Load a 32-bit word from the aligned byte address base + offset into dst. Addresses 0x1000 and 0x1004 supply the peripheral inputs. |
| 7 | `SW src, base, offset` | Store the 32-bit word in src at the aligned byte address base + offset. Address 0x1008 accepts the peripheral result. |
| 8 | `ADD dst, left, right` | Add both source registers and write the low 32 bits to dst. |
| 9 | `MUL dst, left, right` | Multiply both source registers and write the low 32 bits to dst. |

| Register | Compiler alias | Purpose |
|---|---|---|
| R0 | zero | Constant zero. Writes are discarded. |
| R1 | ra | Return address for a call. Initially holds the emulator return sentinel 0xFFFFFFFF. |
| R2 | sp | Stack pointer. Starts at byte address 256, just above stack RAM. |
| R3 | s0 | Callee-saved general register. Preserves the peripheral address across the call. |
| R4 | a0 | First argument and function return value. Holds the peripheral address 0x1000 at entry. Holds the base argument and later the running result. |
| R5 | a1 | Second argument. Holds the remaining exponent. |
| R6 | a2 | General temporary. Holds the base being squared. |
| R7 | a3 | General temporary. Holds the selected factor (the current base or 1). |
| R8 | a4 | General temporary. Holds the low bit of the exponent for the conditional branch. |
| PC | — | Separate program counter. Holds the word address of the next instruction to fetch. |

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

<a id="w32-r8-mmio-mul"></a>

### 32b-8r-9i-Amalia

32-bit registers R1–R8 are writable. R0 reads as zero. I/O uses memory-mapped registers. Execution starts at PC 16.

| Opcode | Instruction and operands | Effect |
|---:|---|---|
| 0 | `ADDI dst, src, imm` | Add the immediate to src and write the low 32 bits to dst. A zero immediate copies src. |
| 1 | `ANDI dst, src, mask` | Keep the bits of src selected by the immediate mask and write the result to dst. |
| 2 | `SRLI dst, src, count` | Shift src right by count bits, filling with zeros, and write to dst. |
| 3 | `BR src, test, target` | Jump to target if src is zero (test = 0) or nonzero (test = 1). Otherwise continue at the next word. |
| 4 | `LINK dst, target` | Save the next instruction address in dst and jump to target. R0 discards the link. |
| 5 | `JREG src` | Jump to the address in src. The emulator ends execution at the return sentinel 0xFFFFFFFF. |
| 6 | `LW dst, base, offset` | Load a 32-bit word from the aligned byte address base + offset into dst. Addresses 0x1000 and 0x1004 supply the peripheral inputs. |
| 7 | `SW src, base, offset` | Store the 32-bit word in src at the aligned byte address base + offset. Address 0x1008 accepts the peripheral result. |
| 8 | `MUL dst, left, right` | Multiply both source registers and write the low 32 bits to dst. |

| Register | Compiler alias | Purpose |
|---|---|---|
| R0 | zero | Constant zero. Writes are discarded. |
| R1 | ra | Return address for a call. Initially holds the emulator return sentinel 0xFFFFFFFF. |
| R2 | sp | Stack pointer. Starts at byte address 256, just above stack RAM. |
| R3 | s0 | Callee-saved general register. Preserves the peripheral address across the call. |
| R4 | a0 | First argument and function return value. Holds the peripheral address 0x1000 at entry. Holds the base argument and later the running result. |
| R5 | a1 | Second argument. Holds the remaining exponent. |
| R6 | a2 | General temporary. Holds the base being squared. |
| R7 | a3 | General temporary. Holds the selected factor (the current base or 1). |
| R8 | a4 | General temporary. Holds the low bit of the exponent for the conditional branch. |
| PC | — | Separate program counter. Holds the word address of the next instruction to fetch. |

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

<a id="w32-r11-ports-add-mul"></a>

### 32b-11r-12i-Angela

32-bit registers R1–R11 are writable. R0 reads as zero. I/O uses dedicated ports. Execution starts at PC 16.

| Opcode | Instruction and operands | Effect |
|---:|---|---|
| 0 | `ADDI dst, src, imm` | Add the immediate to src and write the low 32 bits to dst. A zero immediate copies src. |
| 1 | `ANDI dst, src, mask` | Keep the bits of src selected by the immediate mask and write the result to dst. |
| 2 | `SRLI dst, src, count` | Shift src right by count bits, filling with zeros, and write to dst. |
| 3 | `BR src, test, target` | Jump to target if src is zero (test = 0) or nonzero (test = 1). Otherwise continue at the next word. |
| 4 | `LINK dst, target` | Save the next instruction address in dst and jump to target. R0 discards the link. |
| 5 | `JREG src` | Jump to the address in src. The emulator ends execution at the return sentinel 0xFFFFFFFF. |
| 6 | `LW dst, base, offset` | Load a 32-bit word from the aligned byte address base + offset into dst. |
| 7 | `SW src, base, offset` | Store the 32-bit word in src at the aligned byte address base + offset. |
| 8 | `ADD dst, left, right` | Add both source registers and write the low 32 bits to dst. |
| 9 | `MUL dst, left, right` | Multiply both source registers and write the low 32 bits to dst. |
| 10 | `IN dst, port` | Read the port numbered by the port register into dst. Ports 0 and 1 supply the base and exponent. |
| 11 | `OUT src, port` | Write src to the port numbered by the port register. Port 2 accepts the result. |

| Register | Compiler alias | Purpose |
|---|---|---|
| R0 | zero | Constant zero. Writes are discarded. |
| R1 | ra | Return address for a call. Initially holds the emulator return sentinel 0xFFFFFFFF. |
| R2 | sp | Stack pointer. Starts at byte address 256, just above stack RAM. |
| R3 | s0 | Callee-saved general register. Keeps the first input while the second port is read. |
| R4 | a0 | First argument and function return value. Holds the base argument and later the running result. |
| R5 | a1 | Second argument. Holds the remaining exponent. Later holds the word sent to OUT. |
| R6 | a2 | General temporary. Holds the base being squared. |
| R7 | a3 | General temporary. Holds the selected factor (the current base or 1). |
| R8 | a4 | General temporary. Holds the low bit of the exponent for the conditional branch. |
| R9 | — | Writable temporary. Unused in this compiled program. |
| R10 | — | Writable temporary. Unused in this compiled program. |
| R11 | — | Writable temporary. Unused in this compiled program. |
| PC | — | Separate program counter. Holds the word address of the next instruction to fetch. |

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

<a id="w32-r11-ports-mul"></a>

### 32b-11r-11i-Amelia

32-bit registers R1–R11 are writable. R0 reads as zero. I/O uses dedicated ports. Execution starts at PC 16.

| Opcode | Instruction and operands | Effect |
|---:|---|---|
| 0 | `ADDI dst, src, imm` | Add the immediate to src and write the low 32 bits to dst. A zero immediate copies src. |
| 1 | `ANDI dst, src, mask` | Keep the bits of src selected by the immediate mask and write the result to dst. |
| 2 | `SRLI dst, src, count` | Shift src right by count bits, filling with zeros, and write to dst. |
| 3 | `BR src, test, target` | Jump to target if src is zero (test = 0) or nonzero (test = 1). Otherwise continue at the next word. |
| 4 | `LINK dst, target` | Save the next instruction address in dst and jump to target. R0 discards the link. |
| 5 | `JREG src` | Jump to the address in src. The emulator ends execution at the return sentinel 0xFFFFFFFF. |
| 6 | `LW dst, base, offset` | Load a 32-bit word from the aligned byte address base + offset into dst. |
| 7 | `SW src, base, offset` | Store the 32-bit word in src at the aligned byte address base + offset. |
| 8 | `MUL dst, left, right` | Multiply both source registers and write the low 32 bits to dst. |
| 9 | `IN dst, port` | Read the port numbered by the port register into dst. Ports 0 and 1 supply the base and exponent. |
| 10 | `OUT src, port` | Write src to the port numbered by the port register. Port 2 accepts the result. |

| Register | Compiler alias | Purpose |
|---|---|---|
| R0 | zero | Constant zero. Writes are discarded. |
| R1 | ra | Return address for a call. Initially holds the emulator return sentinel 0xFFFFFFFF. |
| R2 | sp | Stack pointer. Starts at byte address 256, just above stack RAM. |
| R3 | s0 | Callee-saved general register. Keeps the first input while the second port is read. |
| R4 | a0 | First argument and function return value. Holds the base argument and later the running result. |
| R5 | a1 | Second argument. Holds the remaining exponent. Later holds the word sent to OUT. |
| R6 | a2 | General temporary. Holds the base being squared. |
| R7 | a3 | General temporary. Holds the selected factor (the current base or 1). |
| R8 | a4 | General temporary. Holds the low bit of the exponent for the conditional branch. |
| R9 | — | Writable temporary. Unused in this compiled program. |
| R10 | — | Writable temporary. Unused in this compiled program. |
| R11 | — | Writable temporary. Unused in this compiled program. |
| PC | — | Separate program counter. Holds the word address of the next instruction to fetch. |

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

<a id="w32-r8-ports-add-mul"></a>

### 32b-8r-12i-Angela

32-bit registers R1–R8 are writable. R0 reads as zero. I/O uses dedicated ports. Execution starts at PC 16.

| Opcode | Instruction and operands | Effect |
|---:|---|---|
| 0 | `ADDI dst, src, imm` | Add the immediate to src and write the low 32 bits to dst. A zero immediate copies src. |
| 1 | `ANDI dst, src, mask` | Keep the bits of src selected by the immediate mask and write the result to dst. |
| 2 | `SRLI dst, src, count` | Shift src right by count bits, filling with zeros, and write to dst. |
| 3 | `BR src, test, target` | Jump to target if src is zero (test = 0) or nonzero (test = 1). Otherwise continue at the next word. |
| 4 | `LINK dst, target` | Save the next instruction address in dst and jump to target. R0 discards the link. |
| 5 | `JREG src` | Jump to the address in src. The emulator ends execution at the return sentinel 0xFFFFFFFF. |
| 6 | `LW dst, base, offset` | Load a 32-bit word from the aligned byte address base + offset into dst. |
| 7 | `SW src, base, offset` | Store the 32-bit word in src at the aligned byte address base + offset. |
| 8 | `ADD dst, left, right` | Add both source registers and write the low 32 bits to dst. |
| 9 | `MUL dst, left, right` | Multiply both source registers and write the low 32 bits to dst. |
| 10 | `IN dst, port` | Read the port numbered by the port register into dst. Ports 0 and 1 supply the base and exponent. |
| 11 | `OUT src, port` | Write src to the port numbered by the port register. Port 2 accepts the result. |

| Register | Compiler alias | Purpose |
|---|---|---|
| R0 | zero | Constant zero. Writes are discarded. |
| R1 | ra | Return address for a call. Initially holds the emulator return sentinel 0xFFFFFFFF. |
| R2 | sp | Stack pointer. Starts at byte address 256, just above stack RAM. |
| R3 | s0 | Callee-saved general register. Keeps the first input while the second port is read. |
| R4 | a0 | First argument and function return value. Holds the base argument and later the running result. |
| R5 | a1 | Second argument. Holds the remaining exponent. Later holds the word sent to OUT. |
| R6 | a2 | General temporary. Holds the base being squared. |
| R7 | a3 | General temporary. Holds the selected factor (the current base or 1). |
| R8 | a4 | General temporary. Holds the low bit of the exponent for the conditional branch. |
| PC | — | Separate program counter. Holds the word address of the next instruction to fetch. |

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

<a id="w32-r8-ports-mul"></a>

### 32b-8r-11i-Amelia

32-bit registers R1–R8 are writable. R0 reads as zero. I/O uses dedicated ports. Execution starts at PC 16.

| Opcode | Instruction and operands | Effect |
|---:|---|---|
| 0 | `ADDI dst, src, imm` | Add the immediate to src and write the low 32 bits to dst. A zero immediate copies src. |
| 1 | `ANDI dst, src, mask` | Keep the bits of src selected by the immediate mask and write the result to dst. |
| 2 | `SRLI dst, src, count` | Shift src right by count bits, filling with zeros, and write to dst. |
| 3 | `BR src, test, target` | Jump to target if src is zero (test = 0) or nonzero (test = 1). Otherwise continue at the next word. |
| 4 | `LINK dst, target` | Save the next instruction address in dst and jump to target. R0 discards the link. |
| 5 | `JREG src` | Jump to the address in src. The emulator ends execution at the return sentinel 0xFFFFFFFF. |
| 6 | `LW dst, base, offset` | Load a 32-bit word from the aligned byte address base + offset into dst. |
| 7 | `SW src, base, offset` | Store the 32-bit word in src at the aligned byte address base + offset. |
| 8 | `MUL dst, left, right` | Multiply both source registers and write the low 32 bits to dst. |
| 9 | `IN dst, port` | Read the port numbered by the port register into dst. Ports 0 and 1 supply the base and exponent. |
| 10 | `OUT src, port` | Write src to the port numbered by the port register. Port 2 accepts the result. |

| Register | Compiler alias | Purpose |
|---|---|---|
| R0 | zero | Constant zero. Writes are discarded. |
| R1 | ra | Return address for a call. Initially holds the emulator return sentinel 0xFFFFFFFF. |
| R2 | sp | Stack pointer. Starts at byte address 256, just above stack RAM. |
| R3 | s0 | Callee-saved general register. Keeps the first input while the second port is read. |
| R4 | a0 | First argument and function return value. Holds the base argument and later the running result. |
| R5 | a1 | Second argument. Holds the remaining exponent. Later holds the word sent to OUT. |
| R6 | a2 | General temporary. Holds the base being squared. |
| R7 | a3 | General temporary. Holds the selected factor (the current base or 1). |
| R8 | a4 | General temporary. Holds the low bit of the exponent for the conditional branch. |
| PC | — | Separate program counter. Holds the word address of the next instruction to fetch. |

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

<a id="w32-r11-mmio-add"></a>

### 32b-11r-9i-Alicia

32-bit registers R1–R11 are writable. R0 reads as zero. I/O uses memory-mapped registers. Execution starts at PC 34.

| Opcode | Instruction and operands | Effect |
|---:|---|---|
| 0 | `ADDI dst, src, imm` | Add the immediate to src and write the low 32 bits to dst. A zero immediate copies src. |
| 1 | `ANDI dst, src, mask` | Keep the bits of src selected by the immediate mask and write the result to dst. |
| 2 | `SRLI dst, src, count` | Shift src right by count bits, filling with zeros, and write to dst. |
| 3 | `BR src, test, target` | Jump to target if src is zero (test = 0) or nonzero (test = 1). Otherwise continue at the next word. |
| 4 | `LINK dst, target` | Save the next instruction address in dst and jump to target. R0 discards the link. |
| 5 | `JREG src` | Jump to the address in src. The emulator ends execution at the return sentinel 0xFFFFFFFF. |
| 6 | `LW dst, base, offset` | Load a 32-bit word from the aligned byte address base + offset into dst. Addresses 0x1000 and 0x1004 supply the peripheral inputs. |
| 7 | `SW src, base, offset` | Store the 32-bit word in src at the aligned byte address base + offset. Address 0x1008 accepts the peripheral result. |
| 8 | `ADD dst, left, right` | Add both source registers and write the low 32 bits to dst. |

| Register | Compiler alias | Purpose |
|---|---|---|
| R0 | zero | Constant zero. Writes are discarded. |
| R1 | ra | Return address for a call. Initially holds the emulator return sentinel 0xFFFFFFFF. |
| R2 | sp | Stack pointer. Starts at byte address 256, just above stack RAM. |
| R3 | s0 | Callee-saved general register. Preserves the peripheral address across the call. |
| R4 | a0 | First argument and function return value. Holds the peripheral address 0x1000 at entry. Holds the base argument and later the running result. |
| R5 | a1 | Second argument. Holds the remaining exponent. |
| R6 | a2 | General temporary. Holds the base being squared. |
| R7 | a3 | General temporary. Holds the selected factor (the current base or 1). |
| R8 | a4 | General temporary. Holds the low bit of the exponent for the conditional branch. |
| R9 | — | Shift-and-add multiplicand, doubled after each bit. |
| R10 | — | Remaining multiplier, shifted right after each bit. |
| R11 | — | Low multiplier bit that controls the conditional addition. |
| PC | — | Separate program counter. Holds the word address of the next instruction to fetch. |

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

<a id="w32-r11-ports-add"></a>

### 32b-11r-11i-Alma

32-bit registers R1–R11 are writable. R0 reads as zero. I/O uses dedicated ports. Execution starts at PC 34.

| Opcode | Instruction and operands | Effect |
|---:|---|---|
| 0 | `ADDI dst, src, imm` | Add the immediate to src and write the low 32 bits to dst. A zero immediate copies src. |
| 1 | `ANDI dst, src, mask` | Keep the bits of src selected by the immediate mask and write the result to dst. |
| 2 | `SRLI dst, src, count` | Shift src right by count bits, filling with zeros, and write to dst. |
| 3 | `BR src, test, target` | Jump to target if src is zero (test = 0) or nonzero (test = 1). Otherwise continue at the next word. |
| 4 | `LINK dst, target` | Save the next instruction address in dst and jump to target. R0 discards the link. |
| 5 | `JREG src` | Jump to the address in src. The emulator ends execution at the return sentinel 0xFFFFFFFF. |
| 6 | `LW dst, base, offset` | Load a 32-bit word from the aligned byte address base + offset into dst. |
| 7 | `SW src, base, offset` | Store the 32-bit word in src at the aligned byte address base + offset. |
| 8 | `ADD dst, left, right` | Add both source registers and write the low 32 bits to dst. |
| 9 | `IN dst, port` | Read the port numbered by the port register into dst. Ports 0 and 1 supply the base and exponent. |
| 10 | `OUT src, port` | Write src to the port numbered by the port register. Port 2 accepts the result. |

| Register | Compiler alias | Purpose |
|---|---|---|
| R0 | zero | Constant zero. Writes are discarded. |
| R1 | ra | Return address for a call. Initially holds the emulator return sentinel 0xFFFFFFFF. |
| R2 | sp | Stack pointer. Starts at byte address 256, just above stack RAM. |
| R3 | s0 | Callee-saved general register. Keeps the first input while the second port is read. |
| R4 | a0 | First argument and function return value. Holds the base argument and later the running result. |
| R5 | a1 | Second argument. Holds the remaining exponent. Later holds the word sent to OUT. |
| R6 | a2 | General temporary. Holds the base being squared. |
| R7 | a3 | General temporary. Holds the selected factor (the current base or 1). |
| R8 | a4 | General temporary. Holds the low bit of the exponent for the conditional branch. |
| R9 | — | Shift-and-add multiplicand, doubled after each bit. |
| R10 | — | Remaining multiplier, shifted right after each bit. |
| R11 | — | Low multiplier bit that controls the conditional addition. |
| PC | — | Separate program counter. Holds the word address of the next instruction to fetch. |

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

<a id="w32-r8-mmio-base"></a>

### 32b-8r-8i-Ana

Compilation stopped before execution. Register roles describe the machine and compiler conventions.

| Opcode | Instruction and operands | Effect |
|---:|---|---|
| 0 | `ADDI dst, src, imm` | Add the immediate to src and write the low 32 bits to dst. A zero immediate copies src. |
| 1 | `ANDI dst, src, mask` | Keep the bits of src selected by the immediate mask and write the result to dst. |
| 2 | `SRLI dst, src, count` | Shift src right by count bits, filling with zeros, and write to dst. |
| 3 | `BR src, test, target` | Jump to target if src is zero (test = 0) or nonzero (test = 1). Otherwise continue at the next word. |
| 4 | `LINK dst, target` | Save the next instruction address in dst and jump to target. R0 discards the link. |
| 5 | `JREG src` | Jump to the address in src. The emulator ends execution at the return sentinel 0xFFFFFFFF. |
| 6 | `LW dst, base, offset` | Load a 32-bit word from the aligned byte address base + offset into dst. Addresses 0x1000 and 0x1004 supply the peripheral inputs. |
| 7 | `SW src, base, offset` | Store the 32-bit word in src at the aligned byte address base + offset. Address 0x1008 accepts the peripheral result. |

| Register | Compiler alias | Purpose |
|---|---|---|
| R0 | zero | Constant zero. Writes are discarded. |
| R1 | ra | Return address for a call. Initially holds the emulator return sentinel 0xFFFFFFFF. |
| R2 | sp | Stack pointer. Starts at byte address 256, just above stack RAM. |
| R3 | s0 | Callee-saved general register. |
| R4 | a0 | First argument and function return value. Holds the peripheral address 0x1000 at entry. |
| R5 | a1 | Second argument. |
| R6 | a2 | General temporary. |
| R7 | a3 | General temporary. |
| R8 | a4 | General temporary. |
| PC | — | Separate program counter. Holds the word address of the next instruction to fetch. |

<a id="w32-r8-ports-base"></a>

### 32b-8r-10i-Alba

Compilation stopped before execution. Register roles describe the machine and compiler conventions.

| Opcode | Instruction and operands | Effect |
|---:|---|---|
| 0 | `ADDI dst, src, imm` | Add the immediate to src and write the low 32 bits to dst. A zero immediate copies src. |
| 1 | `ANDI dst, src, mask` | Keep the bits of src selected by the immediate mask and write the result to dst. |
| 2 | `SRLI dst, src, count` | Shift src right by count bits, filling with zeros, and write to dst. |
| 3 | `BR src, test, target` | Jump to target if src is zero (test = 0) or nonzero (test = 1). Otherwise continue at the next word. |
| 4 | `LINK dst, target` | Save the next instruction address in dst and jump to target. R0 discards the link. |
| 5 | `JREG src` | Jump to the address in src. The emulator ends execution at the return sentinel 0xFFFFFFFF. |
| 6 | `LW dst, base, offset` | Load a 32-bit word from the aligned byte address base + offset into dst. |
| 7 | `SW src, base, offset` | Store the 32-bit word in src at the aligned byte address base + offset. |
| 8 | `IN dst, port` | Read the port numbered by the port register into dst. Ports 0 and 1 supply the base and exponent. |
| 9 | `OUT src, port` | Write src to the port numbered by the port register. Port 2 accepts the result. |

| Register | Compiler alias | Purpose |
|---|---|---|
| R0 | zero | Constant zero. Writes are discarded. |
| R1 | ra | Return address for a call. Initially holds the emulator return sentinel 0xFFFFFFFF. |
| R2 | sp | Stack pointer. Starts at byte address 256, just above stack RAM. |
| R3 | s0 | Callee-saved general register. |
| R4 | a0 | First argument and function return value. |
| R5 | a1 | Second argument. |
| R6 | a2 | General temporary. |
| R7 | a3 | General temporary. |
| R8 | a4 | General temporary. |
| PC | — | Separate program counter. Holds the word address of the next instruction to fetch. |

<a id="w32-r11-mmio-base"></a>

### 32b-11r-8i-Ana

Compilation stopped before execution. Register roles describe the machine and compiler conventions.

| Opcode | Instruction and operands | Effect |
|---:|---|---|
| 0 | `ADDI dst, src, imm` | Add the immediate to src and write the low 32 bits to dst. A zero immediate copies src. |
| 1 | `ANDI dst, src, mask` | Keep the bits of src selected by the immediate mask and write the result to dst. |
| 2 | `SRLI dst, src, count` | Shift src right by count bits, filling with zeros, and write to dst. |
| 3 | `BR src, test, target` | Jump to target if src is zero (test = 0) or nonzero (test = 1). Otherwise continue at the next word. |
| 4 | `LINK dst, target` | Save the next instruction address in dst and jump to target. R0 discards the link. |
| 5 | `JREG src` | Jump to the address in src. The emulator ends execution at the return sentinel 0xFFFFFFFF. |
| 6 | `LW dst, base, offset` | Load a 32-bit word from the aligned byte address base + offset into dst. Addresses 0x1000 and 0x1004 supply the peripheral inputs. |
| 7 | `SW src, base, offset` | Store the 32-bit word in src at the aligned byte address base + offset. Address 0x1008 accepts the peripheral result. |

| Register | Compiler alias | Purpose |
|---|---|---|
| R0 | zero | Constant zero. Writes are discarded. |
| R1 | ra | Return address for a call. Initially holds the emulator return sentinel 0xFFFFFFFF. |
| R2 | sp | Stack pointer. Starts at byte address 256, just above stack RAM. |
| R3 | s0 | Callee-saved general register. |
| R4 | a0 | First argument and function return value. Holds the peripheral address 0x1000 at entry. |
| R5 | a1 | Second argument. |
| R6 | a2 | General temporary. |
| R7 | a3 | General temporary. |
| R8 | a4 | General temporary. |
| R9 | — | Writable temporary available to the compiler. |
| R10 | — | Writable temporary available to the compiler. |
| R11 | — | Writable temporary available to the compiler. |
| PC | — | Separate program counter. Holds the word address of the next instruction to fetch. |

<a id="w32-r11-ports-base"></a>

### 32b-11r-10i-Alba

Compilation stopped before execution. Register roles describe the machine and compiler conventions.

| Opcode | Instruction and operands | Effect |
|---:|---|---|
| 0 | `ADDI dst, src, imm` | Add the immediate to src and write the low 32 bits to dst. A zero immediate copies src. |
| 1 | `ANDI dst, src, mask` | Keep the bits of src selected by the immediate mask and write the result to dst. |
| 2 | `SRLI dst, src, count` | Shift src right by count bits, filling with zeros, and write to dst. |
| 3 | `BR src, test, target` | Jump to target if src is zero (test = 0) or nonzero (test = 1). Otherwise continue at the next word. |
| 4 | `LINK dst, target` | Save the next instruction address in dst and jump to target. R0 discards the link. |
| 5 | `JREG src` | Jump to the address in src. The emulator ends execution at the return sentinel 0xFFFFFFFF. |
| 6 | `LW dst, base, offset` | Load a 32-bit word from the aligned byte address base + offset into dst. |
| 7 | `SW src, base, offset` | Store the 32-bit word in src at the aligned byte address base + offset. |
| 8 | `IN dst, port` | Read the port numbered by the port register into dst. Ports 0 and 1 supply the base and exponent. |
| 9 | `OUT src, port` | Write src to the port numbered by the port register. Port 2 accepts the result. |

| Register | Compiler alias | Purpose |
|---|---|---|
| R0 | zero | Constant zero. Writes are discarded. |
| R1 | ra | Return address for a call. Initially holds the emulator return sentinel 0xFFFFFFFF. |
| R2 | sp | Stack pointer. Starts at byte address 256, just above stack RAM. |
| R3 | s0 | Callee-saved general register. |
| R4 | a0 | First argument and function return value. |
| R5 | a1 | Second argument. |
| R6 | a2 | General temporary. |
| R7 | a3 | General temporary. |
| R8 | a4 | General temporary. |
| R9 | — | Writable temporary available to the compiler. |
| R10 | — | Writable temporary available to the compiler. |
| R11 | — | Writable temporary available to the compiler. |
| PC | — | Separate program counter. Holds the word address of the next instruction to fetch. |

<a id="w32-r8-mmio-add"></a>

### 32b-8r-9i-Alicia

Compilation stopped before execution. Register roles describe the machine and compiler conventions.

| Opcode | Instruction and operands | Effect |
|---:|---|---|
| 0 | `ADDI dst, src, imm` | Add the immediate to src and write the low 32 bits to dst. A zero immediate copies src. |
| 1 | `ANDI dst, src, mask` | Keep the bits of src selected by the immediate mask and write the result to dst. |
| 2 | `SRLI dst, src, count` | Shift src right by count bits, filling with zeros, and write to dst. |
| 3 | `BR src, test, target` | Jump to target if src is zero (test = 0) or nonzero (test = 1). Otherwise continue at the next word. |
| 4 | `LINK dst, target` | Save the next instruction address in dst and jump to target. R0 discards the link. |
| 5 | `JREG src` | Jump to the address in src. The emulator ends execution at the return sentinel 0xFFFFFFFF. |
| 6 | `LW dst, base, offset` | Load a 32-bit word from the aligned byte address base + offset into dst. Addresses 0x1000 and 0x1004 supply the peripheral inputs. |
| 7 | `SW src, base, offset` | Store the 32-bit word in src at the aligned byte address base + offset. Address 0x1008 accepts the peripheral result. |
| 8 | `ADD dst, left, right` | Add both source registers and write the low 32 bits to dst. |

| Register | Compiler alias | Purpose |
|---|---|---|
| R0 | zero | Constant zero. Writes are discarded. |
| R1 | ra | Return address for a call. Initially holds the emulator return sentinel 0xFFFFFFFF. |
| R2 | sp | Stack pointer. Starts at byte address 256, just above stack RAM. |
| R3 | s0 | Callee-saved general register. |
| R4 | a0 | First argument and function return value. Holds the peripheral address 0x1000 at entry. |
| R5 | a1 | Second argument. |
| R6 | a2 | General temporary. |
| R7 | a3 | General temporary. |
| R8 | a4 | General temporary. |
| PC | — | Separate program counter. Holds the word address of the next instruction to fetch. |

<a id="w32-r8-ports-add"></a>

### 32b-8r-11i-Alma

Compilation stopped before execution. Register roles describe the machine and compiler conventions.

| Opcode | Instruction and operands | Effect |
|---:|---|---|
| 0 | `ADDI dst, src, imm` | Add the immediate to src and write the low 32 bits to dst. A zero immediate copies src. |
| 1 | `ANDI dst, src, mask` | Keep the bits of src selected by the immediate mask and write the result to dst. |
| 2 | `SRLI dst, src, count` | Shift src right by count bits, filling with zeros, and write to dst. |
| 3 | `BR src, test, target` | Jump to target if src is zero (test = 0) or nonzero (test = 1). Otherwise continue at the next word. |
| 4 | `LINK dst, target` | Save the next instruction address in dst and jump to target. R0 discards the link. |
| 5 | `JREG src` | Jump to the address in src. The emulator ends execution at the return sentinel 0xFFFFFFFF. |
| 6 | `LW dst, base, offset` | Load a 32-bit word from the aligned byte address base + offset into dst. |
| 7 | `SW src, base, offset` | Store the 32-bit word in src at the aligned byte address base + offset. |
| 8 | `ADD dst, left, right` | Add both source registers and write the low 32 bits to dst. |
| 9 | `IN dst, port` | Read the port numbered by the port register into dst. Ports 0 and 1 supply the base and exponent. |
| 10 | `OUT src, port` | Write src to the port numbered by the port register. Port 2 accepts the result. |

| Register | Compiler alias | Purpose |
|---|---|---|
| R0 | zero | Constant zero. Writes are discarded. |
| R1 | ra | Return address for a call. Initially holds the emulator return sentinel 0xFFFFFFFF. |
| R2 | sp | Stack pointer. Starts at byte address 256, just above stack RAM. |
| R3 | s0 | Callee-saved general register. |
| R4 | a0 | First argument and function return value. |
| R5 | a1 | Second argument. |
| R6 | a2 | General temporary. |
| R7 | a3 | General temporary. |
| R8 | a4 | General temporary. |
| PC | — | Separate program counter. Holds the word address of the next instruction to fetch. |
