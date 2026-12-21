# Four generated processors that execute the full C suite

<a id="ranking"></a>We tried 384 simulated processor designs. Four ran all three C programs correctly on the same 32 [sets of inputs](#cases), including reading from and writing to a simulated [device](#io). The table orders them by [estimated clock ticks](#cycles) for all 32 [runs](#cases). A tie goes to the smaller [compiled programs](#size).

## Experiment and selection

<a id="suite"></a><a id="hardwired"></a>The [configuration and all input/expected-output triples](../../c-search.json) define the [suite](#suite). Each triple is (first input, second input, required output). Every [test case](#cases) must read the two inputs in order and write exactly one result. All four winners use 32-bit data and [hardwired control](../../README.md#hardware-control-contract). The historical [power-only catalogue](generated-c-processors.md) describes a different experiment.

| Compilation stage | Entered | Passed | Rejected | First failure |
|---|---:|---:|---:|---|
| [Power](../../examples/power.c) | 384 | 272 | 112 | No translation of [MUL](#p1-mul) within the [available operations](#isa) and [registers](#regs). |
| [C operators](../../examples/operators.c) | 272 | 24 | 248 | Missing translations for [DIVU](#p1-divu) (72), [REMU](#p1-remu) (24) or [ADD](#p1-add) (24); [XOR](#p1-xor) needs [R12](#r12) with only 8 or 11 available (80); [XORI](#p1-xori) needs [R17](#r17) with only 16 available (48). |
| [Wide integer and floating-point arithmetic](../../examples/numeric.c) | 24 | 4 | 20 | [SW](#p1-sw) needs [R22](#r22) with 21 available (8), or [R25](#r25) with 24 available (8); missing translation for [MULH](#p1-mulh) (4). |

In total, 380 candidates were rejected. The four qualifying totals are distinct under the primary model. The sequential model assigns 32 [ticks](#cycles) to [MUL](#p1-mul), [MULH](#p1-mulh), [DIVU](#p1-divu) and [REMU](#p1-remu), two to [LW](#p1-lw) and [SW](#p1-sw), and one to every other instruction. Each [device](#io) transfer adds two wait [ticks](#cycles). Counts come from simulation; timing comes from these assumptions. The [alternate timing model and tie rules](../../README.md#clock-cycle-scoring) are also available.

## How to read this report

| Term in the report | What it tells you |
|---|---|
| <a id="cases"></a>Test case (cases) | One run of a program with specified inputs and an expected result. Computing 3 raised to 5 and checking for 243 is one [case](#cases). |
| <a id="regs"></a>Writable registers | How many places inside the processor a program can use to hold a value. Each holds 32 bits here. The count excludes the [constant](#operands) zero [register](#regs) and the separate [program counter](#start). |
| <a id="isa"></a>Instruction set (ISA) size | How many different operations the processor offers. [ISA](#isa) stands for *[instruction set architecture](#isa)*. A program can use the same operation many times. |
| <a id="size"></a>Program size (stored words) | How many instructions the compiled program contains, counting each stored line once. Here one *[instruction word](#size)* stores one operation and its [operands](#operands) (the values, [registers](#regs) or addresses it works with). It has no assigned size in bytes. The summary adds the sizes of the three separate programs. |
| <a id="start"></a>Start address (entry PC) | Where the processor begins running the program. [PC](#start) stands for *[program counter](#start)*, which holds the address of the next instruction. In these listings, addresses start at 0 and advance by one per [stored word](#size). |
| <a id="executed"></a>Executed instructions | How many instructions the simulator actually ran, added across the indicated [test cases](#cases). An instruction inside a loop counts again on every visit. |
| <a id="cycles"></a>Estimated clock ticks (sequential cycles) | A [clock cycle](#cycles) is one tick of the processor clock. This model adds the assumed cost of each executed instruction and each [device](#io) wait, one after another. To estimate seconds, divide the [ticks](#cycles) by the [clock frequency](#cycles) in [ticks](#cycles) per second. |

**Read one actual row.** On the first processor, the power program occupies **28** [instruction words](#size) at addresses 0–27. It starts at **16**, where it sets up the call to the power calculation. Across **6** [test cases](#cases) the simulator executed **244** instructions. The [timing model](#cycles) estimates **1,438** [ticks](#cycles) for that work, including 32 [ticks](#cycles) each time it executes a multiply. You can follow those same numbers in the [first processor listing](#mmio-with-mul).

<a id="io"></a><a id="multiply"></a>**I/O and multiplication variants.** [MMIO](#io) means *[memory-mapped input/output](#io)*: the processor communicates with a [peripheral](#io) (an attached [device](#io)) by reading or writing an assigned address. The *[ports](#io)* variants use dedicated input/output instructions and a [port](#io) number. [MUL](#p1-mul) is the instruction that multiplies two values and keeps the low 32 bits. The *[software multiply](#multiply)* variants compute that part of the product with a loop.

<a id="candidate-id"></a>**Candidate ID.** Read the fields from left to right: word width in bits, [writable registers](#regs), number of [available instructions](#isa), then a woman’s name. For example, [32b-32r-25i-Virginia](#32b-32r-25i-virginia) has 32-bit words, 32 writable registers and 25 available instructions. The final name distinguishes optional operation and interface combinations within this experiment.

| [Rank](#ranking) | [Candidate ID](#candidate-id) | Processor | [Writable registers](#regs) | [Available operations](#isa) | [Program size](#size) ([words](#size)) | [Instructions executed in 32 runs](#executed) | [Estimated clock ticks](#cycles) |
|---:|---|---|---:|---:|---:|---:|---:|
| 1 | [32b-32r-25i-Virginia](#32b-32r-25i-virginia) | [MMIO with MUL](#mmio-with-mul) | 32 | 25 | 695 | 35,088 | 40,511 |
| 2 | [32b-32r-27i-Zoe](#32b-32r-27i-zoe) | [Ports with MUL](#ports-with-mul) | 32 | 27 | 713 | 35,280 | 40,607 |
| 3 | [32b-32r-24i-Valeria](#32b-32r-24i-valeria) | [MMIO with software multiply](#mmio-with-software-multiply) | 32 | 24 | 758 | 40,213 | 42,505 |
| 4 | [32b-32r-26i-Vera](#32b-32r-26i-vera) | [Ports with software multiply](#ports-with-software-multiply) | 32 | 26 | 776 | 40,405 | 42,601 |

<a id="opcode"></a>**Reading a line of compiled code.** At address 16 in the first power listing, the [encoded word](#opcode) `[0, 2, 2, -16]` is shown in *[assembly](#opcode)* (a human-readable instruction) as [ADDI](#p1-addi) [R2](#r2), [R2](#r2), -16. The first number, the *[opcode](#opcode)*, selects the operation. Here 0 selects “add a [constant](#operands).” The other numbers select the destination [register](#regs) [R2](#r2), the source [register](#regs) [R2](#r2) and the [constant](#operands) −16. The instruction subtracts 16 from the [stack pointer](#r2), reserving 16 bytes of temporary memory. The [opcode map](#opcode) above each listing is the key for that processor.

[R0](#r0) always reads as zero. [R1](#r1) holds a return address so a function can go back to its caller. [R2](#r2) tracks the [stack](#r2), the memory used to save values during calls. [R4](#r4)/[R5](#r5) carry function inputs or results. [R9](#r9)–[R11](#r11) are temporary [registers](#regs) available to the compiler. The 32-[register budget](#regs) describes capacity; individual programs may use fewer.

All four include [ADD](#p1-add), signed high-half multiplication ([MULH](#p1-mulh)), unsigned division ([DIVU](#p1-divu)) and remainder ([REMU](#p1-remu)). The software-multiply variants implement the low product with [shift-and-add](#multiply) instructions. In the [MMIO](#io) pair, native [MUL](#p1-mul) executes 101 times across the full [suite](#suite). Changing its [latency](#cycles) from 32 to 52 [cycles](#cycles), with every other model parameter fixed, raises the native cost from 40,511 to 42,531 [cycles](#cycles). The software variant stays at 42,505. The crossover assumes equal [clock periods](../../README.md#clock-cycle-scoring). Physical timings and construction costs remain unmeasured.

## Instruction and register reference

<a id="operands"></a>The four links in the [ranking](#ranking) open the corresponding instruction tables. Each [opcode](#opcode) belongs to that processor. For example, [opcode](#opcode) 21 means [MUL](#p1-mul) on the first machine and [MULH](#p1-mulh) on the third. In the tables, [dst](#operands) is the destination [register](#regs), [src](#operands) is a source [register](#regs), and [left](#operands) and [right](#operands) are source [registers](#regs) in [operand](#operands) order. A constant is a number stored in the instruction. An offset is added to a base address. A mask selects bits, countReg gives a shift distance, portReg holds a device port number and target gives the destination address of a jump. A data operation writes its result to [dst](#operands).

All four machines have the same 32-bit [register layout](#regs). The roles below describe how the compiler uses the available [storage](#regs).

| [Registers](#regs) | Purpose |
|---|---|
| <a id="r0"></a>R0 | Always reads zero. A write to [R0](#r0) is discarded. |
| <a id="r1"></a>R1 | Holds the address to return to after a function call. |
| <a id="r2"></a>R2 | [Stack pointer](#regs). Starts at byte address 256 above the [stack](#r2) RAM and moves as a function reserves or releases temporary [storage](#regs). |
| <a id="r3"></a><a id="r22"></a><a id="r23"></a><a id="r24"></a><a id="r25"></a><a id="r26"></a><a id="r27"></a><a id="r28"></a><a id="r29"></a><a id="r30"></a><a id="r31"></a>R3, R22–R31 | [Registers](#regs) a function preserves for its caller when it uses them. |
| <a id="r4"></a><a id="r5"></a><a id="r6"></a><a id="r7"></a><a id="r8"></a><a id="r12"></a><a id="r13"></a><a id="r14"></a>R4–R8, R12–R14 | Argument and temporary [registers](#regs). [R4](#r4) and [R5](#r5) also carry return values. In the [memory-mapped](#io) machines [R4](#r4) starts with the [peripheral](#io) base address. |
| <a id="r9"></a><a id="r10"></a><a id="r11"></a>R9–R11 | [Compiler scratch](#regs) space for expanding operations into short instruction sequences, including [shift-and-add](#multiply) multiplication when needed. |
| <a id="r15"></a><a id="r16"></a><a id="r17"></a><a id="r18"></a><a id="r19"></a><a id="r20"></a><a id="r21"></a>R15–R21 | Temporary values that the caller must save if it needs them after a call. |
| <a id="r32"></a>R32 | Writable [storage](#regs) with no assigned name in the current compiler [register](#regs) map. |
| [PC](#start) | Separate [program counter](#start) that selects the next instruction address. |

## MMIO with MUL

<a id="32b-32r-25i-virginia"></a>**[32b-32r-25i-Virginia](#candidate-id)**. All data values are 32 bits wide. The [register layout](#regs) and [hardwired control](../../README.md#hardware-control-contract) apply here.

**One [test case](#cases) on this machine.** The [power program](../../examples/power.c) reads 3 and 5, then writes 243. This run takes 40 [executed instructions](#executed) and 239 [estimated clock ticks](#cycles).

[Opcode map](#opcode): 0 [ADDI](#p1-addi), 1 [ANDI](#p1-andi), 2 [SRLI](#p1-srli), 3 [BR](#p1-br), 4 [LINK](#p1-link), 5 [JREG](#p1-jreg), 6 [LW](#p1-lw), 7 [SW](#p1-sw), 8 [SUB](#p1-sub), 9 [AND](#p1-and), 10 [OR](#p1-or), 11 [XOR](#p1-xor), 12 [XORI](#p1-xori), 13 [ORI](#p1-ori), 14 [SLL](#p1-sll), 15 [SRL](#p1-srl), 16 [SLLI](#p1-slli), 17 [SLTU](#p1-sltu), 18 [SEQZ](#p1-seqz), 19 [SNEZ](#p1-snez), 20 [ADD](#p1-add), 21 [MUL](#p1-mul), 22 [MULH](#p1-mulh), 23 [DIVU](#p1-divu), 24 [REMU](#p1-remu).

| [Opcode](#opcode) | Instruction and [operands](#operands) | What it does |
|---:|---|---|
| 0 | <a id="p1-addi"></a>`ADDI` [dst](#operands), [src](#operands), [constant](#operands) | Add the [constant](#operands) to [src](#operands) and store the low 32 bits in [dst](#operands). |
| 1 | <a id="p1-andi"></a>`ANDI` [dst](#operands), [src](#operands), [mask](#operands) | Keep the bits of [src](#operands) whose [mask](#operands) bits are 1. Store the result in [dst](#operands). |
| 2 | <a id="p1-srli"></a>`SRLI` [dst](#operands), [src](#operands), count | Shift [src](#operands) [right](#operands) by the stored count, filling from the [left](#operands) with zeros. |
| 3 | <a id="p1-br"></a>`BR` [src](#operands), test, [target](#operands) | Jump to the absolute instruction address [target](#operands) when [src](#operands) is zero (test 0) or nonzero (test 1). Otherwise continue to the next instruction. |
| 4 | <a id="p1-link"></a>`LINK` [dst](#operands), [target](#operands) | Save the address of the next instruction in [dst](#operands), then jump to [target](#operands). Using [R0](#r0) discards the saved address. |
| 5 | <a id="p1-jreg"></a>`JREG` [src](#operands) | Jump to the address in [src](#operands). Returning to the initial return address 0xFFFFFFFF ends the simulation. |
| 6 | <a id="p1-lw"></a>`LW` [dst](#operands), base, [offset](#operands) | Read one 32-bit [word](#size) at byte address base + [offset](#operands) into [dst](#operands). The address must be divisible by four. Addresses 0x1000 and 0x1004 read the two [device](#io) inputs. |
| 7 | <a id="p1-sw"></a>`SW` [src](#operands), base, [offset](#operands) | Write [src](#operands) as one 32-bit [word](#size) at byte address base + [offset](#operands). The address must be divisible by four. Address 0x1008 sends the result to the [device](#io). |
| 8 | <a id="p1-sub"></a>`SUB` [dst](#operands), [left](#operands), [right](#operands) | Subtract [right](#operands) from [left](#operands) and store the low 32 bits in [dst](#operands). |
| 9 | <a id="p1-and"></a>`AND` [dst](#operands), [left](#operands), [right](#operands) | Set each result bit when both corresponding input bits are 1. |
| 10 | <a id="p1-or"></a>`OR` [dst](#operands), [left](#operands), [right](#operands) | Set each result bit when either or both corresponding input bits are 1. |
| 11 | <a id="p1-xor"></a>`XOR` [dst](#operands), [left](#operands), [right](#operands) | Set each result bit when the corresponding input bits differ. |
| 12 | <a id="p1-xori"></a>`XORI` [dst](#operands), [src](#operands), [mask](#operands) | Flip the bits of [src](#operands) selected by the [constant](#operands) [mask](#operands). |
| 13 | <a id="p1-ori"></a>`ORI` [dst](#operands), [src](#operands), [mask](#operands) | Set the bits selected by the [constant](#operands) [mask](#operands) and keep the other bits of [src](#operands). |
| 14 | <a id="p1-sll"></a>`SLL` [dst](#operands), [src](#operands), [countReg](#operands) | Shift [src](#operands) [left](#operands), dropping bits above bit 31 and filling with zeros. The low five bits of [countReg](#operands) give the shift count. |
| 15 | <a id="p1-srl"></a>`SRL` [dst](#operands), [src](#operands), [countReg](#operands) | Shift [src](#operands) [right](#operands), filling with zeros. The low five bits of [countReg](#operands) give the shift count. |
| 16 | <a id="p1-slli"></a>`SLLI` [dst](#operands), [src](#operands), count | Shift [src](#operands) [left](#operands) by the stored count, filling with zeros and keeping the low 32 bits. |
| 17 | <a id="p1-sltu"></a>`SLTU` [dst](#operands), [left](#operands), [right](#operands) | Store 1 if [left](#operands) is smaller than [right](#operands) when both are read as unsigned integers. Otherwise store 0. |
| 18 | <a id="p1-seqz"></a>`SEQZ` [dst](#operands), [src](#operands), 0 | Store 1 if [src](#operands) is zero, or 0 otherwise. The trailing field is unused. |
| 19 | <a id="p1-snez"></a>`SNEZ` [dst](#operands), [src](#operands), 0 | Store 1 if [src](#operands) is nonzero, or 0 otherwise. The trailing field is unused. |
| 20 | <a id="p1-add"></a>`ADD` [dst](#operands), [left](#operands), [right](#operands) | Add both source [registers](#regs) and store the low 32 bits in [dst](#operands). |
| 21 | <a id="p1-mul"></a>`MUL` [dst](#operands), [left](#operands), [right](#operands) | Multiply both source [registers](#regs) and store the low 32 bits of their product. |
| 22 | <a id="p1-mulh"></a>`MULH` [dst](#operands), [left](#operands), [right](#operands) | Interpret both [registers](#regs) as signed 32-bit integers, multiply them and store bits 32–63 of the product. |
| 23 | <a id="p1-divu"></a>`DIVU` [dst](#operands), [left](#operands), [right](#operands) | Store the whole-number quotient of unsigned [left](#operands) divided by unsigned [right](#operands). A zero divisor produces 0xFFFFFFFF. |
| 24 | <a id="p1-remu"></a>`REMU` [dst](#operands), [left](#operands), [right](#operands) | Store the remainder of unsigned [left](#operands) divided by unsigned [right](#operands). A zero divisor returns [left](#operands). |

| Program | [Test cases](#cases) | [Start address](#start) ([entry PC](#start)) | [Program size](#size) ([words](#size)) | [Instructions executed across cases](#executed) | [Estimated clock ticks](#cycles) |
|---|---:|---:|---:|---:|---:|
| [examples/power.c](../../examples/power.c) | 6 | 16 | 28 | 244 | 1,438 |
| [examples/operators.c](../../examples/operators.c) | 13 | 0 | 87 | 1,089 | 3,728 |
| [examples/numeric.c](../../examples/numeric.c) | 13 | 0 | 580 | 33,755 | 35,345 |

<details>
<summary><a href="../../examples/power.c">examples/power.c</a> — 28 <a href="#size">words</a></summary>

| [PC](#start) | [Encoded word](#opcode) | [Assembly](#opcode) |
|---:|---|---|
| 0 | `[3, 5, 0, 14]` | [BR](#p1-br) [R5](#r5), 0, 14 |
| 1 | `[0, 6, 4, 0]` | [ADDI](#p1-addi) [R6](#r6), [R4](#r4), 0 |
| 2 | `[0, 4, 0, 1]` | [ADDI](#p1-addi) [R4](#r4), [R0](#r0), 1 |
| 3 | `[4, 0, 8]` | [LINK](#p1-link) [R0](#r0), 8 |
| 4 | `[21, 4, 7, 4]` | [MUL](#p1-mul) [R4](#r4), [R7](#r7), [R4](#r4) |
| 5 | `[2, 5, 5, 1]` | [SRLI](#p1-srli) [R5](#r5), [R5](#r5), 1 |
| 6 | `[21, 6, 6, 6]` | [MUL](#p1-mul) [R6](#r6), [R6](#r6), [R6](#r6) |
| 7 | `[3, 5, 0, 13]` | [BR](#p1-br) [R5](#r5), 0, 13 |
| 8 | `[1, 8, 5, 1]` | [ANDI](#p1-andi) [R8](#r8), [R5](#r5), 1 |
| 9 | `[0, 7, 6, 0]` | [ADDI](#p1-addi) [R7](#r7), [R6](#r6), 0 |
| 10 | `[3, 8, 1, 4]` | [BR](#p1-br) [R8](#r8), 1, 4 |
| 11 | `[0, 7, 0, 1]` | [ADDI](#p1-addi) [R7](#r7), [R0](#r0), 1 |
| 12 | `[4, 0, 4]` | [LINK](#p1-link) [R0](#r0), 4 |
| 13 | `[5, 1]` | [JREG](#p1-jreg) [R1](#r1) |
| 14 | `[0, 4, 0, 1]` | [ADDI](#p1-addi) [R4](#r4), [R0](#r0), 1 |
| 15 | `[5, 1]` | [JREG](#p1-jreg) [R1](#r1) |
| 16 | `[0, 2, 2, -16]` | [ADDI](#p1-addi) [R2](#r2), [R2](#r2), -16 |
| 17 | `[7, 1, 2, 12]` | [SW](#p1-sw) [R1](#r1), [R2](#r2), 12 |
| 18 | `[7, 3, 2, 8]` | [SW](#p1-sw) [R3](#r3), [R2](#r2), 8 |
| 19 | `[0, 3, 4, 0]` | [ADDI](#p1-addi) [R3](#r3), [R4](#r4), 0 |
| 20 | `[6, 4, 4, 0]` | [LW](#p1-lw) [R4](#r4), [R4](#r4), 0 |
| 21 | `[6, 5, 3, 4]` | [LW](#p1-lw) [R5](#r5), [R3](#r3), 4 |
| 22 | `[4, 1, 0]` | [LINK](#p1-link) [R1](#r1), 0 |
| 23 | `[7, 4, 3, 8]` | [SW](#p1-sw) [R4](#r4), [R3](#r3), 8 |
| 24 | `[6, 1, 2, 12]` | [LW](#p1-lw) [R1](#r1), [R2](#r2), 12 |
| 25 | `[6, 3, 2, 8]` | [LW](#p1-lw) [R3](#r3), [R2](#r2), 8 |
| 26 | `[0, 2, 2, 16]` | [ADDI](#p1-addi) [R2](#r2), [R2](#r2), 16 |
| 27 | `[5, 1]` | [JREG](#p1-jreg) [R1](#r1) |

</details>

<details>
<summary><a href="../../examples/operators.c">examples/operators.c</a> — 87 <a href="#size">words</a></summary>

| [PC](#start) | [Encoded word](#opcode) | [Assembly](#opcode) |
|---:|---|---|
| 0 | `[0, 2, 2, -16]` | [ADDI](#p1-addi) [R2](#r2), [R2](#r2), -16 |
| 1 | `[7, 1, 2, 12]` | [SW](#p1-sw) [R1](#r1), [R2](#r2), 12 |
| 2 | `[7, 3, 2, 8]` | [SW](#p1-sw) [R3](#r3), [R2](#r2), 8 |
| 3 | `[0, 3, 4, 0]` | [ADDI](#p1-addi) [R3](#r3), [R4](#r4), 0 |
| 4 | `[6, 4, 4, 0]` | [LW](#p1-lw) [R4](#r4), [R4](#r4), 0 |
| 5 | `[6, 5, 3, 4]` | [LW](#p1-lw) [R5](#r5), [R3](#r3), 4 |
| 6 | `[4, 1, 12]` | [LINK](#p1-link) [R1](#r1), 12 |
| 7 | `[7, 4, 3, 8]` | [SW](#p1-sw) [R4](#r4), [R3](#r3), 8 |
| 8 | `[6, 1, 2, 12]` | [LW](#p1-lw) [R1](#r1), [R2](#r2), 12 |
| 9 | `[6, 3, 2, 8]` | [LW](#p1-lw) [R3](#r3), [R2](#r2), 8 |
| 10 | `[0, 2, 2, 16]` | [ADDI](#p1-addi) [R2](#r2), [R2](#r2), 16 |
| 11 | `[5, 1]` | [JREG](#p1-jreg) [R1](#r1) |
| 12 | `[0, 2, 2, -16]` | [ADDI](#p1-addi) [R2](#r2), [R2](#r2), -16 |
| 13 | `[11, 12, 4, 5]` | [XOR](#p1-xor) [R12](#r12), [R4](#r4), [R5](#r5) |
| 14 | `[19, 13, 12, 0]` | [SNEZ](#p1-snez) [R13](#r13), [R12](#r12), 0 |
| 15 | `[17, 14, 4, 5]` | [SLTU](#p1-sltu) [R14](#r14), [R4](#r4), [R5](#r5) |
| 16 | `[12, 15, 14, 1]` | [XORI](#p1-xori) [R15](#r15), [R14](#r14), 1 |
| 17 | `[17, 16, 5, 4]` | [SLTU](#p1-sltu) [R16](#r16), [R5](#r5), [R4](#r4) |
| 18 | `[12, 17, 16, 1]` | [XORI](#p1-xori) [R17](#r17), [R16](#r16), 1 |
| 19 | `[7, 4, 2, 12]` | [SW](#p1-sw) [R4](#r4), [R2](#r2), 12 |
| 20 | `[7, 5, 2, 8]` | [SW](#p1-sw) [R5](#r5), [R2](#r2), 8 |
| 21 | `[6, 8, 2, 12]` | [LW](#p1-lw) [R8](#r8), [R2](#r2), 12 |
| 22 | `[6, 6, 2, 8]` | [LW](#p1-lw) [R6](#r6), [R2](#r2), 8 |
| 23 | `[13, 7, 5, 1]` | [ORI](#p1-ori) [R7](#r7), [R5](#r5), 1 |
| 24 | `[23, 18, 4, 7]` | [DIVU](#p1-divu) [R18](#r18), [R4](#r4), [R7](#r7) |
| 25 | `[21, 19, 18, 7]` | [MUL](#p1-mul) [R19](#r19), [R18](#r18), [R7](#r7) |
| 26 | `[8, 19, 4, 19]` | [SUB](#p1-sub) [R19](#r19), [R4](#r4), [R19](#r19) |
| 27 | `[20, 20, 5, 4]` | [ADD](#p1-add) [R20](#r20), [R5](#r5), [R4](#r4) |
| 28 | `[8, 21, 4, 5]` | [SUB](#p1-sub) [R21](#r21), [R4](#r4), [R5](#r5) |
| 29 | `[21, 20, 20, 21]` | [MUL](#p1-mul) [R20](#r20), [R20](#r20), [R21](#r21) |
| 30 | `[11, 18, 18, 20]` | [XOR](#p1-xor) [R18](#r18), [R18](#r18), [R20](#r20) |
| 31 | `[11, 18, 18, 19]` | [XOR](#p1-xor) [R18](#r18), [R18](#r18), [R19](#r19) |
| 32 | `[14, 19, 4, 5]` | [SLL](#p1-sll) [R19](#r19), [R4](#r4), [R5](#r5) |
| 33 | `[15, 20, 4, 5]` | [SRL](#p1-srl) [R20](#r20), [R4](#r4), [R5](#r5) |
| 34 | `[10, 19, 19, 20]` | [OR](#p1-or) [R19](#r19), [R19](#r19), [R20](#r20) |
| 35 | `[12, 20, 4, -1]` | [XORI](#p1-xori) [R20](#r20), [R4](#r4), -1 |
| 36 | `[9, 20, 20, 5]` | [AND](#p1-and) [R20](#r20), [R20](#r20), [R5](#r5) |
| 37 | `[8, 21, 0, 5]` | [SUB](#p1-sub) [R21](#r21), [R0](#r0), [R5](#r5) |
| 38 | `[10, 21, 21, 4]` | [OR](#p1-or) [R21](#r21), [R21](#r21), [R4](#r4) |
| 39 | `[11, 20, 20, 21]` | [XOR](#p1-xor) [R20](#r20), [R20](#r20), [R21](#r21) |
| 40 | `[20, 19, 19, 20]` | [ADD](#p1-add) [R19](#r19), [R19](#r19), [R20](#r20) |
| 41 | `[20, 18, 19, 18]` | [ADD](#p1-add) [R18](#r18), [R19](#r19), [R18](#r18) |
| 42 | `[16, 16, 16, 1]` | [SLLI](#p1-slli) [R16](#r16), [R16](#r16), 1 |
| 43 | `[10, 14, 16, 14]` | [OR](#p1-or) [R14](#r14), [R16](#r16), [R14](#r14) |
| 44 | `[16, 17, 17, 2]` | [SLLI](#p1-slli) [R17](#r17), [R17](#r17), 2 |
| 45 | `[10, 14, 14, 17]` | [OR](#p1-or) [R14](#r14), [R14](#r14), [R17](#r17) |
| 46 | `[16, 15, 15, 3]` | [SLLI](#p1-slli) [R15](#r15), [R15](#r15), 3 |
| 47 | `[10, 14, 14, 15]` | [OR](#p1-or) [R14](#r14), [R14](#r14), [R15](#r15) |
| 48 | `[11, 14, 18, 14]` | [XOR](#p1-xor) [R14](#r14), [R18](#r18), [R14](#r14) |
| 49 | `[18, 12, 12, 0]` | [SEQZ](#p1-seqz) [R12](#r12), [R12](#r12), 0 |
| 50 | `[16, 13, 13, 1]` | [SLLI](#p1-slli) [R13](#r13), [R13](#r13), 1 |
| 51 | `[10, 12, 13, 12]` | [OR](#p1-or) [R12](#r12), [R13](#r13), [R12](#r12) |
| 52 | `[20, 12, 14, 12]` | [ADD](#p1-add) [R12](#r12), [R14](#r14), [R12](#r12) |
| 53 | `[3, 4, 0, 56]` | [BR](#p1-br) [R4](#r4), 0, 56 |
| 54 | `[0, 8, 8, 1]` | [ADDI](#p1-addi) [R8](#r8), [R8](#r8), 1 |
| 55 | `[3, 8, 1, 59]` | [BR](#p1-br) [R8](#r8), 1, 59 |
| 56 | `[3, 5, 1, 60]` | [BR](#p1-br) [R5](#r5), 1, 60 |
| 57 | `[0, 6, 6, -1]` | [ADDI](#p1-addi) [R6](#r6), [R6](#r6), -1 |
| 58 | `[3, 6, 0, 60]` | [BR](#p1-br) [R6](#r6), 0, 60 |
| 59 | `[11, 12, 8, 12]` | [XOR](#p1-xor) [R12](#r12), [R8](#r8), [R12](#r12) |
| 60 | `[1, 13, 5, 31]` | [ANDI](#p1-andi) [R13](#r13), [R5](#r5), 31 |
| 61 | `[0, 14, 5, 0]` | [ADDI](#p1-addi) [R14](#r14), [R5](#r5), 0 |
| 62 | `[3, 4, 0, 64]` | [BR](#p1-br) [R4](#r4), 0, 64 |
| 63 | `[0, 14, 6, 0]` | [ADDI](#p1-addi) [R14](#r14), [R6](#r6), 0 |
| 64 | `[20, 12, 12, 14]` | [ADD](#p1-add) [R12](#r12), [R12](#r12), [R14](#r14) |
| 65 | `[8, 14, 5, 4]` | [SUB](#p1-sub) [R14](#r14), [R5](#r5), [R4](#r4) |
| 66 | `[20, 8, 14, 8]` | [ADD](#p1-add) [R8](#r8), [R14](#r14), [R8](#r8) |
| 67 | `[21, 8, 8, 7]` | [MUL](#p1-mul) [R8](#r8), [R8](#r8), [R7](#r7) |
| 68 | `[23, 7, 8, 7]` | [DIVU](#p1-divu) [R7](#r7), [R8](#r8), [R7](#r7) |
| 69 | `[13, 8, 4, 1]` | [ORI](#p1-ori) [R8](#r8), [R4](#r4), 1 |
| 70 | `[24, 7, 7, 8]` | [REMU](#p1-remu) [R7](#r7), [R7](#r7), [R8](#r8) |
| 71 | `[0, 8, 0, -1]` | [ADDI](#p1-addi) [R8](#r8), [R0](#r0), -1 |
| 72 | `[15, 8, 8, 13]` | [SRL](#p1-srl) [R8](#r8), [R8](#r8), [R13](#r13) |
| 73 | `[9, 4, 8, 4]` | [AND](#p1-and) [R4](#r4), [R8](#r8), [R4](#r4) |
| 74 | `[9, 4, 4, 7]` | [AND](#p1-and) [R4](#r4), [R4](#r4), [R7](#r7) |
| 75 | `[10, 4, 4, 5]` | [OR](#p1-or) [R4](#r4), [R4](#r4), [R5](#r5) |
| 76 | `[11, 4, 4, 6]` | [XOR](#p1-xor) [R4](#r4), [R4](#r4), [R6](#r6) |
| 77 | `[0, 7, 4, 1]` | [ADDI](#p1-addi) [R7](#r7), [R4](#r4), 1 |
| 78 | `[11, 6, 7, 6]` | [XOR](#p1-xor) [R6](#r6), [R7](#r7), [R6](#r6) |
| 79 | `[20, 6, 12, 6]` | [ADD](#p1-add) [R6](#r6), [R12](#r12), [R6](#r6) |
| 80 | `[16, 5, 5, 16]` | [SLLI](#p1-slli) [R5](#r5), [R5](#r5), 16 |
| 81 | `[2, 5, 5, 16]` | [SRLI](#p1-srli) [R5](#r5), [R5](#r5), 16 |
| 82 | `[11, 5, 6, 5]` | [XOR](#p1-xor) [R5](#r5), [R6](#r6), [R5](#r5) |
| 83 | `[20, 4, 4, 5]` | [ADD](#p1-add) [R4](#r4), [R4](#r4), [R5](#r5) |
| 84 | `[0, 4, 4, 13]` | [ADDI](#p1-addi) [R4](#r4), [R4](#r4), 13 |
| 85 | `[0, 2, 2, 16]` | [ADDI](#p1-addi) [R2](#r2), [R2](#r2), 16 |
| 86 | `[5, 1]` | [JREG](#p1-jreg) [R1](#r1) |

</details>

<details>
<summary><a href="../../examples/numeric.c">examples/numeric.c</a> — 580 <a href="#size">words</a></summary>

| [PC](#start) | [Encoded word](#opcode) | [Assembly](#opcode) |
|---:|---|---|
| 0 | `[0, 2, 2, -16]` | [ADDI](#p1-addi) [R2](#r2), [R2](#r2), -16 |
| 1 | `[7, 1, 2, 12]` | [SW](#p1-sw) [R1](#r1), [R2](#r2), 12 |
| 2 | `[7, 3, 2, 8]` | [SW](#p1-sw) [R3](#r3), [R2](#r2), 8 |
| 3 | `[0, 3, 4, 0]` | [ADDI](#p1-addi) [R3](#r3), [R4](#r4), 0 |
| 4 | `[6, 4, 4, 0]` | [LW](#p1-lw) [R4](#r4), [R4](#r4), 0 |
| 5 | `[6, 5, 3, 4]` | [LW](#p1-lw) [R5](#r5), [R3](#r3), 4 |
| 6 | `[4, 1, 12]` | [LINK](#p1-link) [R1](#r1), 12 |
| 7 | `[7, 4, 3, 8]` | [SW](#p1-sw) [R4](#r4), [R3](#r3), 8 |
| 8 | `[6, 1, 2, 12]` | [LW](#p1-lw) [R1](#r1), [R2](#r2), 12 |
| 9 | `[6, 3, 2, 8]` | [LW](#p1-lw) [R3](#r3), [R2](#r2), 8 |
| 10 | `[0, 2, 2, 16]` | [ADDI](#p1-addi) [R2](#r2), [R2](#r2), 16 |
| 11 | `[5, 1]` | [JREG](#p1-jreg) [R1](#r1) |
| 12 | `[0, 2, 2, -32]` | [ADDI](#p1-addi) [R2](#r2), [R2](#r2), -32 |
| 13 | `[7, 1, 2, 28]` | [SW](#p1-sw) [R1](#r1), [R2](#r2), 28 |
| 14 | `[7, 3, 2, 24]` | [SW](#p1-sw) [R3](#r3), [R2](#r2), 24 |
| 15 | `[7, 22, 2, 20]` | [SW](#p1-sw) [R22](#r22), [R2](#r2), 20 |
| 16 | `[7, 23, 2, 16]` | [SW](#p1-sw) [R23](#r23), [R2](#r2), 16 |
| 17 | `[7, 24, 2, 12]` | [SW](#p1-sw) [R24](#r24), [R2](#r2), 12 |
| 18 | `[7, 25, 2, 8]` | [SW](#p1-sw) [R25](#r25), [R2](#r2), 8 |
| 19 | `[0, 22, 5, 0]` | [ADDI](#p1-addi) [R22](#r22), [R5](#r5), 0 |
| 20 | `[0, 23, 4, 0]` | [ADDI](#p1-addi) [R23](#r23), [R4](#r4), 0 |
| 21 | `[0, 4, 0, 65536]` | [ADDI](#p1-addi) [R4](#r4), [R0](#r0), 65536 |
| 22 | `[0, 4, 4, -1]` | [ADDI](#p1-addi) [R4](#r4), [R4](#r4), -1 |
| 23 | `[9, 5, 23, 4]` | [AND](#p1-and) [R5](#r5), [R23](#r23), [R4](#r4) |
| 24 | `[0, 6, 0, 4294934528]` | [ADDI](#p1-addi) [R6](#r6), [R0](#r0), 4294934528 |
| 25 | `[20, 5, 5, 6]` | [ADD](#p1-add) [R5](#r5), [R5](#r5), [R6](#r6) |
| 26 | `[9, 4, 22, 4]` | [AND](#p1-and) [R4](#r4), [R22](#r22), [R4](#r4) |
| 27 | `[0, 24, 4, 1]` | [ADDI](#p1-addi) [R24](#r24), [R4](#r4), 1 |
| 28 | `[22, 4, 5, 24]` | [MULH](#p1-mulh) [R4](#r4), [R5](#r5), [R24](#r24) |
| 29 | `[21, 5, 5, 24]` | [MUL](#p1-mul) [R5](#r5), [R5](#r5), [R24](#r24) |
| 30 | `[0, 3, 5, 17]` | [ADDI](#p1-addi) [R3](#r3), [R5](#r5), 17 |
| 31 | `[17, 5, 3, 5]` | [SLTU](#p1-sltu) [R5](#r5), [R3](#r3), [R5](#r5) |
| 32 | `[20, 5, 4, 5]` | [ADD](#p1-add) [R5](#r5), [R4](#r4), [R5](#r5) |
| 33 | `[0, 4, 3, 0]` | [ADDI](#p1-addi) [R4](#r4), [R3](#r3), 0 |
| 34 | `[0, 6, 24, 0]` | [ADDI](#p1-addi) [R6](#r6), [R24](#r24), 0 |
| 35 | `[0, 7, 0, 0]` | [ADDI](#p1-addi) [R7](#r7), [R0](#r0), 0 |
| 36 | `[4, 1, 67]` | [LINK](#p1-link) [R1](#r1), 67 |
| 37 | `[0, 25, 4, 0]` | [ADDI](#p1-addi) [R25](#r25), [R4](#r4), 0 |
| 38 | `[21, 24, 4, 24]` | [MUL](#p1-mul) [R24](#r24), [R4](#r4), [R24](#r24) |
| 39 | `[1, 4, 23, 255]` | [ANDI](#p1-andi) [R4](#r4), [R23](#r23), 255 |
| 40 | `[4, 1, 129]` | [LINK](#p1-link) [R1](#r1), 129 |
| 41 | `[0, 23, 4, 0]` | [ADDI](#p1-addi) [R23](#r23), [R4](#r4), 0 |
| 42 | `[1, 4, 22, 15]` | [ANDI](#p1-andi) [R4](#r4), [R22](#r22), 15 |
| 43 | `[0, 4, 4, 1]` | [ADDI](#p1-addi) [R4](#r4), [R4](#r4), 1 |
| 44 | `[4, 1, 129]` | [LINK](#p1-link) [R1](#r1), 129 |
| 45 | `[0, 5, 4, 0]` | [ADDI](#p1-addi) [R5](#r5), [R4](#r4), 0 |
| 46 | `[0, 4, 23, 0]` | [ADDI](#p1-addi) [R4](#r4), [R23](#r23), 0 |
| 47 | `[4, 1, 156]` | [LINK](#p1-link) [R1](#r1), 156 |
| 48 | `[4, 1, 291]` | [LINK](#p1-link) [R1](#r1), 291 |
| 49 | `[0, 7, 0, 1073217536]` | [ADDI](#p1-addi) [R7](#r7), [R0](#r0), 1073217536 |
| 50 | `[0, 6, 0, 0]` | [ADDI](#p1-addi) [R6](#r6), [R0](#r0), 0 |
| 51 | `[4, 1, 330]` | [LINK](#p1-link) [R1](#r1), 330 |
| 52 | `[0, 6, 4, 0]` | [ADDI](#p1-addi) [R6](#r6), [R4](#r4), 0 |
| 53 | `[0, 7, 5, 0]` | [ADDI](#p1-addi) [R7](#r7), [R5](#r5), 0 |
| 54 | `[4, 1, 330]` | [LINK](#p1-link) [R1](#r1), 330 |
| 55 | `[20, 3, 3, 25]` | [ADD](#p1-add) [R3](#r3), [R3](#r3), [R25](#r25) |
| 56 | `[8, 3, 3, 24]` | [SUB](#p1-sub) [R3](#r3), [R3](#r3), [R24](#r24) |
| 57 | `[4, 1, 543]` | [LINK](#p1-link) [R1](#r1), 543 |
| 58 | `[11, 4, 3, 4]` | [XOR](#p1-xor) [R4](#r4), [R3](#r3), [R4](#r4) |
| 59 | `[6, 1, 2, 28]` | [LW](#p1-lw) [R1](#r1), [R2](#r2), 28 |
| 60 | `[6, 3, 2, 24]` | [LW](#p1-lw) [R3](#r3), [R2](#r2), 24 |
| 61 | `[6, 22, 2, 20]` | [LW](#p1-lw) [R22](#r22), [R2](#r2), 20 |
| 62 | `[6, 23, 2, 16]` | [LW](#p1-lw) [R23](#r23), [R2](#r2), 16 |
| 63 | `[6, 24, 2, 12]` | [LW](#p1-lw) [R24](#r24), [R2](#r2), 12 |
| 64 | `[6, 25, 2, 8]` | [LW](#p1-lw) [R25](#r25), [R2](#r2), 8 |
| 65 | `[0, 2, 2, 32]` | [ADDI](#p1-addi) [R2](#r2), [R2](#r2), 32 |
| 66 | `[5, 1]` | [JREG](#p1-jreg) [R1](#r1) |
| 67 | `[2, 9, 5, 31]` | [SRLI](#p1-srli) [R9](#r9), [R5](#r5), 31 |
| 68 | `[3, 9, 1, 77]` | [BR](#p1-br) [R9](#r9), 1, 77 |
| 69 | `[0, 13, 5, 0]` | [ADDI](#p1-addi) [R13](#r13), [R5](#r5), 0 |
| 70 | `[2, 9, 7, 31]` | [SRLI](#p1-srli) [R9](#r9), [R7](#r7), 31 |
| 71 | `[3, 9, 0, 83]` | [BR](#p1-br) [R9](#r9), 0, 83 |
| 72 | `[19, 8, 6, 0]` | [SNEZ](#p1-snez) [R8](#r8), [R6](#r6), 0 |
| 73 | `[8, 6, 0, 6]` | [SUB](#p1-sub) [R6](#r6), [R0](#r0), [R6](#r6) |
| 74 | `[8, 12, 0, 7]` | [SUB](#p1-sub) [R12](#r12), [R0](#r0), [R7](#r7) |
| 75 | `[8, 14, 12, 8]` | [SUB](#p1-sub) [R14](#r14), [R12](#r12), [R8](#r8) |
| 76 | `[4, 0, 84]` | [LINK](#p1-link) [R0](#r0), 84 |
| 77 | `[19, 8, 4, 0]` | [SNEZ](#p1-snez) [R8](#r8), [R4](#r4), 0 |
| 78 | `[8, 4, 0, 4]` | [SUB](#p1-sub) [R4](#r4), [R0](#r0), [R4](#r4) |
| 79 | `[8, 12, 0, 5]` | [SUB](#p1-sub) [R12](#r12), [R0](#r0), [R5](#r5) |
| 80 | `[8, 13, 12, 8]` | [SUB](#p1-sub) [R13](#r13), [R12](#r12), [R8](#r8) |
| 81 | `[2, 9, 7, 31]` | [SRLI](#p1-srli) [R9](#r9), [R7](#r7), 31 |
| 82 | `[3, 9, 1, 72]` | [BR](#p1-br) [R9](#r9), 1, 72 |
| 83 | `[0, 14, 7, 0]` | [ADDI](#p1-addi) [R14](#r14), [R7](#r7), 0 |
| 84 | `[0, 17, 0, 0]` | [ADDI](#p1-addi) [R17](#r17), [R0](#r0), 0 |
| 85 | `[0, 16, 0, 0]` | [ADDI](#p1-addi) [R16](#r16), [R0](#r0), 0 |
| 86 | `[0, 8, 0, 0]` | [ADDI](#p1-addi) [R8](#r8), [R0](#r0), 0 |
| 87 | `[0, 12, 0, 0]` | [ADDI](#p1-addi) [R12](#r12), [R0](#r0), 0 |
| 88 | `[0, 15, 0, 64]` | [ADDI](#p1-addi) [R15](#r15), [R0](#r0), 64 |
| 89 | `[16, 18, 17, 1]` | [SLLI](#p1-slli) [R18](#r18), [R17](#r17), 1 |
| 90 | `[2, 19, 13, 31]` | [SRLI](#p1-srli) [R19](#r19), [R13](#r13), 31 |
| 91 | `[2, 17, 17, 31]` | [SRLI](#p1-srli) [R17](#r17), [R17](#r17), 31 |
| 92 | `[16, 16, 16, 1]` | [SLLI](#p1-slli) [R16](#r16), [R16](#r16), 1 |
| 93 | `[10, 16, 16, 17]` | [OR](#p1-or) [R16](#r16), [R16](#r16), [R17](#r17) |
| 94 | `[10, 17, 18, 19]` | [OR](#p1-or) [R17](#r17), [R18](#r18), [R19](#r19) |
| 95 | `[11, 9, 16, 14]` | [XOR](#p1-xor) [R9](#r9), [R16](#r16), [R14](#r14) |
| 96 | `[3, 9, 0, 99]` | [BR](#p1-br) [R9](#r9), 0, 99 |
| 97 | `[17, 18, 16, 14]` | [SLTU](#p1-sltu) [R18](#r18), [R16](#r16), [R14](#r14) |
| 98 | `[4, 0, 100]` | [LINK](#p1-link) [R0](#r0), 100 |
| 99 | `[17, 18, 17, 6]` | [SLTU](#p1-sltu) [R18](#r18), [R17](#r17), [R6](#r6) |
| 100 | `[2, 19, 4, 31]` | [SRLI](#p1-srli) [R19](#r19), [R4](#r4), 31 |
| 101 | `[16, 13, 13, 1]` | [SLLI](#p1-slli) [R13](#r13), [R13](#r13), 1 |
| 102 | `[10, 13, 13, 19]` | [OR](#p1-or) [R13](#r13), [R13](#r13), [R19](#r19) |
| 103 | `[16, 4, 4, 1]` | [SLLI](#p1-slli) [R4](#r4), [R4](#r4), 1 |
| 104 | `[2, 19, 8, 31]` | [SRLI](#p1-srli) [R19](#r19), [R8](#r8), 31 |
| 105 | `[16, 12, 12, 1]` | [SLLI](#p1-slli) [R12](#r12), [R12](#r12), 1 |
| 106 | `[10, 12, 12, 19]` | [OR](#p1-or) [R12](#r12), [R12](#r12), [R19](#r19) |
| 107 | `[16, 8, 8, 1]` | [SLLI](#p1-slli) [R8](#r8), [R8](#r8), 1 |
| 108 | `[12, 18, 18, 1]` | [XORI](#p1-xori) [R18](#r18), [R18](#r18), 1 |
| 109 | `[10, 8, 8, 18]` | [OR](#p1-or) [R8](#r8), [R8](#r8), [R18](#r18) |
| 110 | `[8, 18, 0, 18]` | [SUB](#p1-sub) [R18](#r18), [R0](#r0), [R18](#r18) |
| 111 | `[9, 19, 18, 14]` | [AND](#p1-and) [R19](#r19), [R18](#r18), [R14](#r14) |
| 112 | `[9, 18, 18, 6]` | [AND](#p1-and) [R18](#r18), [R18](#r18), [R6](#r6) |
| 113 | `[17, 20, 17, 18]` | [SLTU](#p1-sltu) [R20](#r20), [R17](#r17), [R18](#r18) |
| 114 | `[8, 16, 16, 19]` | [SUB](#p1-sub) [R16](#r16), [R16](#r16), [R19](#r19) |
| 115 | `[8, 16, 16, 20]` | [SUB](#p1-sub) [R16](#r16), [R16](#r16), [R20](#r20) |
| 116 | `[0, 15, 15, -1]` | [ADDI](#p1-addi) [R15](#r15), [R15](#r15), -1 |
| 117 | `[8, 17, 17, 18]` | [SUB](#p1-sub) [R17](#r17), [R17](#r17), [R18](#r18) |
| 118 | `[3, 15, 1, 89]` | [BR](#p1-br) [R15](#r15), 1, 89 |
| 119 | `[11, 5, 7, 5]` | [XOR](#p1-xor) [R5](#r5), [R7](#r7), [R5](#r5) |
| 120 | `[2, 9, 5, 31]` | [SRLI](#p1-srli) [R9](#r9), [R5](#r5), 31 |
| 121 | `[3, 9, 0, 126]` | [BR](#p1-br) [R9](#r9), 0, 126 |
| 122 | `[19, 4, 8, 0]` | [SNEZ](#p1-snez) [R4](#r4), [R8](#r8), 0 |
| 123 | `[8, 12, 0, 12]` | [SUB](#p1-sub) [R12](#r12), [R0](#r0), [R12](#r12) |
| 124 | `[8, 12, 12, 4]` | [SUB](#p1-sub) [R12](#r12), [R12](#r12), [R4](#r4) |
| 125 | `[8, 8, 0, 8]` | [SUB](#p1-sub) [R8](#r8), [R0](#r0), [R8](#r8) |
| 126 | `[0, 4, 8, 0]` | [ADDI](#p1-addi) [R4](#r4), [R8](#r8), 0 |
| 127 | `[0, 5, 12, 0]` | [ADDI](#p1-addi) [R5](#r5), [R12](#r12), 0 |
| 128 | `[5, 1]` | [JREG](#p1-jreg) [R1](#r1) |
| 129 | `[3, 4, 0, 155]` | [BR](#p1-br) [R4](#r4), 0, 155 |
| 130 | `[0, 5, 0, 260046848]` | [ADDI](#p1-addi) [R5](#r5), [R0](#r0), 260046848 |
| 131 | `[2, 9, 4, 31]` | [SRLI](#p1-srli) [R9](#r9), [R4](#r4), 31 |
| 132 | `[3, 9, 1, 138]` | [BR](#p1-br) [R9](#r9), 1, 138 |
| 133 | `[0, 6, 0, 4286578688]` | [ADDI](#p1-addi) [R6](#r6), [R0](#r0), 4286578688 |
| 134 | `[16, 4, 4, 1]` | [SLLI](#p1-slli) [R4](#r4), [R4](#r4), 1 |
| 135 | `[20, 5, 5, 6]` | [ADD](#p1-add) [R5](#r5), [R5](#r5), [R6](#r6) |
| 136 | `[2, 9, 4, 31]` | [SRLI](#p1-srli) [R9](#r9), [R4](#r4), 31 |
| 137 | `[3, 9, 0, 134]` | [BR](#p1-br) [R9](#r9), 0, 134 |
| 138 | `[1, 6, 4, 31]` | [ANDI](#p1-andi) [R6](#r6), [R4](#r4), 31 |
| 139 | `[19, 6, 6, 0]` | [SNEZ](#p1-snez) [R6](#r6), [R6](#r6), 0 |
| 140 | `[16, 7, 4, 24]` | [SLLI](#p1-slli) [R7](#r7), [R4](#r4), 24 |
| 141 | `[2, 7, 7, 29]` | [SRLI](#p1-srli) [R7](#r7), [R7](#r7), 29 |
| 142 | `[10, 7, 7, 6]` | [OR](#p1-or) [R7](#r7), [R7](#r7), [R6](#r6) |
| 143 | `[0, 6, 0, 1]` | [ADDI](#p1-addi) [R6](#r6), [R0](#r0), 1 |
| 144 | `[0, 8, 0, 4]` | [ADDI](#p1-addi) [R8](#r8), [R0](#r0), 4 |
| 145 | `[2, 4, 4, 8]` | [SRLI](#p1-srli) [R4](#r4), [R4](#r4), 8 |
| 146 | `[17, 9, 8, 7]` | [SLTU](#p1-sltu) [R9](#r9), [R8](#r8), [R7](#r7) |
| 147 | `[3, 9, 1, 151]` | [BR](#p1-br) [R9](#r9), 1, 151 |
| 148 | `[0, 7, 7, -4]` | [ADDI](#p1-addi) [R7](#r7), [R7](#r7), -4 |
| 149 | `[18, 6, 7, 0]` | [SEQZ](#p1-seqz) [R6](#r6), [R7](#r7), 0 |
| 150 | `[9, 6, 4, 6]` | [AND](#p1-and) [R6](#r6), [R4](#r4), [R6](#r6) |
| 151 | `[20, 4, 5, 4]` | [ADD](#p1-add) [R4](#r4), [R5](#r5), [R4](#r4) |
| 152 | `[0, 5, 0, 1056964608]` | [ADDI](#p1-addi) [R5](#r5), [R0](#r0), 1056964608 |
| 153 | `[20, 5, 6, 5]` | [ADD](#p1-add) [R5](#r5), [R6](#r6), [R5](#r5) |
| 154 | `[20, 4, 4, 5]` | [ADD](#p1-add) [R4](#r4), [R4](#r4), [R5](#r5) |
| 155 | `[5, 1]` | [JREG](#p1-jreg) [R1](#r1) |
| 156 | `[0, 6, 4, 0]` | [ADDI](#p1-addi) [R6](#r6), [R4](#r4), 0 |
| 157 | `[0, 12, 0, 2147483648]` | [ADDI](#p1-addi) [R12](#r12), [R0](#r0), 2147483648 |
| 158 | `[0, 13, 12, -1]` | [ADDI](#p1-addi) [R13](#r13), [R12](#r12), -1 |
| 159 | `[9, 7, 4, 13]` | [AND](#p1-and) [R7](#r7), [R4](#r4), [R13](#r13) |
| 160 | `[0, 14, 0, 2139095040]` | [ADDI](#p1-addi) [R14](#r14), [R0](#r0), 2139095040 |
| 161 | `[0, 4, 0, 2143289344]` | [ADDI](#p1-addi) [R4](#r4), [R0](#r0), 2143289344 |
| 162 | `[17, 9, 14, 7]` | [SLTU](#p1-sltu) [R9](#r9), [R14](#r14), [R7](#r7) |
| 163 | `[3, 9, 1, 175]` | [BR](#p1-br) [R9](#r9), 1, 175 |
| 164 | `[9, 8, 5, 13]` | [AND](#p1-and) [R8](#r8), [R5](#r5), [R13](#r13) |
| 165 | `[17, 9, 14, 8]` | [SLTU](#p1-sltu) [R9](#r9), [R14](#r14), [R8](#r8) |
| 166 | `[3, 9, 1, 175]` | [BR](#p1-br) [R9](#r9), 1, 175 |
| 167 | `[10, 14, 5, 6]` | [OR](#p1-or) [R14](#r14), [R5](#r5), [R6](#r6) |
| 168 | `[9, 13, 14, 13]` | [AND](#p1-and) [R13](#r13), [R14](#r14), [R13](#r13) |
| 169 | `[3, 13, 0, 175]` | [BR](#p1-br) [R13](#r13), 0, 175 |
| 170 | `[0, 13, 0, 2139095040]` | [ADDI](#p1-addi) [R13](#r13), [R0](#r0), 2139095040 |
| 171 | `[11, 9, 7, 13]` | [XOR](#p1-xor) [R9](#r9), [R7](#r7), [R13](#r13) |
| 172 | `[3, 9, 1, 176]` | [BR](#p1-br) [R9](#r9), 1, 176 |
| 173 | `[11, 9, 8, 13]` | [XOR](#p1-xor) [R9](#r9), [R8](#r8), [R13](#r13) |
| 174 | `[3, 9, 1, 176]` | [BR](#p1-br) [R9](#r9), 1, 176 |
| 175 | `[5, 1]` | [JREG](#p1-jreg) [R1](#r1) |
| 176 | `[11, 4, 5, 6]` | [XOR](#p1-xor) [R4](#r4), [R5](#r5), [R6](#r6) |
| 177 | `[9, 4, 4, 12]` | [AND](#p1-and) [R4](#r4), [R4](#r4), [R12](#r12) |
| 178 | `[11, 9, 7, 13]` | [XOR](#p1-xor) [R9](#r9), [R7](#r7), [R13](#r13) |
| 179 | `[3, 9, 0, 237]` | [BR](#p1-br) [R9](#r9), 0, 237 |
| 180 | `[3, 8, 0, 237]` | [BR](#p1-br) [R8](#r8), 0, 237 |
| 181 | `[3, 7, 0, 175]` | [BR](#p1-br) [R7](#r7), 0, 175 |
| 182 | `[0, 12, 0, 2139095040]` | [ADDI](#p1-addi) [R12](#r12), [R0](#r0), 2139095040 |
| 183 | `[11, 9, 8, 12]` | [XOR](#p1-xor) [R9](#r9), [R8](#r8), [R12](#r12) |
| 184 | `[3, 9, 0, 175]` | [BR](#p1-br) [R9](#r9), 0, 175 |
| 185 | `[0, 12, 0, 8388608]` | [ADDI](#p1-addi) [R12](#r12), [R0](#r0), 8388608 |
| 186 | `[0, 13, 12, -1]` | [ADDI](#p1-addi) [R13](#r13), [R12](#r12), -1 |
| 187 | `[2, 7, 7, 23]` | [SRLI](#p1-srli) [R7](#r7), [R7](#r7), 23 |
| 188 | `[9, 6, 6, 13]` | [AND](#p1-and) [R6](#r6), [R6](#r6), [R13](#r13) |
| 189 | `[3, 7, 0, 192]` | [BR](#p1-br) [R7](#r7), 0, 192 |
| 190 | `[10, 12, 6, 12]` | [OR](#p1-or) [R12](#r12), [R6](#r6), [R12](#r12) |
| 191 | `[4, 0, 199]` | [LINK](#p1-link) [R0](#r0), 199 |
| 192 | `[0, 7, 0, 1]` | [ADDI](#p1-addi) [R7](#r7), [R0](#r0), 1 |
| 193 | `[16, 12, 6, 1]` | [SLLI](#p1-slli) [R12](#r12), [R6](#r6), 1 |
| 194 | `[16, 14, 6, 9]` | [SLLI](#p1-slli) [R14](#r14), [R6](#r6), 9 |
| 195 | `[0, 7, 7, -1]` | [ADDI](#p1-addi) [R7](#r7), [R7](#r7), -1 |
| 196 | `[0, 6, 12, 0]` | [ADDI](#p1-addi) [R6](#r6), [R12](#r12), 0 |
| 197 | `[2, 9, 14, 31]` | [SRLI](#p1-srli) [R9](#r9), [R14](#r14), 31 |
| 198 | `[3, 9, 0, 193]` | [BR](#p1-br) [R9](#r9), 0, 193 |
| 199 | `[2, 6, 8, 23]` | [SRLI](#p1-srli) [R6](#r6), [R8](#r8), 23 |
| 200 | `[9, 8, 5, 13]` | [AND](#p1-and) [R8](#r8), [R5](#r5), [R13](#r13) |
| 201 | `[3, 6, 0, 205]` | [BR](#p1-br) [R6](#r6), 0, 205 |
| 202 | `[0, 5, 0, 8388608]` | [ADDI](#p1-addi) [R5](#r5), [R0](#r0), 8388608 |
| 203 | `[10, 5, 8, 5]` | [OR](#p1-or) [R5](#r5), [R8](#r8), [R5](#r5) |
| 204 | `[4, 0, 212]` | [LINK](#p1-link) [R0](#r0), 212 |
| 205 | `[0, 6, 0, 1]` | [ADDI](#p1-addi) [R6](#r6), [R0](#r0), 1 |
| 206 | `[16, 5, 8, 1]` | [SLLI](#p1-slli) [R5](#r5), [R8](#r8), 1 |
| 207 | `[16, 13, 8, 9]` | [SLLI](#p1-slli) [R13](#r13), [R8](#r8), 9 |
| 208 | `[0, 6, 6, -1]` | [ADDI](#p1-addi) [R6](#r6), [R6](#r6), -1 |
| 209 | `[0, 8, 5, 0]` | [ADDI](#p1-addi) [R8](#r8), [R5](#r5), 0 |
| 210 | `[2, 9, 13, 31]` | [SRLI](#p1-srli) [R9](#r9), [R13](#r13), 31 |
| 211 | `[3, 9, 0, 206]` | [BR](#p1-br) [R9](#r9), 0, 206 |
| 212 | `[0, 13, 0, 0]` | [ADDI](#p1-addi) [R13](#r13), [R0](#r0), 0 |
| 213 | `[17, 8, 12, 5]` | [SLTU](#p1-sltu) [R8](#r8), [R12](#r12), [R5](#r5) |
| 214 | `[14, 12, 12, 8]` | [SLL](#p1-sll) [R12](#r12), [R12](#r12), [R8](#r8) |
| 215 | `[12, 8, 8, 127]` | [XORI](#p1-xori) [R8](#r8), [R8](#r8), 127 |
| 216 | `[0, 14, 0, 27]` | [ADDI](#p1-addi) [R14](#r14), [R0](#r0), 27 |
| 217 | `[16, 13, 13, 1]` | [SLLI](#p1-slli) [R13](#r13), [R13](#r13), 1 |
| 218 | `[17, 15, 12, 5]` | [SLTU](#p1-sltu) [R15](#r15), [R12](#r12), [R5](#r5) |
| 219 | `[12, 16, 15, 1]` | [XORI](#p1-xori) [R16](#r16), [R15](#r15), 1 |
| 220 | `[0, 15, 15, -1]` | [ADDI](#p1-addi) [R15](#r15), [R15](#r15), -1 |
| 221 | `[9, 15, 15, 5]` | [AND](#p1-and) [R15](#r15), [R15](#r15), [R5](#r5) |
| 222 | `[8, 12, 12, 15]` | [SUB](#p1-sub) [R12](#r12), [R12](#r12), [R15](#r15) |
| 223 | `[10, 13, 13, 16]` | [OR](#p1-or) [R13](#r13), [R13](#r13), [R16](#r16) |
| 224 | `[0, 14, 14, -1]` | [ADDI](#p1-addi) [R14](#r14), [R14](#r14), -1 |
| 225 | `[16, 12, 12, 1]` | [SLLI](#p1-slli) [R12](#r12), [R12](#r12), 1 |
| 226 | `[3, 14, 1, 217]` | [BR](#p1-br) [R14](#r14), 1, 217 |
| 227 | `[8, 6, 7, 6]` | [SUB](#p1-sub) [R6](#r6), [R7](#r7), [R6](#r6) |
| 228 | `[20, 6, 6, 8]` | [ADD](#p1-add) [R6](#r6), [R6](#r6), [R8](#r8) |
| 229 | `[19, 5, 12, 0]` | [SNEZ](#p1-snez) [R5](#r5), [R12](#r12), 0 |
| 230 | `[10, 5, 13, 5]` | [OR](#p1-or) [R5](#r5), [R13](#r13), [R5](#r5) |
| 231 | `[3, 6, 0, 240]` | [BR](#p1-br) [R6](#r6), 0, 240 |
| 232 | `[2, 9, 6, 31]` | [SRLI](#p1-srli) [R9](#r9), [R6](#r6), 31 |
| 233 | `[3, 9, 1, 240]` | [BR](#p1-br) [R9](#r9), 1, 240 |
| 234 | `[0, 7, 0, 255]` | [ADDI](#p1-addi) [R7](#r7), [R0](#r0), 255 |
| 235 | `[17, 9, 6, 7]` | [SLTU](#p1-sltu) [R9](#r9), [R6](#r6), [R7](#r7) |
| 236 | `[3, 9, 1, 275]` | [BR](#p1-br) [R9](#r9), 1, 275 |
| 237 | `[0, 5, 0, 2139095040]` | [ADDI](#p1-addi) [R5](#r5), [R0](#r0), 2139095040 |
| 238 | `[10, 4, 4, 5]` | [OR](#p1-or) [R4](#r4), [R4](#r4), [R5](#r5) |
| 239 | `[5, 1]` | [JREG](#p1-jreg) [R1](#r1) |
| 240 | `[0, 7, 0, 1]` | [ADDI](#p1-addi) [R7](#r7), [R0](#r0), 1 |
| 241 | `[8, 7, 7, 6]` | [SUB](#p1-sub) [R7](#r7), [R7](#r7), [R6](#r6) |
| 242 | `[0, 8, 0, 64]` | [ADDI](#p1-addi) [R8](#r8), [R0](#r0), 64 |
| 243 | `[17, 9, 7, 8]` | [SLTU](#p1-sltu) [R9](#r9), [R7](#r7), [R8](#r8) |
| 244 | `[3, 9, 1, 247]` | [BR](#p1-br) [R9](#r9), 1, 247 |
| 245 | `[19, 5, 5, 0]` | [SNEZ](#p1-snez) [R5](#r5), [R5](#r5), 0 |
| 246 | `[4, 0, 274]` | [LINK](#p1-link) [R0](#r0), 274 |
| 247 | `[15, 8, 5, 7]` | [SRL](#p1-srl) [R8](#r8), [R5](#r5), [R7](#r7) |
| 248 | `[0, 7, 7, -32]` | [ADDI](#p1-addi) [R7](#r7), [R7](#r7), -32 |
| 249 | `[2, 9, 7, 31]` | [SRLI](#p1-srli) [R9](#r9), [R7](#r7), 31 |
| 250 | `[8, 9, 0, 9]` | [SUB](#p1-sub) [R9](#r9), [R0](#r0), [R9](#r9) |
| 251 | `[16, 9, 9, 1]` | [SLLI](#p1-slli) [R9](#r9), [R9](#r9), 1 |
| 252 | `[2, 7, 7, 31]` | [SRLI](#p1-srli) [R7](#r7), [R7](#r7), 31 |
| 253 | `[10, 7, 7, 9]` | [OR](#p1-or) [R7](#r7), [R7](#r7), [R9](#r9) |
| 254 | `[9, 7, 7, 8]` | [AND](#p1-and) [R7](#r7), [R7](#r7), [R8](#r8) |
| 255 | `[0, 8, 6, 31]` | [ADDI](#p1-addi) [R8](#r8), [R6](#r6), 31 |
| 256 | `[0, 12, 6, 63]` | [ADDI](#p1-addi) [R12](#r12), [R6](#r6), 63 |
| 257 | `[2, 9, 8, 31]` | [SRLI](#p1-srli) [R9](#r9), [R8](#r8), 31 |
| 258 | `[3, 9, 1, 261]` | [BR](#p1-br) [R9](#r9), 1, 261 |
| 259 | `[14, 6, 5, 8]` | [SLL](#p1-sll) [R6](#r6), [R5](#r5), [R8](#r8) |
| 260 | `[4, 0, 264]` | [LINK](#p1-link) [R0](#r0), 264 |
| 261 | `[8, 6, 0, 6]` | [SUB](#p1-sub) [R6](#r6), [R0](#r0), [R6](#r6) |
| 262 | `[2, 13, 5, 1]` | [SRLI](#p1-srli) [R13](#r13), [R5](#r5), 1 |
| 263 | `[15, 6, 13, 6]` | [SRL](#p1-srl) [R6](#r6), [R13](#r13), [R6](#r6) |
| 264 | `[14, 5, 5, 12]` | [SLL](#p1-sll) [R5](#r5), [R5](#r5), [R12](#r12) |
| 265 | `[2, 9, 8, 31]` | [SRLI](#p1-srli) [R9](#r9), [R8](#r8), 31 |
| 266 | `[8, 9, 0, 9]` | [SUB](#p1-sub) [R9](#r9), [R0](#r0), [R9](#r9) |
| 267 | `[16, 9, 9, 1]` | [SLLI](#p1-slli) [R9](#r9), [R9](#r9), 1 |
| 268 | `[2, 8, 8, 31]` | [SRLI](#p1-srli) [R8](#r8), [R8](#r8), 31 |
| 269 | `[10, 8, 8, 9]` | [OR](#p1-or) [R8](#r8), [R8](#r8), [R9](#r9) |
| 270 | `[9, 5, 8, 5]` | [AND](#p1-and) [R5](#r5), [R8](#r8), [R5](#r5) |
| 271 | `[10, 5, 5, 6]` | [OR](#p1-or) [R5](#r5), [R5](#r5), [R6](#r6) |
| 272 | `[19, 5, 5, 0]` | [SNEZ](#p1-snez) [R5](#r5), [R5](#r5), 0 |
| 273 | `[10, 5, 7, 5]` | [OR](#p1-or) [R5](#r5), [R7](#r7), [R5](#r5) |
| 274 | `[0, 6, 0, 1]` | [ADDI](#p1-addi) [R6](#r6), [R0](#r0), 1 |
| 275 | `[16, 6, 6, 23]` | [SLLI](#p1-slli) [R6](#r6), [R6](#r6), 23 |
| 276 | `[1, 7, 5, 7]` | [ANDI](#p1-andi) [R7](#r7), [R5](#r5), 7 |
| 277 | `[0, 9, 0, 5]` | [ADDI](#p1-addi) [R9](#r9), [R0](#r0), 5 |
| 278 | `[17, 7, 7, 9]` | [SLTU](#p1-sltu) [R7](#r7), [R7](#r7), [R9](#r9) |
| 279 | `[12, 7, 7, 1]` | [XORI](#p1-xori) [R7](#r7), [R7](#r7), 1 |
| 280 | `[1, 8, 5, 15]` | [ANDI](#p1-andi) [R8](#r8), [R5](#r5), 15 |
| 281 | `[0, 8, 8, -12]` | [ADDI](#p1-addi) [R8](#r8), [R8](#r8), -12 |
| 282 | `[18, 8, 8, 0]` | [SEQZ](#p1-seqz) [R8](#r8), [R8](#r8), 0 |
| 283 | `[10, 7, 7, 8]` | [OR](#p1-or) [R7](#r7), [R7](#r7), [R8](#r8) |
| 284 | `[2, 5, 5, 3]` | [SRLI](#p1-srli) [R5](#r5), [R5](#r5), 3 |
| 285 | `[20, 5, 5, 6]` | [ADD](#p1-add) [R5](#r5), [R5](#r5), [R6](#r6) |
| 286 | `[0, 6, 0, 4286578688]` | [ADDI](#p1-addi) [R6](#r6), [R0](#r0), 4286578688 |
| 287 | `[20, 5, 5, 6]` | [ADD](#p1-add) [R5](#r5), [R5](#r5), [R6](#r6) |
| 288 | `[20, 5, 5, 7]` | [ADD](#p1-add) [R5](#r5), [R5](#r5), [R7](#r7) |
| 289 | `[10, 4, 5, 4]` | [OR](#p1-or) [R4](#r4), [R5](#r5), [R4](#r4) |
| 290 | `[5, 1]` | [JREG](#p1-jreg) [R1](#r1) |
| 291 | `[0, 6, 4, 0]` | [ADDI](#p1-addi) [R6](#r6), [R4](#r4), 0 |
| 292 | `[0, 8, 0, 8388608]` | [ADDI](#p1-addi) [R8](#r8), [R0](#r0), 8388608 |
| 293 | `[0, 8, 8, -2]` | [ADDI](#p1-addi) [R8](#r8), [R8](#r8), -2 |
| 294 | `[0, 5, 0, 2147483648]` | [ADDI](#p1-addi) [R5](#r5), [R0](#r0), 2147483648 |
| 295 | `[9, 5, 4, 5]` | [AND](#p1-and) [R5](#r5), [R4](#r4), [R5](#r5) |
| 296 | `[16, 12, 4, 1]` | [SLLI](#p1-slli) [R12](#r12), [R4](#r4), 1 |
| 297 | `[2, 4, 12, 24]` | [SRLI](#p1-srli) [R4](#r4), [R12](#r12), 24 |
| 298 | `[0, 7, 8, 1]` | [ADDI](#p1-addi) [R7](#r7), [R8](#r8), 1 |
| 299 | `[0, 13, 0, 255]` | [ADDI](#p1-addi) [R13](#r13), [R0](#r0), 255 |
| 300 | `[9, 7, 6, 7]` | [AND](#p1-and) [R7](#r7), [R6](#r6), [R7](#r7) |
| 301 | `[11, 9, 4, 13]` | [XOR](#p1-xor) [R9](#r9), [R4](#r4), [R13](#r13) |
| 302 | `[3, 9, 1, 312]` | [BR](#p1-br) [R9](#r9), 1, 312 |
| 303 | `[16, 4, 6, 29]` | [SLLI](#p1-slli) [R4](#r4), [R6](#r6), 29 |
| 304 | `[2, 6, 6, 3]` | [SRLI](#p1-srli) [R6](#r6), [R6](#r6), 3 |
| 305 | `[19, 7, 7, 0]` | [SNEZ](#p1-snez) [R7](#r7), [R7](#r7), 0 |
| 306 | `[16, 7, 7, 19]` | [SLLI](#p1-slli) [R7](#r7), [R7](#r7), 19 |
| 307 | `[10, 5, 6, 5]` | [OR](#p1-or) [R5](#r5), [R6](#r6), [R5](#r5) |
| 308 | `[0, 6, 0, 2146435072]` | [ADDI](#p1-addi) [R6](#r6), [R0](#r0), 2146435072 |
| 309 | `[10, 5, 5, 6]` | [OR](#p1-or) [R5](#r5), [R5](#r5), [R6](#r6) |
| 310 | `[10, 5, 5, 7]` | [OR](#p1-or) [R5](#r5), [R5](#r5), [R7](#r7) |
| 311 | `[5, 1]` | [JREG](#p1-jreg) [R1](#r1) |
| 312 | `[3, 12, 0, 328]` | [BR](#p1-br) [R12](#r12), 0, 328 |
| 313 | `[3, 4, 1, 321]` | [BR](#p1-br) [R4](#r4), 1, 321 |
| 314 | `[0, 4, 0, 1]` | [ADDI](#p1-addi) [R4](#r4), [R0](#r0), 1 |
| 315 | `[16, 6, 7, 9]` | [SLLI](#p1-slli) [R6](#r6), [R7](#r7), 9 |
| 316 | `[16, 7, 7, 1]` | [SLLI](#p1-slli) [R7](#r7), [R7](#r7), 1 |
| 317 | `[0, 4, 4, -1]` | [ADDI](#p1-addi) [R4](#r4), [R4](#r4), -1 |
| 318 | `[2, 9, 6, 31]` | [SRLI](#p1-srli) [R9](#r9), [R6](#r6), 31 |
| 319 | `[3, 9, 0, 315]` | [BR](#p1-br) [R9](#r9), 0, 315 |
| 320 | `[9, 7, 7, 8]` | [AND](#p1-and) [R7](#r7), [R7](#r7), [R8](#r8) |
| 321 | `[0, 4, 4, 896]` | [ADDI](#p1-addi) [R4](#r4), [R4](#r4), 896 |
| 322 | `[16, 6, 4, 20]` | [SLLI](#p1-slli) [R6](#r6), [R4](#r4), 20 |
| 323 | `[16, 4, 7, 29]` | [SLLI](#p1-slli) [R4](#r4), [R7](#r7), 29 |
| 324 | `[2, 7, 7, 3]` | [SRLI](#p1-srli) [R7](#r7), [R7](#r7), 3 |
| 325 | `[10, 6, 6, 7]` | [OR](#p1-or) [R6](#r6), [R6](#r6), [R7](#r7) |
| 326 | `[10, 5, 6, 5]` | [OR](#p1-or) [R5](#r5), [R6](#r6), [R5](#r5) |
| 327 | `[5, 1]` | [JREG](#p1-jreg) [R1](#r1) |
| 328 | `[0, 4, 0, 0]` | [ADDI](#p1-addi) [R4](#r4), [R0](#r0), 0 |
| 329 | `[5, 1]` | [JREG](#p1-jreg) [R1](#r1) |
| 330 | `[0, 8, 5, 0]` | [ADDI](#p1-addi) [R8](#r8), [R5](#r5), 0 |
| 331 | `[0, 14, 0, 2147483648]` | [ADDI](#p1-addi) [R14](#r14), [R0](#r0), 2147483648 |
| 332 | `[0, 14, 14, -1]` | [ADDI](#p1-addi) [R14](#r14), [R14](#r14), -1 |
| 333 | `[9, 5, 5, 14]` | [AND](#p1-and) [R5](#r5), [R5](#r5), [R14](#r14) |
| 334 | `[9, 13, 7, 14]` | [AND](#p1-and) [R13](#r13), [R7](#r7), [R14](#r14) |
| 335 | `[0, 12, 4, 0]` | [ADDI](#p1-addi) [R12](#r12), [R4](#r4), 0 |
| 336 | `[11, 9, 5, 13]` | [XOR](#p1-xor) [R9](#r9), [R5](#r5), [R13](#r13) |
| 337 | `[3, 9, 0, 340]` | [BR](#p1-br) [R9](#r9), 0, 340 |
| 338 | `[17, 13, 5, 13]` | [SLTU](#p1-sltu) [R13](#r13), [R5](#r5), [R13](#r13) |
| 339 | `[4, 0, 341]` | [LINK](#p1-link) [R0](#r0), 341 |
| 340 | `[17, 13, 12, 6]` | [SLTU](#p1-sltu) [R13](#r13), [R12](#r12), [R6](#r6) |
| 341 | `[0, 16, 12, 0]` | [ADDI](#p1-addi) [R16](#r16), [R12](#r12), 0 |
| 342 | `[0, 15, 8, 0]` | [ADDI](#p1-addi) [R15](#r15), [R8](#r8), 0 |
| 343 | `[0, 4, 6, 0]` | [ADDI](#p1-addi) [R4](#r4), [R6](#r6), 0 |
| 344 | `[0, 5, 7, 0]` | [ADDI](#p1-addi) [R5](#r5), [R7](#r7), 0 |
| 345 | `[3, 13, 1, 350]` | [BR](#p1-br) [R13](#r13), 1, 350 |
| 346 | `[0, 16, 6, 0]` | [ADDI](#p1-addi) [R16](#r16), [R6](#r6), 0 |
| 347 | `[0, 15, 7, 0]` | [ADDI](#p1-addi) [R15](#r15), [R7](#r7), 0 |
| 348 | `[0, 4, 12, 0]` | [ADDI](#p1-addi) [R4](#r4), [R12](#r12), 0 |
| 349 | `[0, 5, 8, 0]` | [ADDI](#p1-addi) [R5](#r5), [R8](#r8), 0 |
| 350 | `[9, 18, 5, 14]` | [AND](#p1-and) [R18](#r18), [R5](#r5), [R14](#r14) |
| 351 | `[2, 13, 18, 20]` | [SRLI](#p1-srli) [R13](#r13), [R18](#r18), 20 |
| 352 | `[0, 19, 0, 2047]` | [ADDI](#p1-addi) [R19](#r19), [R0](#r0), 2047 |
| 353 | `[9, 17, 15, 14]` | [AND](#p1-and) [R17](#r17), [R15](#r15), [R14](#r14) |
| 354 | `[17, 9, 13, 19]` | [SLTU](#p1-sltu) [R9](#r9), [R13](#r13), [R19](#r19) |
| 355 | `[3, 9, 1, 374]` | [BR](#p1-br) [R9](#r9), 1, 374 |
| 356 | `[0, 6, 0, 2146435072]` | [ADDI](#p1-addi) [R6](#r6), [R0](#r0), 2146435072 |
| 357 | `[11, 12, 18, 6]` | [XOR](#p1-xor) [R12](#r12), [R18](#r18), [R6](#r6) |
| 358 | `[10, 12, 4, 12]` | [OR](#p1-or) [R12](#r12), [R4](#r4), [R12](#r12) |
| 359 | `[3, 12, 1, 411]` | [BR](#p1-br) [R12](#r12), 1, 411 |
| 360 | `[11, 6, 17, 6]` | [XOR](#p1-xor) [R6](#r6), [R17](#r17), [R6](#r6) |
| 361 | `[10, 6, 16, 6]` | [OR](#p1-or) [R6](#r6), [R16](#r16), [R6](#r6) |
| 362 | `[19, 6, 6, 0]` | [SNEZ](#p1-snez) [R6](#r6), [R6](#r6), 0 |
| 363 | `[11, 7, 7, 8]` | [XOR](#p1-xor) [R7](#r7), [R7](#r7), [R8](#r8) |
| 364 | `[12, 10, 7, 2147483648]` | [XORI](#p1-xori) [R10](#r10), [R7](#r7), 2147483648 |
| 365 | `[0, 9, 0, 2147483648]` | [ADDI](#p1-addi) [R9](#r9), [R0](#r0), 2147483648 |
| 366 | `[17, 7, 10, 9]` | [SLTU](#p1-sltu) [R7](#r7), [R10](#r10), [R9](#r9) |
| 367 | `[12, 7, 7, 1]` | [XORI](#p1-xori) [R7](#r7), [R7](#r7), 1 |
| 368 | `[10, 6, 7, 6]` | [OR](#p1-or) [R6](#r6), [R7](#r7), [R6](#r6) |
| 369 | `[3, 6, 1, 371]` | [BR](#p1-br) [R6](#r6), 1, 371 |
| 370 | `[0, 5, 0, 2146959360]` | [ADDI](#p1-addi) [R5](#r5), [R0](#r0), 2146959360 |
| 371 | `[8, 6, 0, 6]` | [SUB](#p1-sub) [R6](#r6), [R0](#r0), [R6](#r6) |
| 372 | `[9, 4, 6, 4]` | [AND](#p1-and) [R4](#r4), [R6](#r6), [R4](#r4) |
| 373 | `[5, 1]` | [JREG](#p1-jreg) [R1](#r1) |
| 374 | `[10, 19, 16, 17]` | [OR](#p1-or) [R19](#r19), [R16](#r16), [R17](#r17) |
| 375 | `[3, 19, 0, 414]` | [BR](#p1-br) [R19](#r19), 0, 414 |
| 376 | `[0, 6, 0, -1]` | [ADDI](#p1-addi) [R6](#r6), [R0](#r0), -1 |
| 377 | `[0, 6, 6, 1]` | [ADDI](#p1-addi) [R6](#r6), [R6](#r6), 1 |
| 378 | `[18, 12, 6, 0]` | [SEQZ](#p1-seqz) [R12](#r12), [R6](#r6), 0 |
| 379 | `[20, 12, 12, 14]` | [ADD](#p1-add) [R12](#r12), [R12](#r12), [R14](#r14) |
| 380 | `[19, 14, 13, 0]` | [SNEZ](#p1-snez) [R14](#r14), [R13](#r13), 0 |
| 381 | `[2, 20, 17, 20]` | [SRLI](#p1-srli) [R20](#r20), [R17](#r17), 20 |
| 382 | `[19, 6, 20, 0]` | [SNEZ](#p1-snez) [R6](#r6), [R20](#r20), 0 |
| 383 | `[0, 17, 0, 1048576]` | [ADDI](#p1-addi) [R17](#r17), [R0](#r0), 1048576 |
| 384 | `[0, 17, 17, -1]` | [ADDI](#p1-addi) [R17](#r17), [R17](#r17), -1 |
| 385 | `[9, 18, 5, 17]` | [AND](#p1-and) [R18](#r18), [R5](#r5), [R17](#r17) |
| 386 | `[9, 15, 15, 17]` | [AND](#p1-and) [R15](#r15), [R15](#r15), [R17](#r17) |
| 387 | `[16, 6, 6, 20]` | [SLLI](#p1-slli) [R6](#r6), [R6](#r6), 20 |
| 388 | `[10, 19, 6, 15]` | [OR](#p1-or) [R19](#r19), [R6](#r6), [R15](#r15) |
| 389 | `[18, 6, 13, 0]` | [SEQZ](#p1-seqz) [R6](#r6), [R13](#r13), 0 |
| 390 | `[20, 6, 13, 6]` | [ADD](#p1-add) [R6](#r6), [R13](#r13), [R6](#r6) |
| 391 | `[18, 15, 20, 0]` | [SEQZ](#p1-seqz) [R15](#r15), [R20](#r20), 0 |
| 392 | `[20, 20, 20, 15]` | [ADD](#p1-add) [R20](#r20), [R20](#r20), [R15](#r15) |
| 393 | `[16, 18, 18, 3]` | [SLLI](#p1-slli) [R18](#r18), [R18](#r18), 3 |
| 394 | `[16, 14, 14, 23]` | [SLLI](#p1-slli) [R14](#r14), [R14](#r14), 23 |
| 395 | `[10, 14, 14, 18]` | [OR](#p1-or) [R14](#r14), [R14](#r14), [R18](#r18) |
| 396 | `[2, 15, 4, 29]` | [SRLI](#p1-srli) [R15](#r15), [R4](#r4), 29 |
| 397 | `[16, 17, 19, 3]` | [SLLI](#p1-slli) [R17](#r17), [R19](#r19), 3 |
| 398 | `[2, 18, 16, 29]` | [SRLI](#p1-srli) [R18](#r18), [R16](#r16), 29 |
| 399 | `[10, 18, 17, 18]` | [OR](#p1-or) [R18](#r18), [R17](#r17), [R18](#r18) |
| 400 | `[16, 17, 16, 3]` | [SLLI](#p1-slli) [R17](#r17), [R16](#r16), 3 |
| 401 | `[11, 9, 6, 20]` | [XOR](#p1-xor) [R9](#r9), [R6](#r6), [R20](#r20) |
| 402 | `[3, 9, 0, 470]` | [BR](#p1-br) [R9](#r9), 0, 470 |
| 403 | `[8, 20, 6, 20]` | [SUB](#p1-sub) [R20](#r20), [R6](#r6), [R20](#r20) |
| 404 | `[0, 21, 0, 64]` | [ADDI](#p1-addi) [R21](#r21), [R0](#r0), 64 |
| 405 | `[17, 9, 20, 21]` | [SLTU](#p1-sltu) [R9](#r9), [R20](#r20), [R21](#r21) |
| 406 | `[3, 9, 1, 419]` | [BR](#p1-br) [R9](#r9), 1, 419 |
| 407 | `[0, 18, 0, 0]` | [ADDI](#p1-addi) [R18](#r18), [R0](#r0), 0 |
| 408 | `[10, 16, 16, 19]` | [OR](#p1-or) [R16](#r16), [R16](#r16), [R19](#r19) |
| 409 | `[19, 17, 16, 0]` | [SNEZ](#p1-snez) [R17](#r17), [R16](#r16), 0 |
| 410 | `[4, 0, 470]` | [LINK](#p1-link) [R0](#r0), 470 |
| 411 | `[0, 4, 0, 0]` | [ADDI](#p1-addi) [R4](#r4), [R0](#r0), 0 |
| 412 | `[0, 5, 0, 2146959360]` | [ADDI](#p1-addi) [R5](#r5), [R0](#r0), 2146959360 |
| 413 | `[5, 1]` | [JREG](#p1-jreg) [R1](#r1) |
| 414 | `[10, 13, 4, 18]` | [OR](#p1-or) [R13](#r13), [R4](#r4), [R18](#r18) |
| 415 | `[3, 13, 1, 539]` | [BR](#p1-br) [R13](#r13), 1, 539 |
| 416 | `[9, 4, 6, 12]` | [AND](#p1-and) [R4](#r4), [R6](#r6), [R12](#r12) |
| 417 | `[9, 5, 7, 8]` | [AND](#p1-and) [R5](#r5), [R7](#r7), [R8](#r8) |
| 418 | `[5, 1]` | [JREG](#p1-jreg) [R1](#r1) |
| 419 | `[0, 2, 2, -16]` | [ADDI](#p1-addi) [R2](#r2), [R2](#r2), -16 |
| 420 | `[7, 3, 2, 12]` | [SW](#p1-sw) [R3](#r3), [R2](#r2), 12 |
| 421 | `[7, 22, 2, 8]` | [SW](#p1-sw) [R22](#r22), [R2](#r2), 8 |
| 422 | `[7, 23, 2, 4]` | [SW](#p1-sw) [R23](#r23), [R2](#r2), 4 |
| 423 | `[7, 24, 2, 0]` | [SW](#p1-sw) [R24](#r24), [R2](#r2), 0 |
| 424 | `[0, 21, 20, -32]` | [ADDI](#p1-addi) [R21](#r21), [R20](#r20), -32 |
| 425 | `[15, 16, 18, 20]` | [SRL](#p1-srl) [R16](#r16), [R18](#r18), [R20](#r20) |
| 426 | `[2, 9, 21, 31]` | [SRLI](#p1-srli) [R9](#r9), [R21](#r21), 31 |
| 427 | `[3, 9, 1, 430]` | [BR](#p1-br) [R9](#r9), 1, 430 |
| 428 | `[0, 19, 16, 0]` | [ADDI](#p1-addi) [R19](#r19), [R16](#r16), 0 |
| 429 | `[4, 0, 435]` | [LINK](#p1-link) [R0](#r0), 435 |
| 430 | `[15, 19, 17, 20]` | [SRL](#p1-srl) [R19](#r19), [R17](#r17), [R20](#r20) |
| 431 | `[12, 3, 20, -1]` | [XORI](#p1-xori) [R3](#r3), [R20](#r20), -1 |
| 432 | `[16, 22, 18, 1]` | [SLLI](#p1-slli) [R22](#r22), [R18](#r18), 1 |
| 433 | `[14, 3, 22, 3]` | [SLL](#p1-sll) [R3](#r3), [R22](#r22), [R3](#r3) |
| 434 | `[10, 19, 19, 3]` | [OR](#p1-or) [R19](#r19), [R19](#r19), [R3](#r3) |
| 435 | `[2, 9, 21, 31]` | [SRLI](#p1-srli) [R9](#r9), [R21](#r21), 31 |
| 436 | `[8, 9, 0, 9]` | [SUB](#p1-sub) [R9](#r9), [R0](#r0), [R9](#r9) |
| 437 | `[16, 9, 9, 1]` | [SLLI](#p1-slli) [R9](#r9), [R9](#r9), 1 |
| 438 | `[2, 21, 21, 31]` | [SRLI](#p1-srli) [R21](#r21), [R21](#r21), 31 |
| 439 | `[10, 21, 21, 9]` | [OR](#p1-or) [R21](#r21), [R21](#r21), [R9](#r9) |
| 440 | `[8, 23, 0, 20]` | [SUB](#p1-sub) [R23](#r23), [R0](#r0), [R20](#r20) |
| 441 | `[0, 3, 0, 32]` | [ADDI](#p1-addi) [R3](#r3), [R0](#r0), 32 |
| 442 | `[8, 3, 3, 20]` | [SUB](#p1-sub) [R3](#r3), [R3](#r3), [R20](#r20) |
| 443 | `[14, 22, 17, 23]` | [SLL](#p1-sll) [R22](#r22), [R17](#r17), [R23](#r23) |
| 444 | `[2, 9, 3, 31]` | [SRLI](#p1-srli) [R9](#r9), [R3](#r3), 31 |
| 445 | `[3, 9, 1, 448]` | [BR](#p1-br) [R9](#r9), 1, 448 |
| 446 | `[0, 17, 22, 0]` | [ADDI](#p1-addi) [R17](#r17), [R22](#r22), 0 |
| 447 | `[4, 0, 455]` | [LINK](#p1-link) [R0](#r0), 455 |
| 448 | `[0, 24, 0, 64]` | [ADDI](#p1-addi) [R24](#r24), [R0](#r0), 64 |
| 449 | `[8, 20, 24, 20]` | [SUB](#p1-sub) [R20](#r20), [R24](#r24), [R20](#r20) |
| 450 | `[14, 18, 18, 23]` | [SLL](#p1-sll) [R18](#r18), [R18](#r18), [R23](#r23) |
| 451 | `[12, 20, 20, -1]` | [XORI](#p1-xori) [R20](#r20), [R20](#r20), -1 |
| 452 | `[2, 17, 17, 1]` | [SRLI](#p1-srli) [R17](#r17), [R17](#r17), 1 |
| 453 | `[15, 17, 17, 20]` | [SRL](#p1-srl) [R17](#r17), [R17](#r17), [R20](#r20) |
| 454 | `[10, 17, 18, 17]` | [OR](#p1-or) [R17](#r17), [R18](#r18), [R17](#r17) |
| 455 | `[9, 18, 21, 16]` | [AND](#p1-and) [R18](#r18), [R21](#r21), [R16](#r16) |
| 456 | `[2, 9, 3, 31]` | [SRLI](#p1-srli) [R9](#r9), [R3](#r3), 31 |
| 457 | `[8, 9, 0, 9]` | [SUB](#p1-sub) [R9](#r9), [R0](#r0), [R9](#r9) |
| 458 | `[16, 9, 9, 1]` | [SLLI](#p1-slli) [R9](#r9), [R9](#r9), 1 |
| 459 | `[2, 3, 3, 31]` | [SRLI](#p1-srli) [R3](#r3), [R3](#r3), 31 |
| 460 | `[10, 3, 3, 9]` | [OR](#p1-or) [R3](#r3), [R3](#r3), [R9](#r9) |
| 461 | `[9, 3, 3, 22]` | [AND](#p1-and) [R3](#r3), [R3](#r3), [R22](#r22) |
| 462 | `[10, 16, 3, 17]` | [OR](#p1-or) [R16](#r16), [R3](#r3), [R17](#r17) |
| 463 | `[19, 16, 16, 0]` | [SNEZ](#p1-snez) [R16](#r16), [R16](#r16), 0 |
| 464 | `[10, 17, 19, 16]` | [OR](#p1-or) [R17](#r17), [R19](#r19), [R16](#r16) |
| 465 | `[6, 3, 2, 12]` | [LW](#p1-lw) [R3](#r3), [R2](#r2), 12 |
| 466 | `[6, 22, 2, 8]` | [LW](#p1-lw) [R22](#r22), [R2](#r2), 8 |
| 467 | `[6, 23, 2, 4]` | [LW](#p1-lw) [R23](#r23), [R2](#r2), 4 |
| 468 | `[6, 24, 2, 0]` | [LW](#p1-lw) [R24](#r24), [R2](#r2), 0 |
| 469 | `[0, 2, 2, 16]` | [ADDI](#p1-addi) [R2](#r2), [R2](#r2), 16 |
| 470 | `[9, 5, 5, 12]` | [AND](#p1-and) [R5](#r5), [R5](#r5), [R12](#r12) |
| 471 | `[10, 12, 14, 15]` | [OR](#p1-or) [R12](#r12), [R14](#r14), [R15](#r15) |
| 472 | `[11, 7, 7, 8]` | [XOR](#p1-xor) [R7](#r7), [R7](#r7), [R8](#r8) |
| 473 | `[16, 4, 4, 3]` | [SLLI](#p1-slli) [R4](#r4), [R4](#r4), 3 |
| 474 | `[2, 9, 7, 31]` | [SRLI](#p1-srli) [R9](#r9), [R7](#r7), 31 |
| 475 | `[3, 9, 1, 497]` | [BR](#p1-br) [R9](#r9), 1, 497 |
| 476 | `[20, 4, 17, 4]` | [ADD](#p1-add) [R4](#r4), [R17](#r17), [R4](#r4) |
| 477 | `[17, 7, 4, 17]` | [SLTU](#p1-sltu) [R7](#r7), [R4](#r4), [R17](#r17) |
| 478 | `[20, 12, 18, 12]` | [ADD](#p1-add) [R12](#r12), [R18](#r18), [R12](#r12) |
| 479 | `[20, 7, 12, 7]` | [ADD](#p1-add) [R7](#r7), [R12](#r12), [R7](#r7) |
| 480 | `[2, 8, 7, 24]` | [SRLI](#p1-srli) [R8](#r8), [R7](#r7), 24 |
| 481 | `[3, 8, 0, 520]` | [BR](#p1-br) [R8](#r8), 0, 520 |
| 482 | `[2, 4, 4, 1]` | [SRLI](#p1-srli) [R4](#r4), [R4](#r4), 1 |
| 483 | `[16, 12, 7, 31]` | [SLLI](#p1-slli) [R12](#r12), [R7](#r7), 31 |
| 484 | `[2, 8, 7, 1]` | [SRLI](#p1-srli) [R8](#r8), [R7](#r7), 1 |
| 485 | `[1, 7, 17, 1]` | [ANDI](#p1-andi) [R7](#r7), [R17](#r17), 1 |
| 486 | `[10, 4, 4, 7]` | [OR](#p1-or) [R4](#r4), [R4](#r4), [R7](#r7) |
| 487 | `[10, 4, 4, 12]` | [OR](#p1-or) [R4](#r4), [R4](#r4), [R12](#r12) |
| 488 | `[0, 6, 6, 1]` | [ADDI](#p1-addi) [R6](#r6), [R6](#r6), 1 |
| 489 | `[0, 12, 0, 2047]` | [ADDI](#p1-addi) [R12](#r12), [R0](#r0), 2047 |
| 490 | `[0, 7, 8, 0]` | [ADDI](#p1-addi) [R7](#r7), [R8](#r8), 0 |
| 491 | `[17, 9, 6, 12]` | [SLTU](#p1-sltu) [R9](#r9), [R6](#r6), [R12](#r12) |
| 492 | `[3, 9, 1, 520]` | [BR](#p1-br) [R9](#r9), 1, 520 |
| 493 | `[0, 4, 0, 0]` | [ADDI](#p1-addi) [R4](#r4), [R0](#r0), 0 |
| 494 | `[0, 6, 0, 2146435072]` | [ADDI](#p1-addi) [R6](#r6), [R0](#r0), 2146435072 |
| 495 | `[10, 5, 5, 6]` | [OR](#p1-or) [R5](#r5), [R5](#r5), [R6](#r6) |
| 496 | `[5, 1]` | [JREG](#p1-jreg) [R1](#r1) |
| 497 | `[17, 7, 4, 17]` | [SLTU](#p1-sltu) [R7](#r7), [R4](#r4), [R17](#r17) |
| 498 | `[8, 8, 12, 18]` | [SUB](#p1-sub) [R8](#r8), [R12](#r12), [R18](#r18) |
| 499 | `[8, 7, 8, 7]` | [SUB](#p1-sub) [R7](#r7), [R8](#r8), [R7](#r7) |
| 500 | `[8, 4, 4, 17]` | [SUB](#p1-sub) [R4](#r4), [R4](#r4), [R17](#r17) |
| 501 | `[10, 8, 4, 7]` | [OR](#p1-or) [R8](#r8), [R4](#r4), [R7](#r7) |
| 502 | `[3, 8, 0, 540]` | [BR](#p1-br) [R8](#r8), 0, 540 |
| 503 | `[0, 8, 0, 2]` | [ADDI](#p1-addi) [R8](#r8), [R0](#r0), 2 |
| 504 | `[17, 9, 13, 8]` | [SLTU](#p1-sltu) [R9](#r9), [R13](#r13), [R8](#r8) |
| 505 | `[3, 9, 1, 520]` | [BR](#p1-br) [R9](#r9), 1, 520 |
| 506 | `[2, 8, 7, 23]` | [SRLI](#p1-srli) [R8](#r8), [R7](#r7), 23 |
| 507 | `[3, 8, 1, 520]` | [BR](#p1-br) [R8](#r8), 1, 520 |
| 508 | `[0, 12, 0, 2]` | [ADDI](#p1-addi) [R12](#r12), [R0](#r0), 2 |
| 509 | `[2, 8, 4, 31]` | [SRLI](#p1-srli) [R8](#r8), [R4](#r4), 31 |
| 510 | `[16, 13, 7, 1]` | [SLLI](#p1-slli) [R13](#r13), [R7](#r7), 1 |
| 511 | `[10, 8, 13, 8]` | [OR](#p1-or) [R8](#r8), [R13](#r13), [R8](#r8) |
| 512 | `[0, 6, 6, -1]` | [ADDI](#p1-addi) [R6](#r6), [R6](#r6), -1 |
| 513 | `[16, 4, 4, 1]` | [SLLI](#p1-slli) [R4](#r4), [R4](#r4), 1 |
| 514 | `[17, 9, 6, 12]` | [SLTU](#p1-sltu) [R9](#r9), [R6](#r6), [R12](#r12) |
| 515 | `[3, 9, 1, 489]` | [BR](#p1-br) [R9](#r9), 1, 489 |
| 516 | `[2, 13, 7, 22]` | [SRLI](#p1-srli) [R13](#r13), [R7](#r7), 22 |
| 517 | `[0, 7, 8, 0]` | [ADDI](#p1-addi) [R7](#r7), [R8](#r8), 0 |
| 518 | `[3, 13, 0, 509]` | [BR](#p1-br) [R13](#r13), 0, 509 |
| 519 | `[4, 0, 489]` | [LINK](#p1-link) [R0](#r0), 489 |
| 520 | `[0, 6, 6, -1]` | [ADDI](#p1-addi) [R6](#r6), [R6](#r6), -1 |
| 521 | `[16, 6, 6, 20]` | [SLLI](#p1-slli) [R6](#r6), [R6](#r6), 20 |
| 522 | `[1, 12, 4, 7]` | [ANDI](#p1-andi) [R12](#r12), [R4](#r4), 7 |
| 523 | `[0, 8, 0, 1]` | [ADDI](#p1-addi) [R8](#r8), [R0](#r0), 1 |
| 524 | `[0, 13, 0, 4]` | [ADDI](#p1-addi) [R13](#r13), [R0](#r0), 4 |
| 525 | `[2, 4, 4, 3]` | [SRLI](#p1-srli) [R4](#r4), [R4](#r4), 3 |
| 526 | `[17, 9, 13, 12]` | [SLTU](#p1-sltu) [R9](#r9), [R13](#r13), [R12](#r12) |
| 527 | `[3, 9, 1, 531]` | [BR](#p1-br) [R9](#r9), 1, 531 |
| 528 | `[0, 12, 12, -4]` | [ADDI](#p1-addi) [R12](#r12), [R12](#r12), -4 |
| 529 | `[18, 8, 12, 0]` | [SEQZ](#p1-seqz) [R8](#r8), [R12](#r12), 0 |
| 530 | `[9, 8, 4, 8]` | [AND](#p1-and) [R8](#r8), [R4](#r4), [R8](#r8) |
| 531 | `[16, 12, 7, 29]` | [SLLI](#p1-slli) [R12](#r12), [R7](#r7), 29 |
| 532 | `[10, 12, 4, 12]` | [OR](#p1-or) [R12](#r12), [R4](#r4), [R12](#r12) |
| 533 | `[2, 7, 7, 3]` | [SRLI](#p1-srli) [R7](#r7), [R7](#r7), 3 |
| 534 | `[20, 6, 6, 7]` | [ADD](#p1-add) [R6](#r6), [R6](#r6), [R7](#r7) |
| 535 | `[20, 4, 12, 8]` | [ADD](#p1-add) [R4](#r4), [R12](#r12), [R8](#r8) |
| 536 | `[17, 7, 4, 12]` | [SLTU](#p1-sltu) [R7](#r7), [R4](#r4), [R12](#r12) |
| 537 | `[20, 6, 6, 7]` | [ADD](#p1-add) [R6](#r6), [R6](#r6), [R7](#r7) |
| 538 | `[10, 5, 6, 5]` | [OR](#p1-or) [R5](#r5), [R6](#r6), [R5](#r5) |
| 539 | `[5, 1]` | [JREG](#p1-jreg) [R1](#r1) |
| 540 | `[0, 4, 0, 0]` | [ADDI](#p1-addi) [R4](#r4), [R0](#r0), 0 |
| 541 | `[0, 5, 0, 0]` | [ADDI](#p1-addi) [R5](#r5), [R0](#r0), 0 |
| 542 | `[5, 1]` | [JREG](#p1-jreg) [R1](#r1) |
| 543 | `[0, 6, 4, 0]` | [ADDI](#p1-addi) [R6](#r6), [R4](#r4), 0 |
| 544 | `[0, 4, 0, 0]` | [ADDI](#p1-addi) [R4](#r4), [R0](#r0), 0 |
| 545 | `[2, 9, 5, 31]` | [SRLI](#p1-srli) [R9](#r9), [R5](#r5), 31 |
| 546 | `[3, 9, 1, 571]` | [BR](#p1-br) [R9](#r9), 1, 571 |
| 547 | `[16, 7, 5, 1]` | [SLLI](#p1-slli) [R7](#r7), [R5](#r5), 1 |
| 548 | `[2, 7, 7, 21]` | [SRLI](#p1-srli) [R7](#r7), [R7](#r7), 21 |
| 549 | `[0, 8, 0, 1023]` | [ADDI](#p1-addi) [R8](#r8), [R0](#r0), 1023 |
| 550 | `[17, 9, 7, 8]` | [SLTU](#p1-sltu) [R9](#r9), [R7](#r7), [R8](#r8) |
| 551 | `[3, 9, 1, 571]` | [BR](#p1-br) [R9](#r9), 1, 571 |
| 552 | `[0, 8, 0, 1054]` | [ADDI](#p1-addi) [R8](#r8), [R0](#r0), 1054 |
| 553 | `[0, 4, 0, -1]` | [ADDI](#p1-addi) [R4](#r4), [R0](#r0), -1 |
| 554 | `[17, 9, 8, 7]` | [SLTU](#p1-sltu) [R9](#r9), [R8](#r8), [R7](#r7) |
| 555 | `[3, 9, 1, 571]` | [BR](#p1-br) [R9](#r9), 1, 571 |
| 556 | `[0, 4, 0, 1048576]` | [ADDI](#p1-addi) [R4](#r4), [R0](#r0), 1048576 |
| 557 | `[0, 8, 4, -1]` | [ADDI](#p1-addi) [R8](#r8), [R4](#r4), -1 |
| 558 | `[9, 5, 5, 8]` | [AND](#p1-and) [R5](#r5), [R5](#r5), [R8](#r8) |
| 559 | `[19, 4, 6, 0]` | [SNEZ](#p1-snez) [R4](#r4), [R6](#r6), 0 |
| 560 | `[20, 5, 5, 4]` | [ADD](#p1-add) [R5](#r5), [R5](#r5), [R4](#r4) |
| 561 | `[0, 4, 6, -1]` | [ADDI](#p1-addi) [R4](#r4), [R6](#r6), -1 |
| 562 | `[0, 4, 4, 1]` | [ADDI](#p1-addi) [R4](#r4), [R4](#r4), 1 |
| 563 | `[18, 6, 4, 0]` | [SEQZ](#p1-seqz) [R6](#r6), [R4](#r4), 0 |
| 564 | `[20, 8, 6, 8]` | [ADD](#p1-add) [R8](#r8), [R6](#r6), [R8](#r8) |
| 565 | `[0, 6, 0, 1043]` | [ADDI](#p1-addi) [R6](#r6), [R0](#r0), 1043 |
| 566 | `[8, 6, 6, 7]` | [SUB](#p1-sub) [R6](#r6), [R6](#r6), [R7](#r7) |
| 567 | `[20, 5, 5, 8]` | [ADD](#p1-add) [R5](#r5), [R5](#r5), [R8](#r8) |
| 568 | `[2, 9, 6, 31]` | [SRLI](#p1-srli) [R9](#r9), [R6](#r6), 31 |
| 569 | `[3, 9, 1, 572]` | [BR](#p1-br) [R9](#r9), 1, 572 |
| 570 | `[15, 4, 5, 6]` | [SRL](#p1-srl) [R4](#r4), [R5](#r5), [R6](#r6) |
| 571 | `[5, 1]` | [JREG](#p1-jreg) [R1](#r1) |
| 572 | `[0, 6, 0, 1075]` | [ADDI](#p1-addi) [R6](#r6), [R0](#r0), 1075 |
| 573 | `[8, 6, 6, 7]` | [SUB](#p1-sub) [R6](#r6), [R6](#r6), [R7](#r7) |
| 574 | `[12, 7, 6, -1]` | [XORI](#p1-xori) [R7](#r7), [R6](#r6), -1 |
| 575 | `[16, 5, 5, 1]` | [SLLI](#p1-slli) [R5](#r5), [R5](#r5), 1 |
| 576 | `[14, 5, 5, 7]` | [SLL](#p1-sll) [R5](#r5), [R5](#r5), [R7](#r7) |
| 577 | `[15, 4, 4, 6]` | [SRL](#p1-srl) [R4](#r4), [R4](#r4), [R6](#r6) |
| 578 | `[10, 4, 4, 5]` | [OR](#p1-or) [R4](#r4), [R4](#r4), [R5](#r5) |
| 579 | `[5, 1]` | [JREG](#p1-jreg) [R1](#r1) |

</details>

## Ports with MUL

<a id="32b-32r-27i-zoe"></a>**[32b-32r-27i-Zoe](#candidate-id)**. All data values are 32 bits wide. The [register layout](#regs) and [hardwired control](../../README.md#hardware-control-contract) apply here.

**One [test case](#cases) on this machine.** The [power program](../../examples/power.c) reads 3 and 5, then writes 243. This run takes 46 [executed instructions](#executed) and 242 [estimated clock ticks](#cycles).

[Opcode map](#opcode): 0 [ADDI](#p2-addi), 1 [ANDI](#p2-andi), 2 [SRLI](#p2-srli), 3 [BR](#p2-br), 4 [LINK](#p2-link), 5 [JREG](#p2-jreg), 6 [LW](#p2-lw), 7 [SW](#p2-sw), 8 [SUB](#p2-sub), 9 [AND](#p2-and), 10 [OR](#p2-or), 11 [XOR](#p2-xor), 12 [XORI](#p2-xori), 13 [ORI](#p2-ori), 14 [SLL](#p2-sll), 15 [SRL](#p2-srl), 16 [SLLI](#p2-slli), 17 [SLTU](#p2-sltu), 18 [SEQZ](#p2-seqz), 19 [SNEZ](#p2-snez), 20 [ADD](#p2-add), 21 [MUL](#p2-mul), 22 [MULH](#p2-mulh), 23 [DIVU](#p2-divu), 24 [REMU](#p2-remu), 25 [IN](#p2-in), 26 [OUT](#p2-out).

| [Opcode](#opcode) | Instruction and [operands](#operands) | What it does |
|---:|---|---|
| 0 | <a id="p2-addi"></a>`ADDI` [dst](#operands), [src](#operands), [constant](#operands) | Add the [constant](#operands) to [src](#operands) and store the low 32 bits in [dst](#operands). |
| 1 | <a id="p2-andi"></a>`ANDI` [dst](#operands), [src](#operands), [mask](#operands) | Keep the bits of [src](#operands) whose [mask](#operands) bits are 1. Store the result in [dst](#operands). |
| 2 | <a id="p2-srli"></a>`SRLI` [dst](#operands), [src](#operands), count | Shift [src](#operands) [right](#operands) by the stored count, filling from the [left](#operands) with zeros. |
| 3 | <a id="p2-br"></a>`BR` [src](#operands), test, [target](#operands) | Jump to the absolute instruction address [target](#operands) when [src](#operands) is zero (test 0) or nonzero (test 1). Otherwise continue to the next instruction. |
| 4 | <a id="p2-link"></a>`LINK` [dst](#operands), [target](#operands) | Save the address of the next instruction in [dst](#operands), then jump to [target](#operands). Using [R0](#r0) discards the saved address. |
| 5 | <a id="p2-jreg"></a>`JREG` [src](#operands) | Jump to the address in [src](#operands). Returning to the initial return address 0xFFFFFFFF ends the simulation. |
| 6 | <a id="p2-lw"></a>`LW` [dst](#operands), base, [offset](#operands) | Read one 32-bit [word](#size) at byte address base + [offset](#operands) into [dst](#operands). The address must be divisible by four. |
| 7 | <a id="p2-sw"></a>`SW` [src](#operands), base, [offset](#operands) | Write [src](#operands) as one 32-bit [word](#size) at byte address base + [offset](#operands). The address must be divisible by four. |
| 8 | <a id="p2-sub"></a>`SUB` [dst](#operands), [left](#operands), [right](#operands) | Subtract [right](#operands) from [left](#operands) and store the low 32 bits in [dst](#operands). |
| 9 | <a id="p2-and"></a>`AND` [dst](#operands), [left](#operands), [right](#operands) | Set each result bit when both corresponding input bits are 1. |
| 10 | <a id="p2-or"></a>`OR` [dst](#operands), [left](#operands), [right](#operands) | Set each result bit when either or both corresponding input bits are 1. |
| 11 | <a id="p2-xor"></a>`XOR` [dst](#operands), [left](#operands), [right](#operands) | Set each result bit when the corresponding input bits differ. |
| 12 | <a id="p2-xori"></a>`XORI` [dst](#operands), [src](#operands), [mask](#operands) | Flip the bits of [src](#operands) selected by the [constant](#operands) [mask](#operands). |
| 13 | <a id="p2-ori"></a>`ORI` [dst](#operands), [src](#operands), [mask](#operands) | Set the bits selected by the [constant](#operands) [mask](#operands) and keep the other bits of [src](#operands). |
| 14 | <a id="p2-sll"></a>`SLL` [dst](#operands), [src](#operands), [countReg](#operands) | Shift [src](#operands) [left](#operands), dropping bits above bit 31 and filling with zeros. The low five bits of [countReg](#operands) give the shift count. |
| 15 | <a id="p2-srl"></a>`SRL` [dst](#operands), [src](#operands), [countReg](#operands) | Shift [src](#operands) [right](#operands), filling with zeros. The low five bits of [countReg](#operands) give the shift count. |
| 16 | <a id="p2-slli"></a>`SLLI` [dst](#operands), [src](#operands), count | Shift [src](#operands) [left](#operands) by the stored count, filling with zeros and keeping the low 32 bits. |
| 17 | <a id="p2-sltu"></a>`SLTU` [dst](#operands), [left](#operands), [right](#operands) | Store 1 if [left](#operands) is smaller than [right](#operands) when both are read as unsigned integers. Otherwise store 0. |
| 18 | <a id="p2-seqz"></a>`SEQZ` [dst](#operands), [src](#operands), 0 | Store 1 if [src](#operands) is zero, or 0 otherwise. The trailing field is unused. |
| 19 | <a id="p2-snez"></a>`SNEZ` [dst](#operands), [src](#operands), 0 | Store 1 if [src](#operands) is nonzero, or 0 otherwise. The trailing field is unused. |
| 20 | <a id="p2-add"></a>`ADD` [dst](#operands), [left](#operands), [right](#operands) | Add both source [registers](#regs) and store the low 32 bits in [dst](#operands). |
| 21 | <a id="p2-mul"></a>`MUL` [dst](#operands), [left](#operands), [right](#operands) | Multiply both source [registers](#regs) and store the low 32 bits of their product. |
| 22 | <a id="p2-mulh"></a>`MULH` [dst](#operands), [left](#operands), [right](#operands) | Interpret both [registers](#regs) as signed 32-bit integers, multiply them and store bits 32–63 of the product. |
| 23 | <a id="p2-divu"></a>`DIVU` [dst](#operands), [left](#operands), [right](#operands) | Store the whole-number quotient of unsigned [left](#operands) divided by unsigned [right](#operands). A zero divisor produces 0xFFFFFFFF. |
| 24 | <a id="p2-remu"></a>`REMU` [dst](#operands), [left](#operands), [right](#operands) | Store the remainder of unsigned [left](#operands) divided by unsigned [right](#operands). A zero divisor returns [left](#operands). |
| 25 | <a id="p2-in"></a>`IN` [dst](#operands), [portReg](#operands) | Read the [device](#io) [port](#io) numbered by [portReg](#operands) into [dst](#operands). [Ports](#io) 0 and 1 supply the two inputs. |
| 26 | <a id="p2-out"></a>`OUT` [src](#operands), [portReg](#operands) | Send [src](#operands) to the [device](#io) [port](#io) numbered by [portReg](#operands). [Port](#io) 2 accepts the result. |

| Program | [Test cases](#cases) | [Start address](#start) ([entry PC](#start)) | [Program size](#size) ([words](#size)) | [Instructions executed across cases](#executed) | [Estimated clock ticks](#cycles) |
|---|---:|---:|---:|---:|---:|
| [examples/power.c](../../examples/power.c) | 6 | 16 | 34 | 280 | 1,456 |
| [examples/operators.c](../../examples/operators.c) | 13 | 0 | 93 | 1,167 | 3,767 |
| [examples/numeric.c](../../examples/numeric.c) | 13 | 0 | 586 | 33,833 | 35,384 |

<details>
<summary><a href="../../examples/power.c">examples/power.c</a> — 34 <a href="#size">words</a></summary>

| [PC](#start) | [Encoded word](#opcode) | [Assembly](#opcode) |
|---:|---|---|
| 0 | `[3, 5, 0, 14]` | [BR](#p2-br) [R5](#r5), 0, 14 |
| 1 | `[0, 6, 4, 0]` | [ADDI](#p2-addi) [R6](#r6), [R4](#r4), 0 |
| 2 | `[0, 4, 0, 1]` | [ADDI](#p2-addi) [R4](#r4), [R0](#r0), 1 |
| 3 | `[4, 0, 8]` | [LINK](#p2-link) [R0](#r0), 8 |
| 4 | `[21, 4, 7, 4]` | [MUL](#p2-mul) [R4](#r4), [R7](#r7), [R4](#r4) |
| 5 | `[2, 5, 5, 1]` | [SRLI](#p2-srli) [R5](#r5), [R5](#r5), 1 |
| 6 | `[21, 6, 6, 6]` | [MUL](#p2-mul) [R6](#r6), [R6](#r6), [R6](#r6) |
| 7 | `[3, 5, 0, 13]` | [BR](#p2-br) [R5](#r5), 0, 13 |
| 8 | `[1, 8, 5, 1]` | [ANDI](#p2-andi) [R8](#r8), [R5](#r5), 1 |
| 9 | `[0, 7, 6, 0]` | [ADDI](#p2-addi) [R7](#r7), [R6](#r6), 0 |
| 10 | `[3, 8, 1, 4]` | [BR](#p2-br) [R8](#r8), 1, 4 |
| 11 | `[0, 7, 0, 1]` | [ADDI](#p2-addi) [R7](#r7), [R0](#r0), 1 |
| 12 | `[4, 0, 4]` | [LINK](#p2-link) [R0](#r0), 4 |
| 13 | `[5, 1]` | [JREG](#p2-jreg) [R1](#r1) |
| 14 | `[0, 4, 0, 1]` | [ADDI](#p2-addi) [R4](#r4), [R0](#r0), 1 |
| 15 | `[5, 1]` | [JREG](#p2-jreg) [R1](#r1) |
| 16 | `[0, 2, 2, -16]` | [ADDI](#p2-addi) [R2](#r2), [R2](#r2), -16 |
| 17 | `[7, 1, 2, 12]` | [SW](#p2-sw) [R1](#r1), [R2](#r2), 12 |
| 18 | `[7, 3, 2, 8]` | [SW](#p2-sw) [R3](#r3), [R2](#r2), 8 |
| 19 | `[0, 4, 0, 0]` | [ADDI](#p2-addi) [R4](#r4), [R0](#r0), 0 |
| 20 | `[25, 4, 4]` | [IN](#p2-in) [R4](#r4), [R4](#r4) |
| 21 | `[0, 3, 4, 0]` | [ADDI](#p2-addi) [R3](#r3), [R4](#r4), 0 |
| 22 | `[0, 4, 0, 1]` | [ADDI](#p2-addi) [R4](#r4), [R0](#r0), 1 |
| 23 | `[25, 4, 4]` | [IN](#p2-in) [R4](#r4), [R4](#r4) |
| 24 | `[0, 5, 4, 0]` | [ADDI](#p2-addi) [R5](#r5), [R4](#r4), 0 |
| 25 | `[0, 4, 3, 0]` | [ADDI](#p2-addi) [R4](#r4), [R3](#r3), 0 |
| 26 | `[4, 1, 0]` | [LINK](#p2-link) [R1](#r1), 0 |
| 27 | `[0, 5, 4, 0]` | [ADDI](#p2-addi) [R5](#r5), [R4](#r4), 0 |
| 28 | `[0, 4, 0, 2]` | [ADDI](#p2-addi) [R4](#r4), [R0](#r0), 2 |
| 29 | `[26, 5, 4]` | [OUT](#p2-out) [R5](#r5), [R4](#r4) |
| 30 | `[6, 1, 2, 12]` | [LW](#p2-lw) [R1](#r1), [R2](#r2), 12 |
| 31 | `[6, 3, 2, 8]` | [LW](#p2-lw) [R3](#r3), [R2](#r2), 8 |
| 32 | `[0, 2, 2, 16]` | [ADDI](#p2-addi) [R2](#r2), [R2](#r2), 16 |
| 33 | `[5, 1]` | [JREG](#p2-jreg) [R1](#r1) |

</details>

<details>
<summary><a href="../../examples/operators.c">examples/operators.c</a> — 93 <a href="#size">words</a></summary>

| [PC](#start) | [Encoded word](#opcode) | [Assembly](#opcode) |
|---:|---|---|
| 0 | `[0, 2, 2, -16]` | [ADDI](#p2-addi) [R2](#r2), [R2](#r2), -16 |
| 1 | `[7, 1, 2, 12]` | [SW](#p2-sw) [R1](#r1), [R2](#r2), 12 |
| 2 | `[7, 3, 2, 8]` | [SW](#p2-sw) [R3](#r3), [R2](#r2), 8 |
| 3 | `[0, 4, 0, 0]` | [ADDI](#p2-addi) [R4](#r4), [R0](#r0), 0 |
| 4 | `[25, 4, 4]` | [IN](#p2-in) [R4](#r4), [R4](#r4) |
| 5 | `[0, 3, 4, 0]` | [ADDI](#p2-addi) [R3](#r3), [R4](#r4), 0 |
| 6 | `[0, 4, 0, 1]` | [ADDI](#p2-addi) [R4](#r4), [R0](#r0), 1 |
| 7 | `[25, 4, 4]` | [IN](#p2-in) [R4](#r4), [R4](#r4) |
| 8 | `[0, 5, 4, 0]` | [ADDI](#p2-addi) [R5](#r5), [R4](#r4), 0 |
| 9 | `[0, 4, 3, 0]` | [ADDI](#p2-addi) [R4](#r4), [R3](#r3), 0 |
| 10 | `[4, 1, 18]` | [LINK](#p2-link) [R1](#r1), 18 |
| 11 | `[0, 5, 4, 0]` | [ADDI](#p2-addi) [R5](#r5), [R4](#r4), 0 |
| 12 | `[0, 4, 0, 2]` | [ADDI](#p2-addi) [R4](#r4), [R0](#r0), 2 |
| 13 | `[26, 5, 4]` | [OUT](#p2-out) [R5](#r5), [R4](#r4) |
| 14 | `[6, 1, 2, 12]` | [LW](#p2-lw) [R1](#r1), [R2](#r2), 12 |
| 15 | `[6, 3, 2, 8]` | [LW](#p2-lw) [R3](#r3), [R2](#r2), 8 |
| 16 | `[0, 2, 2, 16]` | [ADDI](#p2-addi) [R2](#r2), [R2](#r2), 16 |
| 17 | `[5, 1]` | [JREG](#p2-jreg) [R1](#r1) |
| 18 | `[0, 2, 2, -16]` | [ADDI](#p2-addi) [R2](#r2), [R2](#r2), -16 |
| 19 | `[11, 12, 4, 5]` | [XOR](#p2-xor) [R12](#r12), [R4](#r4), [R5](#r5) |
| 20 | `[19, 13, 12, 0]` | [SNEZ](#p2-snez) [R13](#r13), [R12](#r12), 0 |
| 21 | `[17, 14, 4, 5]` | [SLTU](#p2-sltu) [R14](#r14), [R4](#r4), [R5](#r5) |
| 22 | `[12, 15, 14, 1]` | [XORI](#p2-xori) [R15](#r15), [R14](#r14), 1 |
| 23 | `[17, 16, 5, 4]` | [SLTU](#p2-sltu) [R16](#r16), [R5](#r5), [R4](#r4) |
| 24 | `[12, 17, 16, 1]` | [XORI](#p2-xori) [R17](#r17), [R16](#r16), 1 |
| 25 | `[7, 4, 2, 12]` | [SW](#p2-sw) [R4](#r4), [R2](#r2), 12 |
| 26 | `[7, 5, 2, 8]` | [SW](#p2-sw) [R5](#r5), [R2](#r2), 8 |
| 27 | `[6, 8, 2, 12]` | [LW](#p2-lw) [R8](#r8), [R2](#r2), 12 |
| 28 | `[6, 6, 2, 8]` | [LW](#p2-lw) [R6](#r6), [R2](#r2), 8 |
| 29 | `[13, 7, 5, 1]` | [ORI](#p2-ori) [R7](#r7), [R5](#r5), 1 |
| 30 | `[23, 18, 4, 7]` | [DIVU](#p2-divu) [R18](#r18), [R4](#r4), [R7](#r7) |
| 31 | `[21, 19, 18, 7]` | [MUL](#p2-mul) [R19](#r19), [R18](#r18), [R7](#r7) |
| 32 | `[8, 19, 4, 19]` | [SUB](#p2-sub) [R19](#r19), [R4](#r4), [R19](#r19) |
| 33 | `[20, 20, 5, 4]` | [ADD](#p2-add) [R20](#r20), [R5](#r5), [R4](#r4) |
| 34 | `[8, 21, 4, 5]` | [SUB](#p2-sub) [R21](#r21), [R4](#r4), [R5](#r5) |
| 35 | `[21, 20, 20, 21]` | [MUL](#p2-mul) [R20](#r20), [R20](#r20), [R21](#r21) |
| 36 | `[11, 18, 18, 20]` | [XOR](#p2-xor) [R18](#r18), [R18](#r18), [R20](#r20) |
| 37 | `[11, 18, 18, 19]` | [XOR](#p2-xor) [R18](#r18), [R18](#r18), [R19](#r19) |
| 38 | `[14, 19, 4, 5]` | [SLL](#p2-sll) [R19](#r19), [R4](#r4), [R5](#r5) |
| 39 | `[15, 20, 4, 5]` | [SRL](#p2-srl) [R20](#r20), [R4](#r4), [R5](#r5) |
| 40 | `[10, 19, 19, 20]` | [OR](#p2-or) [R19](#r19), [R19](#r19), [R20](#r20) |
| 41 | `[12, 20, 4, -1]` | [XORI](#p2-xori) [R20](#r20), [R4](#r4), -1 |
| 42 | `[9, 20, 20, 5]` | [AND](#p2-and) [R20](#r20), [R20](#r20), [R5](#r5) |
| 43 | `[8, 21, 0, 5]` | [SUB](#p2-sub) [R21](#r21), [R0](#r0), [R5](#r5) |
| 44 | `[10, 21, 21, 4]` | [OR](#p2-or) [R21](#r21), [R21](#r21), [R4](#r4) |
| 45 | `[11, 20, 20, 21]` | [XOR](#p2-xor) [R20](#r20), [R20](#r20), [R21](#r21) |
| 46 | `[20, 19, 19, 20]` | [ADD](#p2-add) [R19](#r19), [R19](#r19), [R20](#r20) |
| 47 | `[20, 18, 19, 18]` | [ADD](#p2-add) [R18](#r18), [R19](#r19), [R18](#r18) |
| 48 | `[16, 16, 16, 1]` | [SLLI](#p2-slli) [R16](#r16), [R16](#r16), 1 |
| 49 | `[10, 14, 16, 14]` | [OR](#p2-or) [R14](#r14), [R16](#r16), [R14](#r14) |
| 50 | `[16, 17, 17, 2]` | [SLLI](#p2-slli) [R17](#r17), [R17](#r17), 2 |
| 51 | `[10, 14, 14, 17]` | [OR](#p2-or) [R14](#r14), [R14](#r14), [R17](#r17) |
| 52 | `[16, 15, 15, 3]` | [SLLI](#p2-slli) [R15](#r15), [R15](#r15), 3 |
| 53 | `[10, 14, 14, 15]` | [OR](#p2-or) [R14](#r14), [R14](#r14), [R15](#r15) |
| 54 | `[11, 14, 18, 14]` | [XOR](#p2-xor) [R14](#r14), [R18](#r18), [R14](#r14) |
| 55 | `[18, 12, 12, 0]` | [SEQZ](#p2-seqz) [R12](#r12), [R12](#r12), 0 |
| 56 | `[16, 13, 13, 1]` | [SLLI](#p2-slli) [R13](#r13), [R13](#r13), 1 |
| 57 | `[10, 12, 13, 12]` | [OR](#p2-or) [R12](#r12), [R13](#r13), [R12](#r12) |
| 58 | `[20, 12, 14, 12]` | [ADD](#p2-add) [R12](#r12), [R14](#r14), [R12](#r12) |
| 59 | `[3, 4, 0, 62]` | [BR](#p2-br) [R4](#r4), 0, 62 |
| 60 | `[0, 8, 8, 1]` | [ADDI](#p2-addi) [R8](#r8), [R8](#r8), 1 |
| 61 | `[3, 8, 1, 65]` | [BR](#p2-br) [R8](#r8), 1, 65 |
| 62 | `[3, 5, 1, 66]` | [BR](#p2-br) [R5](#r5), 1, 66 |
| 63 | `[0, 6, 6, -1]` | [ADDI](#p2-addi) [R6](#r6), [R6](#r6), -1 |
| 64 | `[3, 6, 0, 66]` | [BR](#p2-br) [R6](#r6), 0, 66 |
| 65 | `[11, 12, 8, 12]` | [XOR](#p2-xor) [R12](#r12), [R8](#r8), [R12](#r12) |
| 66 | `[1, 13, 5, 31]` | [ANDI](#p2-andi) [R13](#r13), [R5](#r5), 31 |
| 67 | `[0, 14, 5, 0]` | [ADDI](#p2-addi) [R14](#r14), [R5](#r5), 0 |
| 68 | `[3, 4, 0, 70]` | [BR](#p2-br) [R4](#r4), 0, 70 |
| 69 | `[0, 14, 6, 0]` | [ADDI](#p2-addi) [R14](#r14), [R6](#r6), 0 |
| 70 | `[20, 12, 12, 14]` | [ADD](#p2-add) [R12](#r12), [R12](#r12), [R14](#r14) |
| 71 | `[8, 14, 5, 4]` | [SUB](#p2-sub) [R14](#r14), [R5](#r5), [R4](#r4) |
| 72 | `[20, 8, 14, 8]` | [ADD](#p2-add) [R8](#r8), [R14](#r14), [R8](#r8) |
| 73 | `[21, 8, 8, 7]` | [MUL](#p2-mul) [R8](#r8), [R8](#r8), [R7](#r7) |
| 74 | `[23, 7, 8, 7]` | [DIVU](#p2-divu) [R7](#r7), [R8](#r8), [R7](#r7) |
| 75 | `[13, 8, 4, 1]` | [ORI](#p2-ori) [R8](#r8), [R4](#r4), 1 |
| 76 | `[24, 7, 7, 8]` | [REMU](#p2-remu) [R7](#r7), [R7](#r7), [R8](#r8) |
| 77 | `[0, 8, 0, -1]` | [ADDI](#p2-addi) [R8](#r8), [R0](#r0), -1 |
| 78 | `[15, 8, 8, 13]` | [SRL](#p2-srl) [R8](#r8), [R8](#r8), [R13](#r13) |
| 79 | `[9, 4, 8, 4]` | [AND](#p2-and) [R4](#r4), [R8](#r8), [R4](#r4) |
| 80 | `[9, 4, 4, 7]` | [AND](#p2-and) [R4](#r4), [R4](#r4), [R7](#r7) |
| 81 | `[10, 4, 4, 5]` | [OR](#p2-or) [R4](#r4), [R4](#r4), [R5](#r5) |
| 82 | `[11, 4, 4, 6]` | [XOR](#p2-xor) [R4](#r4), [R4](#r4), [R6](#r6) |
| 83 | `[0, 7, 4, 1]` | [ADDI](#p2-addi) [R7](#r7), [R4](#r4), 1 |
| 84 | `[11, 6, 7, 6]` | [XOR](#p2-xor) [R6](#r6), [R7](#r7), [R6](#r6) |
| 85 | `[20, 6, 12, 6]` | [ADD](#p2-add) [R6](#r6), [R12](#r12), [R6](#r6) |
| 86 | `[16, 5, 5, 16]` | [SLLI](#p2-slli) [R5](#r5), [R5](#r5), 16 |
| 87 | `[2, 5, 5, 16]` | [SRLI](#p2-srli) [R5](#r5), [R5](#r5), 16 |
| 88 | `[11, 5, 6, 5]` | [XOR](#p2-xor) [R5](#r5), [R6](#r6), [R5](#r5) |
| 89 | `[20, 4, 4, 5]` | [ADD](#p2-add) [R4](#r4), [R4](#r4), [R5](#r5) |
| 90 | `[0, 4, 4, 13]` | [ADDI](#p2-addi) [R4](#r4), [R4](#r4), 13 |
| 91 | `[0, 2, 2, 16]` | [ADDI](#p2-addi) [R2](#r2), [R2](#r2), 16 |
| 92 | `[5, 1]` | [JREG](#p2-jreg) [R1](#r1) |

</details>

<details>
<summary><a href="../../examples/numeric.c">examples/numeric.c</a> — 586 <a href="#size">words</a></summary>

| [PC](#start) | [Encoded word](#opcode) | [Assembly](#opcode) |
|---:|---|---|
| 0 | `[0, 2, 2, -16]` | [ADDI](#p2-addi) [R2](#r2), [R2](#r2), -16 |
| 1 | `[7, 1, 2, 12]` | [SW](#p2-sw) [R1](#r1), [R2](#r2), 12 |
| 2 | `[7, 3, 2, 8]` | [SW](#p2-sw) [R3](#r3), [R2](#r2), 8 |
| 3 | `[0, 4, 0, 0]` | [ADDI](#p2-addi) [R4](#r4), [R0](#r0), 0 |
| 4 | `[25, 4, 4]` | [IN](#p2-in) [R4](#r4), [R4](#r4) |
| 5 | `[0, 3, 4, 0]` | [ADDI](#p2-addi) [R3](#r3), [R4](#r4), 0 |
| 6 | `[0, 4, 0, 1]` | [ADDI](#p2-addi) [R4](#r4), [R0](#r0), 1 |
| 7 | `[25, 4, 4]` | [IN](#p2-in) [R4](#r4), [R4](#r4) |
| 8 | `[0, 5, 4, 0]` | [ADDI](#p2-addi) [R5](#r5), [R4](#r4), 0 |
| 9 | `[0, 4, 3, 0]` | [ADDI](#p2-addi) [R4](#r4), [R3](#r3), 0 |
| 10 | `[4, 1, 18]` | [LINK](#p2-link) [R1](#r1), 18 |
| 11 | `[0, 5, 4, 0]` | [ADDI](#p2-addi) [R5](#r5), [R4](#r4), 0 |
| 12 | `[0, 4, 0, 2]` | [ADDI](#p2-addi) [R4](#r4), [R0](#r0), 2 |
| 13 | `[26, 5, 4]` | [OUT](#p2-out) [R5](#r5), [R4](#r4) |
| 14 | `[6, 1, 2, 12]` | [LW](#p2-lw) [R1](#r1), [R2](#r2), 12 |
| 15 | `[6, 3, 2, 8]` | [LW](#p2-lw) [R3](#r3), [R2](#r2), 8 |
| 16 | `[0, 2, 2, 16]` | [ADDI](#p2-addi) [R2](#r2), [R2](#r2), 16 |
| 17 | `[5, 1]` | [JREG](#p2-jreg) [R1](#r1) |
| 18 | `[0, 2, 2, -32]` | [ADDI](#p2-addi) [R2](#r2), [R2](#r2), -32 |
| 19 | `[7, 1, 2, 28]` | [SW](#p2-sw) [R1](#r1), [R2](#r2), 28 |
| 20 | `[7, 3, 2, 24]` | [SW](#p2-sw) [R3](#r3), [R2](#r2), 24 |
| 21 | `[7, 22, 2, 20]` | [SW](#p2-sw) [R22](#r22), [R2](#r2), 20 |
| 22 | `[7, 23, 2, 16]` | [SW](#p2-sw) [R23](#r23), [R2](#r2), 16 |
| 23 | `[7, 24, 2, 12]` | [SW](#p2-sw) [R24](#r24), [R2](#r2), 12 |
| 24 | `[7, 25, 2, 8]` | [SW](#p2-sw) [R25](#r25), [R2](#r2), 8 |
| 25 | `[0, 22, 5, 0]` | [ADDI](#p2-addi) [R22](#r22), [R5](#r5), 0 |
| 26 | `[0, 23, 4, 0]` | [ADDI](#p2-addi) [R23](#r23), [R4](#r4), 0 |
| 27 | `[0, 4, 0, 65536]` | [ADDI](#p2-addi) [R4](#r4), [R0](#r0), 65536 |
| 28 | `[0, 4, 4, -1]` | [ADDI](#p2-addi) [R4](#r4), [R4](#r4), -1 |
| 29 | `[9, 5, 23, 4]` | [AND](#p2-and) [R5](#r5), [R23](#r23), [R4](#r4) |
| 30 | `[0, 6, 0, 4294934528]` | [ADDI](#p2-addi) [R6](#r6), [R0](#r0), 4294934528 |
| 31 | `[20, 5, 5, 6]` | [ADD](#p2-add) [R5](#r5), [R5](#r5), [R6](#r6) |
| 32 | `[9, 4, 22, 4]` | [AND](#p2-and) [R4](#r4), [R22](#r22), [R4](#r4) |
| 33 | `[0, 24, 4, 1]` | [ADDI](#p2-addi) [R24](#r24), [R4](#r4), 1 |
| 34 | `[22, 4, 5, 24]` | [MULH](#p2-mulh) [R4](#r4), [R5](#r5), [R24](#r24) |
| 35 | `[21, 5, 5, 24]` | [MUL](#p2-mul) [R5](#r5), [R5](#r5), [R24](#r24) |
| 36 | `[0, 3, 5, 17]` | [ADDI](#p2-addi) [R3](#r3), [R5](#r5), 17 |
| 37 | `[17, 5, 3, 5]` | [SLTU](#p2-sltu) [R5](#r5), [R3](#r3), [R5](#r5) |
| 38 | `[20, 5, 4, 5]` | [ADD](#p2-add) [R5](#r5), [R4](#r4), [R5](#r5) |
| 39 | `[0, 4, 3, 0]` | [ADDI](#p2-addi) [R4](#r4), [R3](#r3), 0 |
| 40 | `[0, 6, 24, 0]` | [ADDI](#p2-addi) [R6](#r6), [R24](#r24), 0 |
| 41 | `[0, 7, 0, 0]` | [ADDI](#p2-addi) [R7](#r7), [R0](#r0), 0 |
| 42 | `[4, 1, 73]` | [LINK](#p2-link) [R1](#r1), 73 |
| 43 | `[0, 25, 4, 0]` | [ADDI](#p2-addi) [R25](#r25), [R4](#r4), 0 |
| 44 | `[21, 24, 4, 24]` | [MUL](#p2-mul) [R24](#r24), [R4](#r4), [R24](#r24) |
| 45 | `[1, 4, 23, 255]` | [ANDI](#p2-andi) [R4](#r4), [R23](#r23), 255 |
| 46 | `[4, 1, 135]` | [LINK](#p2-link) [R1](#r1), 135 |
| 47 | `[0, 23, 4, 0]` | [ADDI](#p2-addi) [R23](#r23), [R4](#r4), 0 |
| 48 | `[1, 4, 22, 15]` | [ANDI](#p2-andi) [R4](#r4), [R22](#r22), 15 |
| 49 | `[0, 4, 4, 1]` | [ADDI](#p2-addi) [R4](#r4), [R4](#r4), 1 |
| 50 | `[4, 1, 135]` | [LINK](#p2-link) [R1](#r1), 135 |
| 51 | `[0, 5, 4, 0]` | [ADDI](#p2-addi) [R5](#r5), [R4](#r4), 0 |
| 52 | `[0, 4, 23, 0]` | [ADDI](#p2-addi) [R4](#r4), [R23](#r23), 0 |
| 53 | `[4, 1, 162]` | [LINK](#p2-link) [R1](#r1), 162 |
| 54 | `[4, 1, 297]` | [LINK](#p2-link) [R1](#r1), 297 |
| 55 | `[0, 7, 0, 1073217536]` | [ADDI](#p2-addi) [R7](#r7), [R0](#r0), 1073217536 |
| 56 | `[0, 6, 0, 0]` | [ADDI](#p2-addi) [R6](#r6), [R0](#r0), 0 |
| 57 | `[4, 1, 336]` | [LINK](#p2-link) [R1](#r1), 336 |
| 58 | `[0, 6, 4, 0]` | [ADDI](#p2-addi) [R6](#r6), [R4](#r4), 0 |
| 59 | `[0, 7, 5, 0]` | [ADDI](#p2-addi) [R7](#r7), [R5](#r5), 0 |
| 60 | `[4, 1, 336]` | [LINK](#p2-link) [R1](#r1), 336 |
| 61 | `[20, 3, 3, 25]` | [ADD](#p2-add) [R3](#r3), [R3](#r3), [R25](#r25) |
| 62 | `[8, 3, 3, 24]` | [SUB](#p2-sub) [R3](#r3), [R3](#r3), [R24](#r24) |
| 63 | `[4, 1, 549]` | [LINK](#p2-link) [R1](#r1), 549 |
| 64 | `[11, 4, 3, 4]` | [XOR](#p2-xor) [R4](#r4), [R3](#r3), [R4](#r4) |
| 65 | `[6, 1, 2, 28]` | [LW](#p2-lw) [R1](#r1), [R2](#r2), 28 |
| 66 | `[6, 3, 2, 24]` | [LW](#p2-lw) [R3](#r3), [R2](#r2), 24 |
| 67 | `[6, 22, 2, 20]` | [LW](#p2-lw) [R22](#r22), [R2](#r2), 20 |
| 68 | `[6, 23, 2, 16]` | [LW](#p2-lw) [R23](#r23), [R2](#r2), 16 |
| 69 | `[6, 24, 2, 12]` | [LW](#p2-lw) [R24](#r24), [R2](#r2), 12 |
| 70 | `[6, 25, 2, 8]` | [LW](#p2-lw) [R25](#r25), [R2](#r2), 8 |
| 71 | `[0, 2, 2, 32]` | [ADDI](#p2-addi) [R2](#r2), [R2](#r2), 32 |
| 72 | `[5, 1]` | [JREG](#p2-jreg) [R1](#r1) |
| 73 | `[2, 9, 5, 31]` | [SRLI](#p2-srli) [R9](#r9), [R5](#r5), 31 |
| 74 | `[3, 9, 1, 83]` | [BR](#p2-br) [R9](#r9), 1, 83 |
| 75 | `[0, 13, 5, 0]` | [ADDI](#p2-addi) [R13](#r13), [R5](#r5), 0 |
| 76 | `[2, 9, 7, 31]` | [SRLI](#p2-srli) [R9](#r9), [R7](#r7), 31 |
| 77 | `[3, 9, 0, 89]` | [BR](#p2-br) [R9](#r9), 0, 89 |
| 78 | `[19, 8, 6, 0]` | [SNEZ](#p2-snez) [R8](#r8), [R6](#r6), 0 |
| 79 | `[8, 6, 0, 6]` | [SUB](#p2-sub) [R6](#r6), [R0](#r0), [R6](#r6) |
| 80 | `[8, 12, 0, 7]` | [SUB](#p2-sub) [R12](#r12), [R0](#r0), [R7](#r7) |
| 81 | `[8, 14, 12, 8]` | [SUB](#p2-sub) [R14](#r14), [R12](#r12), [R8](#r8) |
| 82 | `[4, 0, 90]` | [LINK](#p2-link) [R0](#r0), 90 |
| 83 | `[19, 8, 4, 0]` | [SNEZ](#p2-snez) [R8](#r8), [R4](#r4), 0 |
| 84 | `[8, 4, 0, 4]` | [SUB](#p2-sub) [R4](#r4), [R0](#r0), [R4](#r4) |
| 85 | `[8, 12, 0, 5]` | [SUB](#p2-sub) [R12](#r12), [R0](#r0), [R5](#r5) |
| 86 | `[8, 13, 12, 8]` | [SUB](#p2-sub) [R13](#r13), [R12](#r12), [R8](#r8) |
| 87 | `[2, 9, 7, 31]` | [SRLI](#p2-srli) [R9](#r9), [R7](#r7), 31 |
| 88 | `[3, 9, 1, 78]` | [BR](#p2-br) [R9](#r9), 1, 78 |
| 89 | `[0, 14, 7, 0]` | [ADDI](#p2-addi) [R14](#r14), [R7](#r7), 0 |
| 90 | `[0, 17, 0, 0]` | [ADDI](#p2-addi) [R17](#r17), [R0](#r0), 0 |
| 91 | `[0, 16, 0, 0]` | [ADDI](#p2-addi) [R16](#r16), [R0](#r0), 0 |
| 92 | `[0, 8, 0, 0]` | [ADDI](#p2-addi) [R8](#r8), [R0](#r0), 0 |
| 93 | `[0, 12, 0, 0]` | [ADDI](#p2-addi) [R12](#r12), [R0](#r0), 0 |
| 94 | `[0, 15, 0, 64]` | [ADDI](#p2-addi) [R15](#r15), [R0](#r0), 64 |
| 95 | `[16, 18, 17, 1]` | [SLLI](#p2-slli) [R18](#r18), [R17](#r17), 1 |
| 96 | `[2, 19, 13, 31]` | [SRLI](#p2-srli) [R19](#r19), [R13](#r13), 31 |
| 97 | `[2, 17, 17, 31]` | [SRLI](#p2-srli) [R17](#r17), [R17](#r17), 31 |
| 98 | `[16, 16, 16, 1]` | [SLLI](#p2-slli) [R16](#r16), [R16](#r16), 1 |
| 99 | `[10, 16, 16, 17]` | [OR](#p2-or) [R16](#r16), [R16](#r16), [R17](#r17) |
| 100 | `[10, 17, 18, 19]` | [OR](#p2-or) [R17](#r17), [R18](#r18), [R19](#r19) |
| 101 | `[11, 9, 16, 14]` | [XOR](#p2-xor) [R9](#r9), [R16](#r16), [R14](#r14) |
| 102 | `[3, 9, 0, 105]` | [BR](#p2-br) [R9](#r9), 0, 105 |
| 103 | `[17, 18, 16, 14]` | [SLTU](#p2-sltu) [R18](#r18), [R16](#r16), [R14](#r14) |
| 104 | `[4, 0, 106]` | [LINK](#p2-link) [R0](#r0), 106 |
| 105 | `[17, 18, 17, 6]` | [SLTU](#p2-sltu) [R18](#r18), [R17](#r17), [R6](#r6) |
| 106 | `[2, 19, 4, 31]` | [SRLI](#p2-srli) [R19](#r19), [R4](#r4), 31 |
| 107 | `[16, 13, 13, 1]` | [SLLI](#p2-slli) [R13](#r13), [R13](#r13), 1 |
| 108 | `[10, 13, 13, 19]` | [OR](#p2-or) [R13](#r13), [R13](#r13), [R19](#r19) |
| 109 | `[16, 4, 4, 1]` | [SLLI](#p2-slli) [R4](#r4), [R4](#r4), 1 |
| 110 | `[2, 19, 8, 31]` | [SRLI](#p2-srli) [R19](#r19), [R8](#r8), 31 |
| 111 | `[16, 12, 12, 1]` | [SLLI](#p2-slli) [R12](#r12), [R12](#r12), 1 |
| 112 | `[10, 12, 12, 19]` | [OR](#p2-or) [R12](#r12), [R12](#r12), [R19](#r19) |
| 113 | `[16, 8, 8, 1]` | [SLLI](#p2-slli) [R8](#r8), [R8](#r8), 1 |
| 114 | `[12, 18, 18, 1]` | [XORI](#p2-xori) [R18](#r18), [R18](#r18), 1 |
| 115 | `[10, 8, 8, 18]` | [OR](#p2-or) [R8](#r8), [R8](#r8), [R18](#r18) |
| 116 | `[8, 18, 0, 18]` | [SUB](#p2-sub) [R18](#r18), [R0](#r0), [R18](#r18) |
| 117 | `[9, 19, 18, 14]` | [AND](#p2-and) [R19](#r19), [R18](#r18), [R14](#r14) |
| 118 | `[9, 18, 18, 6]` | [AND](#p2-and) [R18](#r18), [R18](#r18), [R6](#r6) |
| 119 | `[17, 20, 17, 18]` | [SLTU](#p2-sltu) [R20](#r20), [R17](#r17), [R18](#r18) |
| 120 | `[8, 16, 16, 19]` | [SUB](#p2-sub) [R16](#r16), [R16](#r16), [R19](#r19) |
| 121 | `[8, 16, 16, 20]` | [SUB](#p2-sub) [R16](#r16), [R16](#r16), [R20](#r20) |
| 122 | `[0, 15, 15, -1]` | [ADDI](#p2-addi) [R15](#r15), [R15](#r15), -1 |
| 123 | `[8, 17, 17, 18]` | [SUB](#p2-sub) [R17](#r17), [R17](#r17), [R18](#r18) |
| 124 | `[3, 15, 1, 95]` | [BR](#p2-br) [R15](#r15), 1, 95 |
| 125 | `[11, 5, 7, 5]` | [XOR](#p2-xor) [R5](#r5), [R7](#r7), [R5](#r5) |
| 126 | `[2, 9, 5, 31]` | [SRLI](#p2-srli) [R9](#r9), [R5](#r5), 31 |
| 127 | `[3, 9, 0, 132]` | [BR](#p2-br) [R9](#r9), 0, 132 |
| 128 | `[19, 4, 8, 0]` | [SNEZ](#p2-snez) [R4](#r4), [R8](#r8), 0 |
| 129 | `[8, 12, 0, 12]` | [SUB](#p2-sub) [R12](#r12), [R0](#r0), [R12](#r12) |
| 130 | `[8, 12, 12, 4]` | [SUB](#p2-sub) [R12](#r12), [R12](#r12), [R4](#r4) |
| 131 | `[8, 8, 0, 8]` | [SUB](#p2-sub) [R8](#r8), [R0](#r0), [R8](#r8) |
| 132 | `[0, 4, 8, 0]` | [ADDI](#p2-addi) [R4](#r4), [R8](#r8), 0 |
| 133 | `[0, 5, 12, 0]` | [ADDI](#p2-addi) [R5](#r5), [R12](#r12), 0 |
| 134 | `[5, 1]` | [JREG](#p2-jreg) [R1](#r1) |
| 135 | `[3, 4, 0, 161]` | [BR](#p2-br) [R4](#r4), 0, 161 |
| 136 | `[0, 5, 0, 260046848]` | [ADDI](#p2-addi) [R5](#r5), [R0](#r0), 260046848 |
| 137 | `[2, 9, 4, 31]` | [SRLI](#p2-srli) [R9](#r9), [R4](#r4), 31 |
| 138 | `[3, 9, 1, 144]` | [BR](#p2-br) [R9](#r9), 1, 144 |
| 139 | `[0, 6, 0, 4286578688]` | [ADDI](#p2-addi) [R6](#r6), [R0](#r0), 4286578688 |
| 140 | `[16, 4, 4, 1]` | [SLLI](#p2-slli) [R4](#r4), [R4](#r4), 1 |
| 141 | `[20, 5, 5, 6]` | [ADD](#p2-add) [R5](#r5), [R5](#r5), [R6](#r6) |
| 142 | `[2, 9, 4, 31]` | [SRLI](#p2-srli) [R9](#r9), [R4](#r4), 31 |
| 143 | `[3, 9, 0, 140]` | [BR](#p2-br) [R9](#r9), 0, 140 |
| 144 | `[1, 6, 4, 31]` | [ANDI](#p2-andi) [R6](#r6), [R4](#r4), 31 |
| 145 | `[19, 6, 6, 0]` | [SNEZ](#p2-snez) [R6](#r6), [R6](#r6), 0 |
| 146 | `[16, 7, 4, 24]` | [SLLI](#p2-slli) [R7](#r7), [R4](#r4), 24 |
| 147 | `[2, 7, 7, 29]` | [SRLI](#p2-srli) [R7](#r7), [R7](#r7), 29 |
| 148 | `[10, 7, 7, 6]` | [OR](#p2-or) [R7](#r7), [R7](#r7), [R6](#r6) |
| 149 | `[0, 6, 0, 1]` | [ADDI](#p2-addi) [R6](#r6), [R0](#r0), 1 |
| 150 | `[0, 8, 0, 4]` | [ADDI](#p2-addi) [R8](#r8), [R0](#r0), 4 |
| 151 | `[2, 4, 4, 8]` | [SRLI](#p2-srli) [R4](#r4), [R4](#r4), 8 |
| 152 | `[17, 9, 8, 7]` | [SLTU](#p2-sltu) [R9](#r9), [R8](#r8), [R7](#r7) |
| 153 | `[3, 9, 1, 157]` | [BR](#p2-br) [R9](#r9), 1, 157 |
| 154 | `[0, 7, 7, -4]` | [ADDI](#p2-addi) [R7](#r7), [R7](#r7), -4 |
| 155 | `[18, 6, 7, 0]` | [SEQZ](#p2-seqz) [R6](#r6), [R7](#r7), 0 |
| 156 | `[9, 6, 4, 6]` | [AND](#p2-and) [R6](#r6), [R4](#r4), [R6](#r6) |
| 157 | `[20, 4, 5, 4]` | [ADD](#p2-add) [R4](#r4), [R5](#r5), [R4](#r4) |
| 158 | `[0, 5, 0, 1056964608]` | [ADDI](#p2-addi) [R5](#r5), [R0](#r0), 1056964608 |
| 159 | `[20, 5, 6, 5]` | [ADD](#p2-add) [R5](#r5), [R6](#r6), [R5](#r5) |
| 160 | `[20, 4, 4, 5]` | [ADD](#p2-add) [R4](#r4), [R4](#r4), [R5](#r5) |
| 161 | `[5, 1]` | [JREG](#p2-jreg) [R1](#r1) |
| 162 | `[0, 6, 4, 0]` | [ADDI](#p2-addi) [R6](#r6), [R4](#r4), 0 |
| 163 | `[0, 12, 0, 2147483648]` | [ADDI](#p2-addi) [R12](#r12), [R0](#r0), 2147483648 |
| 164 | `[0, 13, 12, -1]` | [ADDI](#p2-addi) [R13](#r13), [R12](#r12), -1 |
| 165 | `[9, 7, 4, 13]` | [AND](#p2-and) [R7](#r7), [R4](#r4), [R13](#r13) |
| 166 | `[0, 14, 0, 2139095040]` | [ADDI](#p2-addi) [R14](#r14), [R0](#r0), 2139095040 |
| 167 | `[0, 4, 0, 2143289344]` | [ADDI](#p2-addi) [R4](#r4), [R0](#r0), 2143289344 |
| 168 | `[17, 9, 14, 7]` | [SLTU](#p2-sltu) [R9](#r9), [R14](#r14), [R7](#r7) |
| 169 | `[3, 9, 1, 181]` | [BR](#p2-br) [R9](#r9), 1, 181 |
| 170 | `[9, 8, 5, 13]` | [AND](#p2-and) [R8](#r8), [R5](#r5), [R13](#r13) |
| 171 | `[17, 9, 14, 8]` | [SLTU](#p2-sltu) [R9](#r9), [R14](#r14), [R8](#r8) |
| 172 | `[3, 9, 1, 181]` | [BR](#p2-br) [R9](#r9), 1, 181 |
| 173 | `[10, 14, 5, 6]` | [OR](#p2-or) [R14](#r14), [R5](#r5), [R6](#r6) |
| 174 | `[9, 13, 14, 13]` | [AND](#p2-and) [R13](#r13), [R14](#r14), [R13](#r13) |
| 175 | `[3, 13, 0, 181]` | [BR](#p2-br) [R13](#r13), 0, 181 |
| 176 | `[0, 13, 0, 2139095040]` | [ADDI](#p2-addi) [R13](#r13), [R0](#r0), 2139095040 |
| 177 | `[11, 9, 7, 13]` | [XOR](#p2-xor) [R9](#r9), [R7](#r7), [R13](#r13) |
| 178 | `[3, 9, 1, 182]` | [BR](#p2-br) [R9](#r9), 1, 182 |
| 179 | `[11, 9, 8, 13]` | [XOR](#p2-xor) [R9](#r9), [R8](#r8), [R13](#r13) |
| 180 | `[3, 9, 1, 182]` | [BR](#p2-br) [R9](#r9), 1, 182 |
| 181 | `[5, 1]` | [JREG](#p2-jreg) [R1](#r1) |
| 182 | `[11, 4, 5, 6]` | [XOR](#p2-xor) [R4](#r4), [R5](#r5), [R6](#r6) |
| 183 | `[9, 4, 4, 12]` | [AND](#p2-and) [R4](#r4), [R4](#r4), [R12](#r12) |
| 184 | `[11, 9, 7, 13]` | [XOR](#p2-xor) [R9](#r9), [R7](#r7), [R13](#r13) |
| 185 | `[3, 9, 0, 243]` | [BR](#p2-br) [R9](#r9), 0, 243 |
| 186 | `[3, 8, 0, 243]` | [BR](#p2-br) [R8](#r8), 0, 243 |
| 187 | `[3, 7, 0, 181]` | [BR](#p2-br) [R7](#r7), 0, 181 |
| 188 | `[0, 12, 0, 2139095040]` | [ADDI](#p2-addi) [R12](#r12), [R0](#r0), 2139095040 |
| 189 | `[11, 9, 8, 12]` | [XOR](#p2-xor) [R9](#r9), [R8](#r8), [R12](#r12) |
| 190 | `[3, 9, 0, 181]` | [BR](#p2-br) [R9](#r9), 0, 181 |
| 191 | `[0, 12, 0, 8388608]` | [ADDI](#p2-addi) [R12](#r12), [R0](#r0), 8388608 |
| 192 | `[0, 13, 12, -1]` | [ADDI](#p2-addi) [R13](#r13), [R12](#r12), -1 |
| 193 | `[2, 7, 7, 23]` | [SRLI](#p2-srli) [R7](#r7), [R7](#r7), 23 |
| 194 | `[9, 6, 6, 13]` | [AND](#p2-and) [R6](#r6), [R6](#r6), [R13](#r13) |
| 195 | `[3, 7, 0, 198]` | [BR](#p2-br) [R7](#r7), 0, 198 |
| 196 | `[10, 12, 6, 12]` | [OR](#p2-or) [R12](#r12), [R6](#r6), [R12](#r12) |
| 197 | `[4, 0, 205]` | [LINK](#p2-link) [R0](#r0), 205 |
| 198 | `[0, 7, 0, 1]` | [ADDI](#p2-addi) [R7](#r7), [R0](#r0), 1 |
| 199 | `[16, 12, 6, 1]` | [SLLI](#p2-slli) [R12](#r12), [R6](#r6), 1 |
| 200 | `[16, 14, 6, 9]` | [SLLI](#p2-slli) [R14](#r14), [R6](#r6), 9 |
| 201 | `[0, 7, 7, -1]` | [ADDI](#p2-addi) [R7](#r7), [R7](#r7), -1 |
| 202 | `[0, 6, 12, 0]` | [ADDI](#p2-addi) [R6](#r6), [R12](#r12), 0 |
| 203 | `[2, 9, 14, 31]` | [SRLI](#p2-srli) [R9](#r9), [R14](#r14), 31 |
| 204 | `[3, 9, 0, 199]` | [BR](#p2-br) [R9](#r9), 0, 199 |
| 205 | `[2, 6, 8, 23]` | [SRLI](#p2-srli) [R6](#r6), [R8](#r8), 23 |
| 206 | `[9, 8, 5, 13]` | [AND](#p2-and) [R8](#r8), [R5](#r5), [R13](#r13) |
| 207 | `[3, 6, 0, 211]` | [BR](#p2-br) [R6](#r6), 0, 211 |
| 208 | `[0, 5, 0, 8388608]` | [ADDI](#p2-addi) [R5](#r5), [R0](#r0), 8388608 |
| 209 | `[10, 5, 8, 5]` | [OR](#p2-or) [R5](#r5), [R8](#r8), [R5](#r5) |
| 210 | `[4, 0, 218]` | [LINK](#p2-link) [R0](#r0), 218 |
| 211 | `[0, 6, 0, 1]` | [ADDI](#p2-addi) [R6](#r6), [R0](#r0), 1 |
| 212 | `[16, 5, 8, 1]` | [SLLI](#p2-slli) [R5](#r5), [R8](#r8), 1 |
| 213 | `[16, 13, 8, 9]` | [SLLI](#p2-slli) [R13](#r13), [R8](#r8), 9 |
| 214 | `[0, 6, 6, -1]` | [ADDI](#p2-addi) [R6](#r6), [R6](#r6), -1 |
| 215 | `[0, 8, 5, 0]` | [ADDI](#p2-addi) [R8](#r8), [R5](#r5), 0 |
| 216 | `[2, 9, 13, 31]` | [SRLI](#p2-srli) [R9](#r9), [R13](#r13), 31 |
| 217 | `[3, 9, 0, 212]` | [BR](#p2-br) [R9](#r9), 0, 212 |
| 218 | `[0, 13, 0, 0]` | [ADDI](#p2-addi) [R13](#r13), [R0](#r0), 0 |
| 219 | `[17, 8, 12, 5]` | [SLTU](#p2-sltu) [R8](#r8), [R12](#r12), [R5](#r5) |
| 220 | `[14, 12, 12, 8]` | [SLL](#p2-sll) [R12](#r12), [R12](#r12), [R8](#r8) |
| 221 | `[12, 8, 8, 127]` | [XORI](#p2-xori) [R8](#r8), [R8](#r8), 127 |
| 222 | `[0, 14, 0, 27]` | [ADDI](#p2-addi) [R14](#r14), [R0](#r0), 27 |
| 223 | `[16, 13, 13, 1]` | [SLLI](#p2-slli) [R13](#r13), [R13](#r13), 1 |
| 224 | `[17, 15, 12, 5]` | [SLTU](#p2-sltu) [R15](#r15), [R12](#r12), [R5](#r5) |
| 225 | `[12, 16, 15, 1]` | [XORI](#p2-xori) [R16](#r16), [R15](#r15), 1 |
| 226 | `[0, 15, 15, -1]` | [ADDI](#p2-addi) [R15](#r15), [R15](#r15), -1 |
| 227 | `[9, 15, 15, 5]` | [AND](#p2-and) [R15](#r15), [R15](#r15), [R5](#r5) |
| 228 | `[8, 12, 12, 15]` | [SUB](#p2-sub) [R12](#r12), [R12](#r12), [R15](#r15) |
| 229 | `[10, 13, 13, 16]` | [OR](#p2-or) [R13](#r13), [R13](#r13), [R16](#r16) |
| 230 | `[0, 14, 14, -1]` | [ADDI](#p2-addi) [R14](#r14), [R14](#r14), -1 |
| 231 | `[16, 12, 12, 1]` | [SLLI](#p2-slli) [R12](#r12), [R12](#r12), 1 |
| 232 | `[3, 14, 1, 223]` | [BR](#p2-br) [R14](#r14), 1, 223 |
| 233 | `[8, 6, 7, 6]` | [SUB](#p2-sub) [R6](#r6), [R7](#r7), [R6](#r6) |
| 234 | `[20, 6, 6, 8]` | [ADD](#p2-add) [R6](#r6), [R6](#r6), [R8](#r8) |
| 235 | `[19, 5, 12, 0]` | [SNEZ](#p2-snez) [R5](#r5), [R12](#r12), 0 |
| 236 | `[10, 5, 13, 5]` | [OR](#p2-or) [R5](#r5), [R13](#r13), [R5](#r5) |
| 237 | `[3, 6, 0, 246]` | [BR](#p2-br) [R6](#r6), 0, 246 |
| 238 | `[2, 9, 6, 31]` | [SRLI](#p2-srli) [R9](#r9), [R6](#r6), 31 |
| 239 | `[3, 9, 1, 246]` | [BR](#p2-br) [R9](#r9), 1, 246 |
| 240 | `[0, 7, 0, 255]` | [ADDI](#p2-addi) [R7](#r7), [R0](#r0), 255 |
| 241 | `[17, 9, 6, 7]` | [SLTU](#p2-sltu) [R9](#r9), [R6](#r6), [R7](#r7) |
| 242 | `[3, 9, 1, 281]` | [BR](#p2-br) [R9](#r9), 1, 281 |
| 243 | `[0, 5, 0, 2139095040]` | [ADDI](#p2-addi) [R5](#r5), [R0](#r0), 2139095040 |
| 244 | `[10, 4, 4, 5]` | [OR](#p2-or) [R4](#r4), [R4](#r4), [R5](#r5) |
| 245 | `[5, 1]` | [JREG](#p2-jreg) [R1](#r1) |
| 246 | `[0, 7, 0, 1]` | [ADDI](#p2-addi) [R7](#r7), [R0](#r0), 1 |
| 247 | `[8, 7, 7, 6]` | [SUB](#p2-sub) [R7](#r7), [R7](#r7), [R6](#r6) |
| 248 | `[0, 8, 0, 64]` | [ADDI](#p2-addi) [R8](#r8), [R0](#r0), 64 |
| 249 | `[17, 9, 7, 8]` | [SLTU](#p2-sltu) [R9](#r9), [R7](#r7), [R8](#r8) |
| 250 | `[3, 9, 1, 253]` | [BR](#p2-br) [R9](#r9), 1, 253 |
| 251 | `[19, 5, 5, 0]` | [SNEZ](#p2-snez) [R5](#r5), [R5](#r5), 0 |
| 252 | `[4, 0, 280]` | [LINK](#p2-link) [R0](#r0), 280 |
| 253 | `[15, 8, 5, 7]` | [SRL](#p2-srl) [R8](#r8), [R5](#r5), [R7](#r7) |
| 254 | `[0, 7, 7, -32]` | [ADDI](#p2-addi) [R7](#r7), [R7](#r7), -32 |
| 255 | `[2, 9, 7, 31]` | [SRLI](#p2-srli) [R9](#r9), [R7](#r7), 31 |
| 256 | `[8, 9, 0, 9]` | [SUB](#p2-sub) [R9](#r9), [R0](#r0), [R9](#r9) |
| 257 | `[16, 9, 9, 1]` | [SLLI](#p2-slli) [R9](#r9), [R9](#r9), 1 |
| 258 | `[2, 7, 7, 31]` | [SRLI](#p2-srli) [R7](#r7), [R7](#r7), 31 |
| 259 | `[10, 7, 7, 9]` | [OR](#p2-or) [R7](#r7), [R7](#r7), [R9](#r9) |
| 260 | `[9, 7, 7, 8]` | [AND](#p2-and) [R7](#r7), [R7](#r7), [R8](#r8) |
| 261 | `[0, 8, 6, 31]` | [ADDI](#p2-addi) [R8](#r8), [R6](#r6), 31 |
| 262 | `[0, 12, 6, 63]` | [ADDI](#p2-addi) [R12](#r12), [R6](#r6), 63 |
| 263 | `[2, 9, 8, 31]` | [SRLI](#p2-srli) [R9](#r9), [R8](#r8), 31 |
| 264 | `[3, 9, 1, 267]` | [BR](#p2-br) [R9](#r9), 1, 267 |
| 265 | `[14, 6, 5, 8]` | [SLL](#p2-sll) [R6](#r6), [R5](#r5), [R8](#r8) |
| 266 | `[4, 0, 270]` | [LINK](#p2-link) [R0](#r0), 270 |
| 267 | `[8, 6, 0, 6]` | [SUB](#p2-sub) [R6](#r6), [R0](#r0), [R6](#r6) |
| 268 | `[2, 13, 5, 1]` | [SRLI](#p2-srli) [R13](#r13), [R5](#r5), 1 |
| 269 | `[15, 6, 13, 6]` | [SRL](#p2-srl) [R6](#r6), [R13](#r13), [R6](#r6) |
| 270 | `[14, 5, 5, 12]` | [SLL](#p2-sll) [R5](#r5), [R5](#r5), [R12](#r12) |
| 271 | `[2, 9, 8, 31]` | [SRLI](#p2-srli) [R9](#r9), [R8](#r8), 31 |
| 272 | `[8, 9, 0, 9]` | [SUB](#p2-sub) [R9](#r9), [R0](#r0), [R9](#r9) |
| 273 | `[16, 9, 9, 1]` | [SLLI](#p2-slli) [R9](#r9), [R9](#r9), 1 |
| 274 | `[2, 8, 8, 31]` | [SRLI](#p2-srli) [R8](#r8), [R8](#r8), 31 |
| 275 | `[10, 8, 8, 9]` | [OR](#p2-or) [R8](#r8), [R8](#r8), [R9](#r9) |
| 276 | `[9, 5, 8, 5]` | [AND](#p2-and) [R5](#r5), [R8](#r8), [R5](#r5) |
| 277 | `[10, 5, 5, 6]` | [OR](#p2-or) [R5](#r5), [R5](#r5), [R6](#r6) |
| 278 | `[19, 5, 5, 0]` | [SNEZ](#p2-snez) [R5](#r5), [R5](#r5), 0 |
| 279 | `[10, 5, 7, 5]` | [OR](#p2-or) [R5](#r5), [R7](#r7), [R5](#r5) |
| 280 | `[0, 6, 0, 1]` | [ADDI](#p2-addi) [R6](#r6), [R0](#r0), 1 |
| 281 | `[16, 6, 6, 23]` | [SLLI](#p2-slli) [R6](#r6), [R6](#r6), 23 |
| 282 | `[1, 7, 5, 7]` | [ANDI](#p2-andi) [R7](#r7), [R5](#r5), 7 |
| 283 | `[0, 9, 0, 5]` | [ADDI](#p2-addi) [R9](#r9), [R0](#r0), 5 |
| 284 | `[17, 7, 7, 9]` | [SLTU](#p2-sltu) [R7](#r7), [R7](#r7), [R9](#r9) |
| 285 | `[12, 7, 7, 1]` | [XORI](#p2-xori) [R7](#r7), [R7](#r7), 1 |
| 286 | `[1, 8, 5, 15]` | [ANDI](#p2-andi) [R8](#r8), [R5](#r5), 15 |
| 287 | `[0, 8, 8, -12]` | [ADDI](#p2-addi) [R8](#r8), [R8](#r8), -12 |
| 288 | `[18, 8, 8, 0]` | [SEQZ](#p2-seqz) [R8](#r8), [R8](#r8), 0 |
| 289 | `[10, 7, 7, 8]` | [OR](#p2-or) [R7](#r7), [R7](#r7), [R8](#r8) |
| 290 | `[2, 5, 5, 3]` | [SRLI](#p2-srli) [R5](#r5), [R5](#r5), 3 |
| 291 | `[20, 5, 5, 6]` | [ADD](#p2-add) [R5](#r5), [R5](#r5), [R6](#r6) |
| 292 | `[0, 6, 0, 4286578688]` | [ADDI](#p2-addi) [R6](#r6), [R0](#r0), 4286578688 |
| 293 | `[20, 5, 5, 6]` | [ADD](#p2-add) [R5](#r5), [R5](#r5), [R6](#r6) |
| 294 | `[20, 5, 5, 7]` | [ADD](#p2-add) [R5](#r5), [R5](#r5), [R7](#r7) |
| 295 | `[10, 4, 5, 4]` | [OR](#p2-or) [R4](#r4), [R5](#r5), [R4](#r4) |
| 296 | `[5, 1]` | [JREG](#p2-jreg) [R1](#r1) |
| 297 | `[0, 6, 4, 0]` | [ADDI](#p2-addi) [R6](#r6), [R4](#r4), 0 |
| 298 | `[0, 8, 0, 8388608]` | [ADDI](#p2-addi) [R8](#r8), [R0](#r0), 8388608 |
| 299 | `[0, 8, 8, -2]` | [ADDI](#p2-addi) [R8](#r8), [R8](#r8), -2 |
| 300 | `[0, 5, 0, 2147483648]` | [ADDI](#p2-addi) [R5](#r5), [R0](#r0), 2147483648 |
| 301 | `[9, 5, 4, 5]` | [AND](#p2-and) [R5](#r5), [R4](#r4), [R5](#r5) |
| 302 | `[16, 12, 4, 1]` | [SLLI](#p2-slli) [R12](#r12), [R4](#r4), 1 |
| 303 | `[2, 4, 12, 24]` | [SRLI](#p2-srli) [R4](#r4), [R12](#r12), 24 |
| 304 | `[0, 7, 8, 1]` | [ADDI](#p2-addi) [R7](#r7), [R8](#r8), 1 |
| 305 | `[0, 13, 0, 255]` | [ADDI](#p2-addi) [R13](#r13), [R0](#r0), 255 |
| 306 | `[9, 7, 6, 7]` | [AND](#p2-and) [R7](#r7), [R6](#r6), [R7](#r7) |
| 307 | `[11, 9, 4, 13]` | [XOR](#p2-xor) [R9](#r9), [R4](#r4), [R13](#r13) |
| 308 | `[3, 9, 1, 318]` | [BR](#p2-br) [R9](#r9), 1, 318 |
| 309 | `[16, 4, 6, 29]` | [SLLI](#p2-slli) [R4](#r4), [R6](#r6), 29 |
| 310 | `[2, 6, 6, 3]` | [SRLI](#p2-srli) [R6](#r6), [R6](#r6), 3 |
| 311 | `[19, 7, 7, 0]` | [SNEZ](#p2-snez) [R7](#r7), [R7](#r7), 0 |
| 312 | `[16, 7, 7, 19]` | [SLLI](#p2-slli) [R7](#r7), [R7](#r7), 19 |
| 313 | `[10, 5, 6, 5]` | [OR](#p2-or) [R5](#r5), [R6](#r6), [R5](#r5) |
| 314 | `[0, 6, 0, 2146435072]` | [ADDI](#p2-addi) [R6](#r6), [R0](#r0), 2146435072 |
| 315 | `[10, 5, 5, 6]` | [OR](#p2-or) [R5](#r5), [R5](#r5), [R6](#r6) |
| 316 | `[10, 5, 5, 7]` | [OR](#p2-or) [R5](#r5), [R5](#r5), [R7](#r7) |
| 317 | `[5, 1]` | [JREG](#p2-jreg) [R1](#r1) |
| 318 | `[3, 12, 0, 334]` | [BR](#p2-br) [R12](#r12), 0, 334 |
| 319 | `[3, 4, 1, 327]` | [BR](#p2-br) [R4](#r4), 1, 327 |
| 320 | `[0, 4, 0, 1]` | [ADDI](#p2-addi) [R4](#r4), [R0](#r0), 1 |
| 321 | `[16, 6, 7, 9]` | [SLLI](#p2-slli) [R6](#r6), [R7](#r7), 9 |
| 322 | `[16, 7, 7, 1]` | [SLLI](#p2-slli) [R7](#r7), [R7](#r7), 1 |
| 323 | `[0, 4, 4, -1]` | [ADDI](#p2-addi) [R4](#r4), [R4](#r4), -1 |
| 324 | `[2, 9, 6, 31]` | [SRLI](#p2-srli) [R9](#r9), [R6](#r6), 31 |
| 325 | `[3, 9, 0, 321]` | [BR](#p2-br) [R9](#r9), 0, 321 |
| 326 | `[9, 7, 7, 8]` | [AND](#p2-and) [R7](#r7), [R7](#r7), [R8](#r8) |
| 327 | `[0, 4, 4, 896]` | [ADDI](#p2-addi) [R4](#r4), [R4](#r4), 896 |
| 328 | `[16, 6, 4, 20]` | [SLLI](#p2-slli) [R6](#r6), [R4](#r4), 20 |
| 329 | `[16, 4, 7, 29]` | [SLLI](#p2-slli) [R4](#r4), [R7](#r7), 29 |
| 330 | `[2, 7, 7, 3]` | [SRLI](#p2-srli) [R7](#r7), [R7](#r7), 3 |
| 331 | `[10, 6, 6, 7]` | [OR](#p2-or) [R6](#r6), [R6](#r6), [R7](#r7) |
| 332 | `[10, 5, 6, 5]` | [OR](#p2-or) [R5](#r5), [R6](#r6), [R5](#r5) |
| 333 | `[5, 1]` | [JREG](#p2-jreg) [R1](#r1) |
| 334 | `[0, 4, 0, 0]` | [ADDI](#p2-addi) [R4](#r4), [R0](#r0), 0 |
| 335 | `[5, 1]` | [JREG](#p2-jreg) [R1](#r1) |
| 336 | `[0, 8, 5, 0]` | [ADDI](#p2-addi) [R8](#r8), [R5](#r5), 0 |
| 337 | `[0, 14, 0, 2147483648]` | [ADDI](#p2-addi) [R14](#r14), [R0](#r0), 2147483648 |
| 338 | `[0, 14, 14, -1]` | [ADDI](#p2-addi) [R14](#r14), [R14](#r14), -1 |
| 339 | `[9, 5, 5, 14]` | [AND](#p2-and) [R5](#r5), [R5](#r5), [R14](#r14) |
| 340 | `[9, 13, 7, 14]` | [AND](#p2-and) [R13](#r13), [R7](#r7), [R14](#r14) |
| 341 | `[0, 12, 4, 0]` | [ADDI](#p2-addi) [R12](#r12), [R4](#r4), 0 |
| 342 | `[11, 9, 5, 13]` | [XOR](#p2-xor) [R9](#r9), [R5](#r5), [R13](#r13) |
| 343 | `[3, 9, 0, 346]` | [BR](#p2-br) [R9](#r9), 0, 346 |
| 344 | `[17, 13, 5, 13]` | [SLTU](#p2-sltu) [R13](#r13), [R5](#r5), [R13](#r13) |
| 345 | `[4, 0, 347]` | [LINK](#p2-link) [R0](#r0), 347 |
| 346 | `[17, 13, 12, 6]` | [SLTU](#p2-sltu) [R13](#r13), [R12](#r12), [R6](#r6) |
| 347 | `[0, 16, 12, 0]` | [ADDI](#p2-addi) [R16](#r16), [R12](#r12), 0 |
| 348 | `[0, 15, 8, 0]` | [ADDI](#p2-addi) [R15](#r15), [R8](#r8), 0 |
| 349 | `[0, 4, 6, 0]` | [ADDI](#p2-addi) [R4](#r4), [R6](#r6), 0 |
| 350 | `[0, 5, 7, 0]` | [ADDI](#p2-addi) [R5](#r5), [R7](#r7), 0 |
| 351 | `[3, 13, 1, 356]` | [BR](#p2-br) [R13](#r13), 1, 356 |
| 352 | `[0, 16, 6, 0]` | [ADDI](#p2-addi) [R16](#r16), [R6](#r6), 0 |
| 353 | `[0, 15, 7, 0]` | [ADDI](#p2-addi) [R15](#r15), [R7](#r7), 0 |
| 354 | `[0, 4, 12, 0]` | [ADDI](#p2-addi) [R4](#r4), [R12](#r12), 0 |
| 355 | `[0, 5, 8, 0]` | [ADDI](#p2-addi) [R5](#r5), [R8](#r8), 0 |
| 356 | `[9, 18, 5, 14]` | [AND](#p2-and) [R18](#r18), [R5](#r5), [R14](#r14) |
| 357 | `[2, 13, 18, 20]` | [SRLI](#p2-srli) [R13](#r13), [R18](#r18), 20 |
| 358 | `[0, 19, 0, 2047]` | [ADDI](#p2-addi) [R19](#r19), [R0](#r0), 2047 |
| 359 | `[9, 17, 15, 14]` | [AND](#p2-and) [R17](#r17), [R15](#r15), [R14](#r14) |
| 360 | `[17, 9, 13, 19]` | [SLTU](#p2-sltu) [R9](#r9), [R13](#r13), [R19](#r19) |
| 361 | `[3, 9, 1, 380]` | [BR](#p2-br) [R9](#r9), 1, 380 |
| 362 | `[0, 6, 0, 2146435072]` | [ADDI](#p2-addi) [R6](#r6), [R0](#r0), 2146435072 |
| 363 | `[11, 12, 18, 6]` | [XOR](#p2-xor) [R12](#r12), [R18](#r18), [R6](#r6) |
| 364 | `[10, 12, 4, 12]` | [OR](#p2-or) [R12](#r12), [R4](#r4), [R12](#r12) |
| 365 | `[3, 12, 1, 417]` | [BR](#p2-br) [R12](#r12), 1, 417 |
| 366 | `[11, 6, 17, 6]` | [XOR](#p2-xor) [R6](#r6), [R17](#r17), [R6](#r6) |
| 367 | `[10, 6, 16, 6]` | [OR](#p2-or) [R6](#r6), [R16](#r16), [R6](#r6) |
| 368 | `[19, 6, 6, 0]` | [SNEZ](#p2-snez) [R6](#r6), [R6](#r6), 0 |
| 369 | `[11, 7, 7, 8]` | [XOR](#p2-xor) [R7](#r7), [R7](#r7), [R8](#r8) |
| 370 | `[12, 10, 7, 2147483648]` | [XORI](#p2-xori) [R10](#r10), [R7](#r7), 2147483648 |
| 371 | `[0, 9, 0, 2147483648]` | [ADDI](#p2-addi) [R9](#r9), [R0](#r0), 2147483648 |
| 372 | `[17, 7, 10, 9]` | [SLTU](#p2-sltu) [R7](#r7), [R10](#r10), [R9](#r9) |
| 373 | `[12, 7, 7, 1]` | [XORI](#p2-xori) [R7](#r7), [R7](#r7), 1 |
| 374 | `[10, 6, 7, 6]` | [OR](#p2-or) [R6](#r6), [R7](#r7), [R6](#r6) |
| 375 | `[3, 6, 1, 377]` | [BR](#p2-br) [R6](#r6), 1, 377 |
| 376 | `[0, 5, 0, 2146959360]` | [ADDI](#p2-addi) [R5](#r5), [R0](#r0), 2146959360 |
| 377 | `[8, 6, 0, 6]` | [SUB](#p2-sub) [R6](#r6), [R0](#r0), [R6](#r6) |
| 378 | `[9, 4, 6, 4]` | [AND](#p2-and) [R4](#r4), [R6](#r6), [R4](#r4) |
| 379 | `[5, 1]` | [JREG](#p2-jreg) [R1](#r1) |
| 380 | `[10, 19, 16, 17]` | [OR](#p2-or) [R19](#r19), [R16](#r16), [R17](#r17) |
| 381 | `[3, 19, 0, 420]` | [BR](#p2-br) [R19](#r19), 0, 420 |
| 382 | `[0, 6, 0, -1]` | [ADDI](#p2-addi) [R6](#r6), [R0](#r0), -1 |
| 383 | `[0, 6, 6, 1]` | [ADDI](#p2-addi) [R6](#r6), [R6](#r6), 1 |
| 384 | `[18, 12, 6, 0]` | [SEQZ](#p2-seqz) [R12](#r12), [R6](#r6), 0 |
| 385 | `[20, 12, 12, 14]` | [ADD](#p2-add) [R12](#r12), [R12](#r12), [R14](#r14) |
| 386 | `[19, 14, 13, 0]` | [SNEZ](#p2-snez) [R14](#r14), [R13](#r13), 0 |
| 387 | `[2, 20, 17, 20]` | [SRLI](#p2-srli) [R20](#r20), [R17](#r17), 20 |
| 388 | `[19, 6, 20, 0]` | [SNEZ](#p2-snez) [R6](#r6), [R20](#r20), 0 |
| 389 | `[0, 17, 0, 1048576]` | [ADDI](#p2-addi) [R17](#r17), [R0](#r0), 1048576 |
| 390 | `[0, 17, 17, -1]` | [ADDI](#p2-addi) [R17](#r17), [R17](#r17), -1 |
| 391 | `[9, 18, 5, 17]` | [AND](#p2-and) [R18](#r18), [R5](#r5), [R17](#r17) |
| 392 | `[9, 15, 15, 17]` | [AND](#p2-and) [R15](#r15), [R15](#r15), [R17](#r17) |
| 393 | `[16, 6, 6, 20]` | [SLLI](#p2-slli) [R6](#r6), [R6](#r6), 20 |
| 394 | `[10, 19, 6, 15]` | [OR](#p2-or) [R19](#r19), [R6](#r6), [R15](#r15) |
| 395 | `[18, 6, 13, 0]` | [SEQZ](#p2-seqz) [R6](#r6), [R13](#r13), 0 |
| 396 | `[20, 6, 13, 6]` | [ADD](#p2-add) [R6](#r6), [R13](#r13), [R6](#r6) |
| 397 | `[18, 15, 20, 0]` | [SEQZ](#p2-seqz) [R15](#r15), [R20](#r20), 0 |
| 398 | `[20, 20, 20, 15]` | [ADD](#p2-add) [R20](#r20), [R20](#r20), [R15](#r15) |
| 399 | `[16, 18, 18, 3]` | [SLLI](#p2-slli) [R18](#r18), [R18](#r18), 3 |
| 400 | `[16, 14, 14, 23]` | [SLLI](#p2-slli) [R14](#r14), [R14](#r14), 23 |
| 401 | `[10, 14, 14, 18]` | [OR](#p2-or) [R14](#r14), [R14](#r14), [R18](#r18) |
| 402 | `[2, 15, 4, 29]` | [SRLI](#p2-srli) [R15](#r15), [R4](#r4), 29 |
| 403 | `[16, 17, 19, 3]` | [SLLI](#p2-slli) [R17](#r17), [R19](#r19), 3 |
| 404 | `[2, 18, 16, 29]` | [SRLI](#p2-srli) [R18](#r18), [R16](#r16), 29 |
| 405 | `[10, 18, 17, 18]` | [OR](#p2-or) [R18](#r18), [R17](#r17), [R18](#r18) |
| 406 | `[16, 17, 16, 3]` | [SLLI](#p2-slli) [R17](#r17), [R16](#r16), 3 |
| 407 | `[11, 9, 6, 20]` | [XOR](#p2-xor) [R9](#r9), [R6](#r6), [R20](#r20) |
| 408 | `[3, 9, 0, 476]` | [BR](#p2-br) [R9](#r9), 0, 476 |
| 409 | `[8, 20, 6, 20]` | [SUB](#p2-sub) [R20](#r20), [R6](#r6), [R20](#r20) |
| 410 | `[0, 21, 0, 64]` | [ADDI](#p2-addi) [R21](#r21), [R0](#r0), 64 |
| 411 | `[17, 9, 20, 21]` | [SLTU](#p2-sltu) [R9](#r9), [R20](#r20), [R21](#r21) |
| 412 | `[3, 9, 1, 425]` | [BR](#p2-br) [R9](#r9), 1, 425 |
| 413 | `[0, 18, 0, 0]` | [ADDI](#p2-addi) [R18](#r18), [R0](#r0), 0 |
| 414 | `[10, 16, 16, 19]` | [OR](#p2-or) [R16](#r16), [R16](#r16), [R19](#r19) |
| 415 | `[19, 17, 16, 0]` | [SNEZ](#p2-snez) [R17](#r17), [R16](#r16), 0 |
| 416 | `[4, 0, 476]` | [LINK](#p2-link) [R0](#r0), 476 |
| 417 | `[0, 4, 0, 0]` | [ADDI](#p2-addi) [R4](#r4), [R0](#r0), 0 |
| 418 | `[0, 5, 0, 2146959360]` | [ADDI](#p2-addi) [R5](#r5), [R0](#r0), 2146959360 |
| 419 | `[5, 1]` | [JREG](#p2-jreg) [R1](#r1) |
| 420 | `[10, 13, 4, 18]` | [OR](#p2-or) [R13](#r13), [R4](#r4), [R18](#r18) |
| 421 | `[3, 13, 1, 545]` | [BR](#p2-br) [R13](#r13), 1, 545 |
| 422 | `[9, 4, 6, 12]` | [AND](#p2-and) [R4](#r4), [R6](#r6), [R12](#r12) |
| 423 | `[9, 5, 7, 8]` | [AND](#p2-and) [R5](#r5), [R7](#r7), [R8](#r8) |
| 424 | `[5, 1]` | [JREG](#p2-jreg) [R1](#r1) |
| 425 | `[0, 2, 2, -16]` | [ADDI](#p2-addi) [R2](#r2), [R2](#r2), -16 |
| 426 | `[7, 3, 2, 12]` | [SW](#p2-sw) [R3](#r3), [R2](#r2), 12 |
| 427 | `[7, 22, 2, 8]` | [SW](#p2-sw) [R22](#r22), [R2](#r2), 8 |
| 428 | `[7, 23, 2, 4]` | [SW](#p2-sw) [R23](#r23), [R2](#r2), 4 |
| 429 | `[7, 24, 2, 0]` | [SW](#p2-sw) [R24](#r24), [R2](#r2), 0 |
| 430 | `[0, 21, 20, -32]` | [ADDI](#p2-addi) [R21](#r21), [R20](#r20), -32 |
| 431 | `[15, 16, 18, 20]` | [SRL](#p2-srl) [R16](#r16), [R18](#r18), [R20](#r20) |
| 432 | `[2, 9, 21, 31]` | [SRLI](#p2-srli) [R9](#r9), [R21](#r21), 31 |
| 433 | `[3, 9, 1, 436]` | [BR](#p2-br) [R9](#r9), 1, 436 |
| 434 | `[0, 19, 16, 0]` | [ADDI](#p2-addi) [R19](#r19), [R16](#r16), 0 |
| 435 | `[4, 0, 441]` | [LINK](#p2-link) [R0](#r0), 441 |
| 436 | `[15, 19, 17, 20]` | [SRL](#p2-srl) [R19](#r19), [R17](#r17), [R20](#r20) |
| 437 | `[12, 3, 20, -1]` | [XORI](#p2-xori) [R3](#r3), [R20](#r20), -1 |
| 438 | `[16, 22, 18, 1]` | [SLLI](#p2-slli) [R22](#r22), [R18](#r18), 1 |
| 439 | `[14, 3, 22, 3]` | [SLL](#p2-sll) [R3](#r3), [R22](#r22), [R3](#r3) |
| 440 | `[10, 19, 19, 3]` | [OR](#p2-or) [R19](#r19), [R19](#r19), [R3](#r3) |
| 441 | `[2, 9, 21, 31]` | [SRLI](#p2-srli) [R9](#r9), [R21](#r21), 31 |
| 442 | `[8, 9, 0, 9]` | [SUB](#p2-sub) [R9](#r9), [R0](#r0), [R9](#r9) |
| 443 | `[16, 9, 9, 1]` | [SLLI](#p2-slli) [R9](#r9), [R9](#r9), 1 |
| 444 | `[2, 21, 21, 31]` | [SRLI](#p2-srli) [R21](#r21), [R21](#r21), 31 |
| 445 | `[10, 21, 21, 9]` | [OR](#p2-or) [R21](#r21), [R21](#r21), [R9](#r9) |
| 446 | `[8, 23, 0, 20]` | [SUB](#p2-sub) [R23](#r23), [R0](#r0), [R20](#r20) |
| 447 | `[0, 3, 0, 32]` | [ADDI](#p2-addi) [R3](#r3), [R0](#r0), 32 |
| 448 | `[8, 3, 3, 20]` | [SUB](#p2-sub) [R3](#r3), [R3](#r3), [R20](#r20) |
| 449 | `[14, 22, 17, 23]` | [SLL](#p2-sll) [R22](#r22), [R17](#r17), [R23](#r23) |
| 450 | `[2, 9, 3, 31]` | [SRLI](#p2-srli) [R9](#r9), [R3](#r3), 31 |
| 451 | `[3, 9, 1, 454]` | [BR](#p2-br) [R9](#r9), 1, 454 |
| 452 | `[0, 17, 22, 0]` | [ADDI](#p2-addi) [R17](#r17), [R22](#r22), 0 |
| 453 | `[4, 0, 461]` | [LINK](#p2-link) [R0](#r0), 461 |
| 454 | `[0, 24, 0, 64]` | [ADDI](#p2-addi) [R24](#r24), [R0](#r0), 64 |
| 455 | `[8, 20, 24, 20]` | [SUB](#p2-sub) [R20](#r20), [R24](#r24), [R20](#r20) |
| 456 | `[14, 18, 18, 23]` | [SLL](#p2-sll) [R18](#r18), [R18](#r18), [R23](#r23) |
| 457 | `[12, 20, 20, -1]` | [XORI](#p2-xori) [R20](#r20), [R20](#r20), -1 |
| 458 | `[2, 17, 17, 1]` | [SRLI](#p2-srli) [R17](#r17), [R17](#r17), 1 |
| 459 | `[15, 17, 17, 20]` | [SRL](#p2-srl) [R17](#r17), [R17](#r17), [R20](#r20) |
| 460 | `[10, 17, 18, 17]` | [OR](#p2-or) [R17](#r17), [R18](#r18), [R17](#r17) |
| 461 | `[9, 18, 21, 16]` | [AND](#p2-and) [R18](#r18), [R21](#r21), [R16](#r16) |
| 462 | `[2, 9, 3, 31]` | [SRLI](#p2-srli) [R9](#r9), [R3](#r3), 31 |
| 463 | `[8, 9, 0, 9]` | [SUB](#p2-sub) [R9](#r9), [R0](#r0), [R9](#r9) |
| 464 | `[16, 9, 9, 1]` | [SLLI](#p2-slli) [R9](#r9), [R9](#r9), 1 |
| 465 | `[2, 3, 3, 31]` | [SRLI](#p2-srli) [R3](#r3), [R3](#r3), 31 |
| 466 | `[10, 3, 3, 9]` | [OR](#p2-or) [R3](#r3), [R3](#r3), [R9](#r9) |
| 467 | `[9, 3, 3, 22]` | [AND](#p2-and) [R3](#r3), [R3](#r3), [R22](#r22) |
| 468 | `[10, 16, 3, 17]` | [OR](#p2-or) [R16](#r16), [R3](#r3), [R17](#r17) |
| 469 | `[19, 16, 16, 0]` | [SNEZ](#p2-snez) [R16](#r16), [R16](#r16), 0 |
| 470 | `[10, 17, 19, 16]` | [OR](#p2-or) [R17](#r17), [R19](#r19), [R16](#r16) |
| 471 | `[6, 3, 2, 12]` | [LW](#p2-lw) [R3](#r3), [R2](#r2), 12 |
| 472 | `[6, 22, 2, 8]` | [LW](#p2-lw) [R22](#r22), [R2](#r2), 8 |
| 473 | `[6, 23, 2, 4]` | [LW](#p2-lw) [R23](#r23), [R2](#r2), 4 |
| 474 | `[6, 24, 2, 0]` | [LW](#p2-lw) [R24](#r24), [R2](#r2), 0 |
| 475 | `[0, 2, 2, 16]` | [ADDI](#p2-addi) [R2](#r2), [R2](#r2), 16 |
| 476 | `[9, 5, 5, 12]` | [AND](#p2-and) [R5](#r5), [R5](#r5), [R12](#r12) |
| 477 | `[10, 12, 14, 15]` | [OR](#p2-or) [R12](#r12), [R14](#r14), [R15](#r15) |
| 478 | `[11, 7, 7, 8]` | [XOR](#p2-xor) [R7](#r7), [R7](#r7), [R8](#r8) |
| 479 | `[16, 4, 4, 3]` | [SLLI](#p2-slli) [R4](#r4), [R4](#r4), 3 |
| 480 | `[2, 9, 7, 31]` | [SRLI](#p2-srli) [R9](#r9), [R7](#r7), 31 |
| 481 | `[3, 9, 1, 503]` | [BR](#p2-br) [R9](#r9), 1, 503 |
| 482 | `[20, 4, 17, 4]` | [ADD](#p2-add) [R4](#r4), [R17](#r17), [R4](#r4) |
| 483 | `[17, 7, 4, 17]` | [SLTU](#p2-sltu) [R7](#r7), [R4](#r4), [R17](#r17) |
| 484 | `[20, 12, 18, 12]` | [ADD](#p2-add) [R12](#r12), [R18](#r18), [R12](#r12) |
| 485 | `[20, 7, 12, 7]` | [ADD](#p2-add) [R7](#r7), [R12](#r12), [R7](#r7) |
| 486 | `[2, 8, 7, 24]` | [SRLI](#p2-srli) [R8](#r8), [R7](#r7), 24 |
| 487 | `[3, 8, 0, 526]` | [BR](#p2-br) [R8](#r8), 0, 526 |
| 488 | `[2, 4, 4, 1]` | [SRLI](#p2-srli) [R4](#r4), [R4](#r4), 1 |
| 489 | `[16, 12, 7, 31]` | [SLLI](#p2-slli) [R12](#r12), [R7](#r7), 31 |
| 490 | `[2, 8, 7, 1]` | [SRLI](#p2-srli) [R8](#r8), [R7](#r7), 1 |
| 491 | `[1, 7, 17, 1]` | [ANDI](#p2-andi) [R7](#r7), [R17](#r17), 1 |
| 492 | `[10, 4, 4, 7]` | [OR](#p2-or) [R4](#r4), [R4](#r4), [R7](#r7) |
| 493 | `[10, 4, 4, 12]` | [OR](#p2-or) [R4](#r4), [R4](#r4), [R12](#r12) |
| 494 | `[0, 6, 6, 1]` | [ADDI](#p2-addi) [R6](#r6), [R6](#r6), 1 |
| 495 | `[0, 12, 0, 2047]` | [ADDI](#p2-addi) [R12](#r12), [R0](#r0), 2047 |
| 496 | `[0, 7, 8, 0]` | [ADDI](#p2-addi) [R7](#r7), [R8](#r8), 0 |
| 497 | `[17, 9, 6, 12]` | [SLTU](#p2-sltu) [R9](#r9), [R6](#r6), [R12](#r12) |
| 498 | `[3, 9, 1, 526]` | [BR](#p2-br) [R9](#r9), 1, 526 |
| 499 | `[0, 4, 0, 0]` | [ADDI](#p2-addi) [R4](#r4), [R0](#r0), 0 |
| 500 | `[0, 6, 0, 2146435072]` | [ADDI](#p2-addi) [R6](#r6), [R0](#r0), 2146435072 |
| 501 | `[10, 5, 5, 6]` | [OR](#p2-or) [R5](#r5), [R5](#r5), [R6](#r6) |
| 502 | `[5, 1]` | [JREG](#p2-jreg) [R1](#r1) |
| 503 | `[17, 7, 4, 17]` | [SLTU](#p2-sltu) [R7](#r7), [R4](#r4), [R17](#r17) |
| 504 | `[8, 8, 12, 18]` | [SUB](#p2-sub) [R8](#r8), [R12](#r12), [R18](#r18) |
| 505 | `[8, 7, 8, 7]` | [SUB](#p2-sub) [R7](#r7), [R8](#r8), [R7](#r7) |
| 506 | `[8, 4, 4, 17]` | [SUB](#p2-sub) [R4](#r4), [R4](#r4), [R17](#r17) |
| 507 | `[10, 8, 4, 7]` | [OR](#p2-or) [R8](#r8), [R4](#r4), [R7](#r7) |
| 508 | `[3, 8, 0, 546]` | [BR](#p2-br) [R8](#r8), 0, 546 |
| 509 | `[0, 8, 0, 2]` | [ADDI](#p2-addi) [R8](#r8), [R0](#r0), 2 |
| 510 | `[17, 9, 13, 8]` | [SLTU](#p2-sltu) [R9](#r9), [R13](#r13), [R8](#r8) |
| 511 | `[3, 9, 1, 526]` | [BR](#p2-br) [R9](#r9), 1, 526 |
| 512 | `[2, 8, 7, 23]` | [SRLI](#p2-srli) [R8](#r8), [R7](#r7), 23 |
| 513 | `[3, 8, 1, 526]` | [BR](#p2-br) [R8](#r8), 1, 526 |
| 514 | `[0, 12, 0, 2]` | [ADDI](#p2-addi) [R12](#r12), [R0](#r0), 2 |
| 515 | `[2, 8, 4, 31]` | [SRLI](#p2-srli) [R8](#r8), [R4](#r4), 31 |
| 516 | `[16, 13, 7, 1]` | [SLLI](#p2-slli) [R13](#r13), [R7](#r7), 1 |
| 517 | `[10, 8, 13, 8]` | [OR](#p2-or) [R8](#r8), [R13](#r13), [R8](#r8) |
| 518 | `[0, 6, 6, -1]` | [ADDI](#p2-addi) [R6](#r6), [R6](#r6), -1 |
| 519 | `[16, 4, 4, 1]` | [SLLI](#p2-slli) [R4](#r4), [R4](#r4), 1 |
| 520 | `[17, 9, 6, 12]` | [SLTU](#p2-sltu) [R9](#r9), [R6](#r6), [R12](#r12) |
| 521 | `[3, 9, 1, 495]` | [BR](#p2-br) [R9](#r9), 1, 495 |
| 522 | `[2, 13, 7, 22]` | [SRLI](#p2-srli) [R13](#r13), [R7](#r7), 22 |
| 523 | `[0, 7, 8, 0]` | [ADDI](#p2-addi) [R7](#r7), [R8](#r8), 0 |
| 524 | `[3, 13, 0, 515]` | [BR](#p2-br) [R13](#r13), 0, 515 |
| 525 | `[4, 0, 495]` | [LINK](#p2-link) [R0](#r0), 495 |
| 526 | `[0, 6, 6, -1]` | [ADDI](#p2-addi) [R6](#r6), [R6](#r6), -1 |
| 527 | `[16, 6, 6, 20]` | [SLLI](#p2-slli) [R6](#r6), [R6](#r6), 20 |
| 528 | `[1, 12, 4, 7]` | [ANDI](#p2-andi) [R12](#r12), [R4](#r4), 7 |
| 529 | `[0, 8, 0, 1]` | [ADDI](#p2-addi) [R8](#r8), [R0](#r0), 1 |
| 530 | `[0, 13, 0, 4]` | [ADDI](#p2-addi) [R13](#r13), [R0](#r0), 4 |
| 531 | `[2, 4, 4, 3]` | [SRLI](#p2-srli) [R4](#r4), [R4](#r4), 3 |
| 532 | `[17, 9, 13, 12]` | [SLTU](#p2-sltu) [R9](#r9), [R13](#r13), [R12](#r12) |
| 533 | `[3, 9, 1, 537]` | [BR](#p2-br) [R9](#r9), 1, 537 |
| 534 | `[0, 12, 12, -4]` | [ADDI](#p2-addi) [R12](#r12), [R12](#r12), -4 |
| 535 | `[18, 8, 12, 0]` | [SEQZ](#p2-seqz) [R8](#r8), [R12](#r12), 0 |
| 536 | `[9, 8, 4, 8]` | [AND](#p2-and) [R8](#r8), [R4](#r4), [R8](#r8) |
| 537 | `[16, 12, 7, 29]` | [SLLI](#p2-slli) [R12](#r12), [R7](#r7), 29 |
| 538 | `[10, 12, 4, 12]` | [OR](#p2-or) [R12](#r12), [R4](#r4), [R12](#r12) |
| 539 | `[2, 7, 7, 3]` | [SRLI](#p2-srli) [R7](#r7), [R7](#r7), 3 |
| 540 | `[20, 6, 6, 7]` | [ADD](#p2-add) [R6](#r6), [R6](#r6), [R7](#r7) |
| 541 | `[20, 4, 12, 8]` | [ADD](#p2-add) [R4](#r4), [R12](#r12), [R8](#r8) |
| 542 | `[17, 7, 4, 12]` | [SLTU](#p2-sltu) [R7](#r7), [R4](#r4), [R12](#r12) |
| 543 | `[20, 6, 6, 7]` | [ADD](#p2-add) [R6](#r6), [R6](#r6), [R7](#r7) |
| 544 | `[10, 5, 6, 5]` | [OR](#p2-or) [R5](#r5), [R6](#r6), [R5](#r5) |
| 545 | `[5, 1]` | [JREG](#p2-jreg) [R1](#r1) |
| 546 | `[0, 4, 0, 0]` | [ADDI](#p2-addi) [R4](#r4), [R0](#r0), 0 |
| 547 | `[0, 5, 0, 0]` | [ADDI](#p2-addi) [R5](#r5), [R0](#r0), 0 |
| 548 | `[5, 1]` | [JREG](#p2-jreg) [R1](#r1) |
| 549 | `[0, 6, 4, 0]` | [ADDI](#p2-addi) [R6](#r6), [R4](#r4), 0 |
| 550 | `[0, 4, 0, 0]` | [ADDI](#p2-addi) [R4](#r4), [R0](#r0), 0 |
| 551 | `[2, 9, 5, 31]` | [SRLI](#p2-srli) [R9](#r9), [R5](#r5), 31 |
| 552 | `[3, 9, 1, 577]` | [BR](#p2-br) [R9](#r9), 1, 577 |
| 553 | `[16, 7, 5, 1]` | [SLLI](#p2-slli) [R7](#r7), [R5](#r5), 1 |
| 554 | `[2, 7, 7, 21]` | [SRLI](#p2-srli) [R7](#r7), [R7](#r7), 21 |
| 555 | `[0, 8, 0, 1023]` | [ADDI](#p2-addi) [R8](#r8), [R0](#r0), 1023 |
| 556 | `[17, 9, 7, 8]` | [SLTU](#p2-sltu) [R9](#r9), [R7](#r7), [R8](#r8) |
| 557 | `[3, 9, 1, 577]` | [BR](#p2-br) [R9](#r9), 1, 577 |
| 558 | `[0, 8, 0, 1054]` | [ADDI](#p2-addi) [R8](#r8), [R0](#r0), 1054 |
| 559 | `[0, 4, 0, -1]` | [ADDI](#p2-addi) [R4](#r4), [R0](#r0), -1 |
| 560 | `[17, 9, 8, 7]` | [SLTU](#p2-sltu) [R9](#r9), [R8](#r8), [R7](#r7) |
| 561 | `[3, 9, 1, 577]` | [BR](#p2-br) [R9](#r9), 1, 577 |
| 562 | `[0, 4, 0, 1048576]` | [ADDI](#p2-addi) [R4](#r4), [R0](#r0), 1048576 |
| 563 | `[0, 8, 4, -1]` | [ADDI](#p2-addi) [R8](#r8), [R4](#r4), -1 |
| 564 | `[9, 5, 5, 8]` | [AND](#p2-and) [R5](#r5), [R5](#r5), [R8](#r8) |
| 565 | `[19, 4, 6, 0]` | [SNEZ](#p2-snez) [R4](#r4), [R6](#r6), 0 |
| 566 | `[20, 5, 5, 4]` | [ADD](#p2-add) [R5](#r5), [R5](#r5), [R4](#r4) |
| 567 | `[0, 4, 6, -1]` | [ADDI](#p2-addi) [R4](#r4), [R6](#r6), -1 |
| 568 | `[0, 4, 4, 1]` | [ADDI](#p2-addi) [R4](#r4), [R4](#r4), 1 |
| 569 | `[18, 6, 4, 0]` | [SEQZ](#p2-seqz) [R6](#r6), [R4](#r4), 0 |
| 570 | `[20, 8, 6, 8]` | [ADD](#p2-add) [R8](#r8), [R6](#r6), [R8](#r8) |
| 571 | `[0, 6, 0, 1043]` | [ADDI](#p2-addi) [R6](#r6), [R0](#r0), 1043 |
| 572 | `[8, 6, 6, 7]` | [SUB](#p2-sub) [R6](#r6), [R6](#r6), [R7](#r7) |
| 573 | `[20, 5, 5, 8]` | [ADD](#p2-add) [R5](#r5), [R5](#r5), [R8](#r8) |
| 574 | `[2, 9, 6, 31]` | [SRLI](#p2-srli) [R9](#r9), [R6](#r6), 31 |
| 575 | `[3, 9, 1, 578]` | [BR](#p2-br) [R9](#r9), 1, 578 |
| 576 | `[15, 4, 5, 6]` | [SRL](#p2-srl) [R4](#r4), [R5](#r5), [R6](#r6) |
| 577 | `[5, 1]` | [JREG](#p2-jreg) [R1](#r1) |
| 578 | `[0, 6, 0, 1075]` | [ADDI](#p2-addi) [R6](#r6), [R0](#r0), 1075 |
| 579 | `[8, 6, 6, 7]` | [SUB](#p2-sub) [R6](#r6), [R6](#r6), [R7](#r7) |
| 580 | `[12, 7, 6, -1]` | [XORI](#p2-xori) [R7](#r7), [R6](#r6), -1 |
| 581 | `[16, 5, 5, 1]` | [SLLI](#p2-slli) [R5](#r5), [R5](#r5), 1 |
| 582 | `[14, 5, 5, 7]` | [SLL](#p2-sll) [R5](#r5), [R5](#r5), [R7](#r7) |
| 583 | `[15, 4, 4, 6]` | [SRL](#p2-srl) [R4](#r4), [R4](#r4), [R6](#r6) |
| 584 | `[10, 4, 4, 5]` | [OR](#p2-or) [R4](#r4), [R4](#r4), [R5](#r5) |
| 585 | `[5, 1]` | [JREG](#p2-jreg) [R1](#r1) |

</details>

## MMIO with software multiply

<a id="32b-32r-24i-valeria"></a>**[32b-32r-24i-Valeria](#candidate-id)**. All data values are 32 bits wide. The [register layout](#regs) and [hardwired control](../../README.md#hardware-control-contract) apply here.

**One [test case](#cases) on this machine.** The [power program](../../examples/power.c) reads 3 and 5, then writes 243. This run takes 178 [executed instructions](#executed) and 191 [estimated clock ticks](#cycles).

[Opcode map](#opcode): 0 [ADDI](#p3-addi), 1 [ANDI](#p3-andi), 2 [SRLI](#p3-srli), 3 [BR](#p3-br), 4 [LINK](#p3-link), 5 [JREG](#p3-jreg), 6 [LW](#p3-lw), 7 [SW](#p3-sw), 8 [SUB](#p3-sub), 9 [AND](#p3-and), 10 [OR](#p3-or), 11 [XOR](#p3-xor), 12 [XORI](#p3-xori), 13 [ORI](#p3-ori), 14 [SLL](#p3-sll), 15 [SRL](#p3-srl), 16 [SLLI](#p3-slli), 17 [SLTU](#p3-sltu), 18 [SEQZ](#p3-seqz), 19 [SNEZ](#p3-snez), 20 [ADD](#p3-add), 21 [MULH](#p3-mulh), 22 [DIVU](#p3-divu), 23 [REMU](#p3-remu).

| [Opcode](#opcode) | Instruction and [operands](#operands) | What it does |
|---:|---|---|
| 0 | <a id="p3-addi"></a>`ADDI` [dst](#operands), [src](#operands), [constant](#operands) | Add the [constant](#operands) to [src](#operands) and store the low 32 bits in [dst](#operands). |
| 1 | <a id="p3-andi"></a>`ANDI` [dst](#operands), [src](#operands), [mask](#operands) | Keep the bits of [src](#operands) whose [mask](#operands) bits are 1. Store the result in [dst](#operands). |
| 2 | <a id="p3-srli"></a>`SRLI` [dst](#operands), [src](#operands), count | Shift [src](#operands) [right](#operands) by the stored count, filling from the [left](#operands) with zeros. |
| 3 | <a id="p3-br"></a>`BR` [src](#operands), test, [target](#operands) | Jump to the absolute instruction address [target](#operands) when [src](#operands) is zero (test 0) or nonzero (test 1). Otherwise continue to the next instruction. |
| 4 | <a id="p3-link"></a>`LINK` [dst](#operands), [target](#operands) | Save the address of the next instruction in [dst](#operands), then jump to [target](#operands). Using [R0](#r0) discards the saved address. |
| 5 | <a id="p3-jreg"></a>`JREG` [src](#operands) | Jump to the address in [src](#operands). Returning to the initial return address 0xFFFFFFFF ends the simulation. |
| 6 | <a id="p3-lw"></a>`LW` [dst](#operands), base, [offset](#operands) | Read one 32-bit [word](#size) at byte address base + [offset](#operands) into [dst](#operands). The address must be divisible by four. Addresses 0x1000 and 0x1004 read the two [device](#io) inputs. |
| 7 | <a id="p3-sw"></a>`SW` [src](#operands), base, [offset](#operands) | Write [src](#operands) as one 32-bit [word](#size) at byte address base + [offset](#operands). The address must be divisible by four. Address 0x1008 sends the result to the [device](#io). |
| 8 | <a id="p3-sub"></a>`SUB` [dst](#operands), [left](#operands), [right](#operands) | Subtract [right](#operands) from [left](#operands) and store the low 32 bits in [dst](#operands). |
| 9 | <a id="p3-and"></a>`AND` [dst](#operands), [left](#operands), [right](#operands) | Set each result bit when both corresponding input bits are 1. |
| 10 | <a id="p3-or"></a>`OR` [dst](#operands), [left](#operands), [right](#operands) | Set each result bit when either or both corresponding input bits are 1. |
| 11 | <a id="p3-xor"></a>`XOR` [dst](#operands), [left](#operands), [right](#operands) | Set each result bit when the corresponding input bits differ. |
| 12 | <a id="p3-xori"></a>`XORI` [dst](#operands), [src](#operands), [mask](#operands) | Flip the bits of [src](#operands) selected by the [constant](#operands) [mask](#operands). |
| 13 | <a id="p3-ori"></a>`ORI` [dst](#operands), [src](#operands), [mask](#operands) | Set the bits selected by the [constant](#operands) [mask](#operands) and keep the other bits of [src](#operands). |
| 14 | <a id="p3-sll"></a>`SLL` [dst](#operands), [src](#operands), [countReg](#operands) | Shift [src](#operands) [left](#operands), dropping bits above bit 31 and filling with zeros. The low five bits of [countReg](#operands) give the shift count. |
| 15 | <a id="p3-srl"></a>`SRL` [dst](#operands), [src](#operands), [countReg](#operands) | Shift [src](#operands) [right](#operands), filling with zeros. The low five bits of [countReg](#operands) give the shift count. |
| 16 | <a id="p3-slli"></a>`SLLI` [dst](#operands), [src](#operands), count | Shift [src](#operands) [left](#operands) by the stored count, filling with zeros and keeping the low 32 bits. |
| 17 | <a id="p3-sltu"></a>`SLTU` [dst](#operands), [left](#operands), [right](#operands) | Store 1 if [left](#operands) is smaller than [right](#operands) when both are read as unsigned integers. Otherwise store 0. |
| 18 | <a id="p3-seqz"></a>`SEQZ` [dst](#operands), [src](#operands), 0 | Store 1 if [src](#operands) is zero, or 0 otherwise. The trailing field is unused. |
| 19 | <a id="p3-snez"></a>`SNEZ` [dst](#operands), [src](#operands), 0 | Store 1 if [src](#operands) is nonzero, or 0 otherwise. The trailing field is unused. |
| 20 | <a id="p3-add"></a>`ADD` [dst](#operands), [left](#operands), [right](#operands) | Add both source [registers](#regs) and store the low 32 bits in [dst](#operands). |
| 21 | <a id="p3-mulh"></a>`MULH` [dst](#operands), [left](#operands), [right](#operands) | Interpret both [registers](#regs) as signed 32-bit integers, multiply them and store bits 32–63 of the product. |
| 22 | <a id="p3-divu"></a>`DIVU` [dst](#operands), [left](#operands), [right](#operands) | Store the whole-number quotient of unsigned [left](#operands) divided by unsigned [right](#operands). A zero divisor produces 0xFFFFFFFF. |
| 23 | <a id="p3-remu"></a>`REMU` [dst](#operands), [left](#operands), [right](#operands) | Store the remainder of unsigned [left](#operands) divided by unsigned [right](#operands). A zero divisor returns [left](#operands). |

| Program | [Test cases](#cases) | [Start address](#start) ([entry PC](#start)) | [Program size](#size) ([words](#size)) | [Instructions executed across cases](#executed) | [Estimated clock ticks](#cycles) |
|---|---:|---:|---:|---:|---:|
| [examples/power.c](../../examples/power.c) | 6 | 34 | 46 | 1,374 | 1,452 |
| [examples/operators.c](../../examples/operators.c) | 13 | 0 | 114 | 3,974 | 5,404 |
| [examples/numeric.c](../../examples/numeric.c) | 13 | 0 | 598 | 34,865 | 35,649 |

<details>
<summary><a href="../../examples/power.c">examples/power.c</a> — 46 <a href="#size">words</a></summary>

| [PC](#start) | [Encoded word](#opcode) | [Assembly](#opcode) |
|---:|---|---|
| 0 | `[3, 5, 0, 32]` | [BR](#p3-br) [R5](#r5), 0, 32 |
| 1 | `[0, 6, 4, 0]` | [ADDI](#p3-addi) [R6](#r6), [R4](#r4), 0 |
| 2 | `[0, 4, 0, 1]` | [ADDI](#p3-addi) [R4](#r4), [R0](#r0), 1 |
| 3 | `[4, 0, 26]` | [LINK](#p3-link) [R0](#r0), 26 |
| 4 | `[0, 9, 7, 0]` | [ADDI](#p3-addi) [R9](#r9), [R7](#r7), 0 |
| 5 | `[0, 10, 4, 0]` | [ADDI](#p3-addi) [R10](#r10), [R4](#r4), 0 |
| 6 | `[0, 4, 0, 0]` | [ADDI](#p3-addi) [R4](#r4), [R0](#r0), 0 |
| 7 | `[3, 10, 0, 14]` | [BR](#p3-br) [R10](#r10), 0, 14 |
| 8 | `[1, 11, 10, 1]` | [ANDI](#p3-andi) [R11](#r11), [R10](#r10), 1 |
| 9 | `[3, 11, 0, 11]` | [BR](#p3-br) [R11](#r11), 0, 11 |
| 10 | `[20, 4, 4, 9]` | [ADD](#p3-add) [R4](#r4), [R4](#r4), [R9](#r9) |
| 11 | `[20, 9, 9, 9]` | [ADD](#p3-add) [R9](#r9), [R9](#r9), [R9](#r9) |
| 12 | `[2, 10, 10, 1]` | [SRLI](#p3-srli) [R10](#r10), [R10](#r10), 1 |
| 13 | `[4, 0, 7]` | [LINK](#p3-link) [R0](#r0), 7 |
| 14 | `[2, 5, 5, 1]` | [SRLI](#p3-srli) [R5](#r5), [R5](#r5), 1 |
| 15 | `[0, 9, 6, 0]` | [ADDI](#p3-addi) [R9](#r9), [R6](#r6), 0 |
| 16 | `[0, 10, 6, 0]` | [ADDI](#p3-addi) [R10](#r10), [R6](#r6), 0 |
| 17 | `[0, 6, 0, 0]` | [ADDI](#p3-addi) [R6](#r6), [R0](#r0), 0 |
| 18 | `[3, 10, 0, 25]` | [BR](#p3-br) [R10](#r10), 0, 25 |
| 19 | `[1, 11, 10, 1]` | [ANDI](#p3-andi) [R11](#r11), [R10](#r10), 1 |
| 20 | `[3, 11, 0, 22]` | [BR](#p3-br) [R11](#r11), 0, 22 |
| 21 | `[20, 6, 6, 9]` | [ADD](#p3-add) [R6](#r6), [R6](#r6), [R9](#r9) |
| 22 | `[20, 9, 9, 9]` | [ADD](#p3-add) [R9](#r9), [R9](#r9), [R9](#r9) |
| 23 | `[2, 10, 10, 1]` | [SRLI](#p3-srli) [R10](#r10), [R10](#r10), 1 |
| 24 | `[4, 0, 18]` | [LINK](#p3-link) [R0](#r0), 18 |
| 25 | `[3, 5, 0, 31]` | [BR](#p3-br) [R5](#r5), 0, 31 |
| 26 | `[1, 8, 5, 1]` | [ANDI](#p3-andi) [R8](#r8), [R5](#r5), 1 |
| 27 | `[0, 7, 6, 0]` | [ADDI](#p3-addi) [R7](#r7), [R6](#r6), 0 |
| 28 | `[3, 8, 1, 4]` | [BR](#p3-br) [R8](#r8), 1, 4 |
| 29 | `[0, 7, 0, 1]` | [ADDI](#p3-addi) [R7](#r7), [R0](#r0), 1 |
| 30 | `[4, 0, 4]` | [LINK](#p3-link) [R0](#r0), 4 |
| 31 | `[5, 1]` | [JREG](#p3-jreg) [R1](#r1) |
| 32 | `[0, 4, 0, 1]` | [ADDI](#p3-addi) [R4](#r4), [R0](#r0), 1 |
| 33 | `[5, 1]` | [JREG](#p3-jreg) [R1](#r1) |
| 34 | `[0, 2, 2, -16]` | [ADDI](#p3-addi) [R2](#r2), [R2](#r2), -16 |
| 35 | `[7, 1, 2, 12]` | [SW](#p3-sw) [R1](#r1), [R2](#r2), 12 |
| 36 | `[7, 3, 2, 8]` | [SW](#p3-sw) [R3](#r3), [R2](#r2), 8 |
| 37 | `[0, 3, 4, 0]` | [ADDI](#p3-addi) [R3](#r3), [R4](#r4), 0 |
| 38 | `[6, 4, 4, 0]` | [LW](#p3-lw) [R4](#r4), [R4](#r4), 0 |
| 39 | `[6, 5, 3, 4]` | [LW](#p3-lw) [R5](#r5), [R3](#r3), 4 |
| 40 | `[4, 1, 0]` | [LINK](#p3-link) [R1](#r1), 0 |
| 41 | `[7, 4, 3, 8]` | [SW](#p3-sw) [R4](#r4), [R3](#r3), 8 |
| 42 | `[6, 1, 2, 12]` | [LW](#p3-lw) [R1](#r1), [R2](#r2), 12 |
| 43 | `[6, 3, 2, 8]` | [LW](#p3-lw) [R3](#r3), [R2](#r2), 8 |
| 44 | `[0, 2, 2, 16]` | [ADDI](#p3-addi) [R2](#r2), [R2](#r2), 16 |
| 45 | `[5, 1]` | [JREG](#p3-jreg) [R1](#r1) |

</details>

<details>
<summary><a href="../../examples/operators.c">examples/operators.c</a> — 114 <a href="#size">words</a></summary>

| [PC](#start) | [Encoded word](#opcode) | [Assembly](#opcode) |
|---:|---|---|
| 0 | `[0, 2, 2, -16]` | [ADDI](#p3-addi) [R2](#r2), [R2](#r2), -16 |
| 1 | `[7, 1, 2, 12]` | [SW](#p3-sw) [R1](#r1), [R2](#r2), 12 |
| 2 | `[7, 3, 2, 8]` | [SW](#p3-sw) [R3](#r3), [R2](#r2), 8 |
| 3 | `[0, 3, 4, 0]` | [ADDI](#p3-addi) [R3](#r3), [R4](#r4), 0 |
| 4 | `[6, 4, 4, 0]` | [LW](#p3-lw) [R4](#r4), [R4](#r4), 0 |
| 5 | `[6, 5, 3, 4]` | [LW](#p3-lw) [R5](#r5), [R3](#r3), 4 |
| 6 | `[4, 1, 12]` | [LINK](#p3-link) [R1](#r1), 12 |
| 7 | `[7, 4, 3, 8]` | [SW](#p3-sw) [R4](#r4), [R3](#r3), 8 |
| 8 | `[6, 1, 2, 12]` | [LW](#p3-lw) [R1](#r1), [R2](#r2), 12 |
| 9 | `[6, 3, 2, 8]` | [LW](#p3-lw) [R3](#r3), [R2](#r2), 8 |
| 10 | `[0, 2, 2, 16]` | [ADDI](#p3-addi) [R2](#r2), [R2](#r2), 16 |
| 11 | `[5, 1]` | [JREG](#p3-jreg) [R1](#r1) |
| 12 | `[0, 2, 2, -16]` | [ADDI](#p3-addi) [R2](#r2), [R2](#r2), -16 |
| 13 | `[11, 12, 4, 5]` | [XOR](#p3-xor) [R12](#r12), [R4](#r4), [R5](#r5) |
| 14 | `[19, 13, 12, 0]` | [SNEZ](#p3-snez) [R13](#r13), [R12](#r12), 0 |
| 15 | `[17, 14, 4, 5]` | [SLTU](#p3-sltu) [R14](#r14), [R4](#r4), [R5](#r5) |
| 16 | `[12, 15, 14, 1]` | [XORI](#p3-xori) [R15](#r15), [R14](#r14), 1 |
| 17 | `[17, 16, 5, 4]` | [SLTU](#p3-sltu) [R16](#r16), [R5](#r5), [R4](#r4) |
| 18 | `[12, 17, 16, 1]` | [XORI](#p3-xori) [R17](#r17), [R16](#r16), 1 |
| 19 | `[7, 4, 2, 12]` | [SW](#p3-sw) [R4](#r4), [R2](#r2), 12 |
| 20 | `[7, 5, 2, 8]` | [SW](#p3-sw) [R5](#r5), [R2](#r2), 8 |
| 21 | `[6, 8, 2, 12]` | [LW](#p3-lw) [R8](#r8), [R2](#r2), 12 |
| 22 | `[6, 6, 2, 8]` | [LW](#p3-lw) [R6](#r6), [R2](#r2), 8 |
| 23 | `[13, 7, 5, 1]` | [ORI](#p3-ori) [R7](#r7), [R5](#r5), 1 |
| 24 | `[22, 18, 4, 7]` | [DIVU](#p3-divu) [R18](#r18), [R4](#r4), [R7](#r7) |
| 25 | `[0, 9, 18, 0]` | [ADDI](#p3-addi) [R9](#r9), [R18](#r18), 0 |
| 26 | `[0, 10, 7, 0]` | [ADDI](#p3-addi) [R10](#r10), [R7](#r7), 0 |
| 27 | `[0, 19, 0, 0]` | [ADDI](#p3-addi) [R19](#r19), [R0](#r0), 0 |
| 28 | `[3, 10, 0, 35]` | [BR](#p3-br) [R10](#r10), 0, 35 |
| 29 | `[1, 11, 10, 1]` | [ANDI](#p3-andi) [R11](#r11), [R10](#r10), 1 |
| 30 | `[3, 11, 0, 32]` | [BR](#p3-br) [R11](#r11), 0, 32 |
| 31 | `[20, 19, 19, 9]` | [ADD](#p3-add) [R19](#r19), [R19](#r19), [R9](#r9) |
| 32 | `[20, 9, 9, 9]` | [ADD](#p3-add) [R9](#r9), [R9](#r9), [R9](#r9) |
| 33 | `[2, 10, 10, 1]` | [SRLI](#p3-srli) [R10](#r10), [R10](#r10), 1 |
| 34 | `[4, 0, 28]` | [LINK](#p3-link) [R0](#r0), 28 |
| 35 | `[8, 19, 4, 19]` | [SUB](#p3-sub) [R19](#r19), [R4](#r4), [R19](#r19) |
| 36 | `[20, 20, 5, 4]` | [ADD](#p3-add) [R20](#r20), [R5](#r5), [R4](#r4) |
| 37 | `[8, 21, 4, 5]` | [SUB](#p3-sub) [R21](#r21), [R4](#r4), [R5](#r5) |
| 38 | `[0, 9, 20, 0]` | [ADDI](#p3-addi) [R9](#r9), [R20](#r20), 0 |
| 39 | `[0, 10, 21, 0]` | [ADDI](#p3-addi) [R10](#r10), [R21](#r21), 0 |
| 40 | `[0, 20, 0, 0]` | [ADDI](#p3-addi) [R20](#r20), [R0](#r0), 0 |
| 41 | `[3, 10, 0, 48]` | [BR](#p3-br) [R10](#r10), 0, 48 |
| 42 | `[1, 11, 10, 1]` | [ANDI](#p3-andi) [R11](#r11), [R10](#r10), 1 |
| 43 | `[3, 11, 0, 45]` | [BR](#p3-br) [R11](#r11), 0, 45 |
| 44 | `[20, 20, 20, 9]` | [ADD](#p3-add) [R20](#r20), [R20](#r20), [R9](#r9) |
| 45 | `[20, 9, 9, 9]` | [ADD](#p3-add) [R9](#r9), [R9](#r9), [R9](#r9) |
| 46 | `[2, 10, 10, 1]` | [SRLI](#p3-srli) [R10](#r10), [R10](#r10), 1 |
| 47 | `[4, 0, 41]` | [LINK](#p3-link) [R0](#r0), 41 |
| 48 | `[11, 18, 18, 20]` | [XOR](#p3-xor) [R18](#r18), [R18](#r18), [R20](#r20) |
| 49 | `[11, 18, 18, 19]` | [XOR](#p3-xor) [R18](#r18), [R18](#r18), [R19](#r19) |
| 50 | `[14, 19, 4, 5]` | [SLL](#p3-sll) [R19](#r19), [R4](#r4), [R5](#r5) |
| 51 | `[15, 20, 4, 5]` | [SRL](#p3-srl) [R20](#r20), [R4](#r4), [R5](#r5) |
| 52 | `[10, 19, 19, 20]` | [OR](#p3-or) [R19](#r19), [R19](#r19), [R20](#r20) |
| 53 | `[12, 20, 4, -1]` | [XORI](#p3-xori) [R20](#r20), [R4](#r4), -1 |
| 54 | `[9, 20, 20, 5]` | [AND](#p3-and) [R20](#r20), [R20](#r20), [R5](#r5) |
| 55 | `[8, 21, 0, 5]` | [SUB](#p3-sub) [R21](#r21), [R0](#r0), [R5](#r5) |
| 56 | `[10, 21, 21, 4]` | [OR](#p3-or) [R21](#r21), [R21](#r21), [R4](#r4) |
| 57 | `[11, 20, 20, 21]` | [XOR](#p3-xor) [R20](#r20), [R20](#r20), [R21](#r21) |
| 58 | `[20, 19, 19, 20]` | [ADD](#p3-add) [R19](#r19), [R19](#r19), [R20](#r20) |
| 59 | `[20, 18, 19, 18]` | [ADD](#p3-add) [R18](#r18), [R19](#r19), [R18](#r18) |
| 60 | `[16, 16, 16, 1]` | [SLLI](#p3-slli) [R16](#r16), [R16](#r16), 1 |
| 61 | `[10, 14, 16, 14]` | [OR](#p3-or) [R14](#r14), [R16](#r16), [R14](#r14) |
| 62 | `[16, 17, 17, 2]` | [SLLI](#p3-slli) [R17](#r17), [R17](#r17), 2 |
| 63 | `[10, 14, 14, 17]` | [OR](#p3-or) [R14](#r14), [R14](#r14), [R17](#r17) |
| 64 | `[16, 15, 15, 3]` | [SLLI](#p3-slli) [R15](#r15), [R15](#r15), 3 |
| 65 | `[10, 14, 14, 15]` | [OR](#p3-or) [R14](#r14), [R14](#r14), [R15](#r15) |
| 66 | `[11, 14, 18, 14]` | [XOR](#p3-xor) [R14](#r14), [R18](#r18), [R14](#r14) |
| 67 | `[18, 12, 12, 0]` | [SEQZ](#p3-seqz) [R12](#r12), [R12](#r12), 0 |
| 68 | `[16, 13, 13, 1]` | [SLLI](#p3-slli) [R13](#r13), [R13](#r13), 1 |
| 69 | `[10, 12, 13, 12]` | [OR](#p3-or) [R12](#r12), [R13](#r13), [R12](#r12) |
| 70 | `[20, 12, 14, 12]` | [ADD](#p3-add) [R12](#r12), [R14](#r14), [R12](#r12) |
| 71 | `[3, 4, 0, 74]` | [BR](#p3-br) [R4](#r4), 0, 74 |
| 72 | `[0, 8, 8, 1]` | [ADDI](#p3-addi) [R8](#r8), [R8](#r8), 1 |
| 73 | `[3, 8, 1, 77]` | [BR](#p3-br) [R8](#r8), 1, 77 |
| 74 | `[3, 5, 1, 78]` | [BR](#p3-br) [R5](#r5), 1, 78 |
| 75 | `[0, 6, 6, -1]` | [ADDI](#p3-addi) [R6](#r6), [R6](#r6), -1 |
| 76 | `[3, 6, 0, 78]` | [BR](#p3-br) [R6](#r6), 0, 78 |
| 77 | `[11, 12, 8, 12]` | [XOR](#p3-xor) [R12](#r12), [R8](#r8), [R12](#r12) |
| 78 | `[1, 13, 5, 31]` | [ANDI](#p3-andi) [R13](#r13), [R5](#r5), 31 |
| 79 | `[0, 14, 5, 0]` | [ADDI](#p3-addi) [R14](#r14), [R5](#r5), 0 |
| 80 | `[3, 4, 0, 82]` | [BR](#p3-br) [R4](#r4), 0, 82 |
| 81 | `[0, 14, 6, 0]` | [ADDI](#p3-addi) [R14](#r14), [R6](#r6), 0 |
| 82 | `[20, 12, 12, 14]` | [ADD](#p3-add) [R12](#r12), [R12](#r12), [R14](#r14) |
| 83 | `[8, 14, 5, 4]` | [SUB](#p3-sub) [R14](#r14), [R5](#r5), [R4](#r4) |
| 84 | `[20, 8, 14, 8]` | [ADD](#p3-add) [R8](#r8), [R14](#r14), [R8](#r8) |
| 85 | `[0, 9, 8, 0]` | [ADDI](#p3-addi) [R9](#r9), [R8](#r8), 0 |
| 86 | `[0, 10, 7, 0]` | [ADDI](#p3-addi) [R10](#r10), [R7](#r7), 0 |
| 87 | `[0, 8, 0, 0]` | [ADDI](#p3-addi) [R8](#r8), [R0](#r0), 0 |
| 88 | `[3, 10, 0, 95]` | [BR](#p3-br) [R10](#r10), 0, 95 |
| 89 | `[1, 11, 10, 1]` | [ANDI](#p3-andi) [R11](#r11), [R10](#r10), 1 |
| 90 | `[3, 11, 0, 92]` | [BR](#p3-br) [R11](#r11), 0, 92 |
| 91 | `[20, 8, 8, 9]` | [ADD](#p3-add) [R8](#r8), [R8](#r8), [R9](#r9) |
| 92 | `[20, 9, 9, 9]` | [ADD](#p3-add) [R9](#r9), [R9](#r9), [R9](#r9) |
| 93 | `[2, 10, 10, 1]` | [SRLI](#p3-srli) [R10](#r10), [R10](#r10), 1 |
| 94 | `[4, 0, 88]` | [LINK](#p3-link) [R0](#r0), 88 |
| 95 | `[22, 7, 8, 7]` | [DIVU](#p3-divu) [R7](#r7), [R8](#r8), [R7](#r7) |
| 96 | `[13, 8, 4, 1]` | [ORI](#p3-ori) [R8](#r8), [R4](#r4), 1 |
| 97 | `[23, 7, 7, 8]` | [REMU](#p3-remu) [R7](#r7), [R7](#r7), [R8](#r8) |
| 98 | `[0, 8, 0, -1]` | [ADDI](#p3-addi) [R8](#r8), [R0](#r0), -1 |
| 99 | `[15, 8, 8, 13]` | [SRL](#p3-srl) [R8](#r8), [R8](#r8), [R13](#r13) |
| 100 | `[9, 4, 8, 4]` | [AND](#p3-and) [R4](#r4), [R8](#r8), [R4](#r4) |
| 101 | `[9, 4, 4, 7]` | [AND](#p3-and) [R4](#r4), [R4](#r4), [R7](#r7) |
| 102 | `[10, 4, 4, 5]` | [OR](#p3-or) [R4](#r4), [R4](#r4), [R5](#r5) |
| 103 | `[11, 4, 4, 6]` | [XOR](#p3-xor) [R4](#r4), [R4](#r4), [R6](#r6) |
| 104 | `[0, 7, 4, 1]` | [ADDI](#p3-addi) [R7](#r7), [R4](#r4), 1 |
| 105 | `[11, 6, 7, 6]` | [XOR](#p3-xor) [R6](#r6), [R7](#r7), [R6](#r6) |
| 106 | `[20, 6, 12, 6]` | [ADD](#p3-add) [R6](#r6), [R12](#r12), [R6](#r6) |
| 107 | `[16, 5, 5, 16]` | [SLLI](#p3-slli) [R5](#r5), [R5](#r5), 16 |
| 108 | `[2, 5, 5, 16]` | [SRLI](#p3-srli) [R5](#r5), [R5](#r5), 16 |
| 109 | `[11, 5, 6, 5]` | [XOR](#p3-xor) [R5](#r5), [R6](#r6), [R5](#r5) |
| 110 | `[20, 4, 4, 5]` | [ADD](#p3-add) [R4](#r4), [R4](#r4), [R5](#r5) |
| 111 | `[0, 4, 4, 13]` | [ADDI](#p3-addi) [R4](#r4), [R4](#r4), 13 |
| 112 | `[0, 2, 2, 16]` | [ADDI](#p3-addi) [R2](#r2), [R2](#r2), 16 |
| 113 | `[5, 1]` | [JREG](#p3-jreg) [R1](#r1) |

</details>

<details>
<summary><a href="../../examples/numeric.c">examples/numeric.c</a> — 598 <a href="#size">words</a></summary>

| [PC](#start) | [Encoded word](#opcode) | [Assembly](#opcode) |
|---:|---|---|
| 0 | `[0, 2, 2, -16]` | [ADDI](#p3-addi) [R2](#r2), [R2](#r2), -16 |
| 1 | `[7, 1, 2, 12]` | [SW](#p3-sw) [R1](#r1), [R2](#r2), 12 |
| 2 | `[7, 3, 2, 8]` | [SW](#p3-sw) [R3](#r3), [R2](#r2), 8 |
| 3 | `[0, 3, 4, 0]` | [ADDI](#p3-addi) [R3](#r3), [R4](#r4), 0 |
| 4 | `[6, 4, 4, 0]` | [LW](#p3-lw) [R4](#r4), [R4](#r4), 0 |
| 5 | `[6, 5, 3, 4]` | [LW](#p3-lw) [R5](#r5), [R3](#r3), 4 |
| 6 | `[4, 1, 12]` | [LINK](#p3-link) [R1](#r1), 12 |
| 7 | `[7, 4, 3, 8]` | [SW](#p3-sw) [R4](#r4), [R3](#r3), 8 |
| 8 | `[6, 1, 2, 12]` | [LW](#p3-lw) [R1](#r1), [R2](#r2), 12 |
| 9 | `[6, 3, 2, 8]` | [LW](#p3-lw) [R3](#r3), [R2](#r2), 8 |
| 10 | `[0, 2, 2, 16]` | [ADDI](#p3-addi) [R2](#r2), [R2](#r2), 16 |
| 11 | `[5, 1]` | [JREG](#p3-jreg) [R1](#r1) |
| 12 | `[0, 2, 2, -32]` | [ADDI](#p3-addi) [R2](#r2), [R2](#r2), -32 |
| 13 | `[7, 1, 2, 28]` | [SW](#p3-sw) [R1](#r1), [R2](#r2), 28 |
| 14 | `[7, 3, 2, 24]` | [SW](#p3-sw) [R3](#r3), [R2](#r2), 24 |
| 15 | `[7, 22, 2, 20]` | [SW](#p3-sw) [R22](#r22), [R2](#r2), 20 |
| 16 | `[7, 23, 2, 16]` | [SW](#p3-sw) [R23](#r23), [R2](#r2), 16 |
| 17 | `[7, 24, 2, 12]` | [SW](#p3-sw) [R24](#r24), [R2](#r2), 12 |
| 18 | `[7, 25, 2, 8]` | [SW](#p3-sw) [R25](#r25), [R2](#r2), 8 |
| 19 | `[0, 22, 5, 0]` | [ADDI](#p3-addi) [R22](#r22), [R5](#r5), 0 |
| 20 | `[0, 23, 4, 0]` | [ADDI](#p3-addi) [R23](#r23), [R4](#r4), 0 |
| 21 | `[0, 4, 0, 65536]` | [ADDI](#p3-addi) [R4](#r4), [R0](#r0), 65536 |
| 22 | `[0, 4, 4, -1]` | [ADDI](#p3-addi) [R4](#r4), [R4](#r4), -1 |
| 23 | `[9, 5, 23, 4]` | [AND](#p3-and) [R5](#r5), [R23](#r23), [R4](#r4) |
| 24 | `[0, 6, 0, 4294934528]` | [ADDI](#p3-addi) [R6](#r6), [R0](#r0), 4294934528 |
| 25 | `[20, 5, 5, 6]` | [ADD](#p3-add) [R5](#r5), [R5](#r5), [R6](#r6) |
| 26 | `[9, 4, 22, 4]` | [AND](#p3-and) [R4](#r4), [R22](#r22), [R4](#r4) |
| 27 | `[0, 24, 4, 1]` | [ADDI](#p3-addi) [R24](#r24), [R4](#r4), 1 |
| 28 | `[21, 4, 5, 24]` | [MULH](#p3-mulh) [R4](#r4), [R5](#r5), [R24](#r24) |
| 29 | `[0, 9, 5, 0]` | [ADDI](#p3-addi) [R9](#r9), [R5](#r5), 0 |
| 30 | `[0, 10, 24, 0]` | [ADDI](#p3-addi) [R10](#r10), [R24](#r24), 0 |
| 31 | `[0, 5, 0, 0]` | [ADDI](#p3-addi) [R5](#r5), [R0](#r0), 0 |
| 32 | `[3, 10, 0, 39]` | [BR](#p3-br) [R10](#r10), 0, 39 |
| 33 | `[1, 11, 10, 1]` | [ANDI](#p3-andi) [R11](#r11), [R10](#r10), 1 |
| 34 | `[3, 11, 0, 36]` | [BR](#p3-br) [R11](#r11), 0, 36 |
| 35 | `[20, 5, 5, 9]` | [ADD](#p3-add) [R5](#r5), [R5](#r5), [R9](#r9) |
| 36 | `[20, 9, 9, 9]` | [ADD](#p3-add) [R9](#r9), [R9](#r9), [R9](#r9) |
| 37 | `[2, 10, 10, 1]` | [SRLI](#p3-srli) [R10](#r10), [R10](#r10), 1 |
| 38 | `[4, 0, 32]` | [LINK](#p3-link) [R0](#r0), 32 |
| 39 | `[0, 3, 5, 17]` | [ADDI](#p3-addi) [R3](#r3), [R5](#r5), 17 |
| 40 | `[17, 5, 3, 5]` | [SLTU](#p3-sltu) [R5](#r5), [R3](#r3), [R5](#r5) |
| 41 | `[20, 5, 4, 5]` | [ADD](#p3-add) [R5](#r5), [R4](#r4), [R5](#r5) |
| 42 | `[0, 4, 3, 0]` | [ADDI](#p3-addi) [R4](#r4), [R3](#r3), 0 |
| 43 | `[0, 6, 24, 0]` | [ADDI](#p3-addi) [R6](#r6), [R24](#r24), 0 |
| 44 | `[0, 7, 0, 0]` | [ADDI](#p3-addi) [R7](#r7), [R0](#r0), 0 |
| 45 | `[4, 1, 85]` | [LINK](#p3-link) [R1](#r1), 85 |
| 46 | `[0, 25, 4, 0]` | [ADDI](#p3-addi) [R25](#r25), [R4](#r4), 0 |
| 47 | `[0, 9, 4, 0]` | [ADDI](#p3-addi) [R9](#r9), [R4](#r4), 0 |
| 48 | `[0, 10, 24, 0]` | [ADDI](#p3-addi) [R10](#r10), [R24](#r24), 0 |
| 49 | `[0, 24, 0, 0]` | [ADDI](#p3-addi) [R24](#r24), [R0](#r0), 0 |
| 50 | `[3, 10, 0, 57]` | [BR](#p3-br) [R10](#r10), 0, 57 |
| 51 | `[1, 11, 10, 1]` | [ANDI](#p3-andi) [R11](#r11), [R10](#r10), 1 |
| 52 | `[3, 11, 0, 54]` | [BR](#p3-br) [R11](#r11), 0, 54 |
| 53 | `[20, 24, 24, 9]` | [ADD](#p3-add) [R24](#r24), [R24](#r24), [R9](#r9) |
| 54 | `[20, 9, 9, 9]` | [ADD](#p3-add) [R9](#r9), [R9](#r9), [R9](#r9) |
| 55 | `[2, 10, 10, 1]` | [SRLI](#p3-srli) [R10](#r10), [R10](#r10), 1 |
| 56 | `[4, 0, 50]` | [LINK](#p3-link) [R0](#r0), 50 |
| 57 | `[1, 4, 23, 255]` | [ANDI](#p3-andi) [R4](#r4), [R23](#r23), 255 |
| 58 | `[4, 1, 147]` | [LINK](#p3-link) [R1](#r1), 147 |
| 59 | `[0, 23, 4, 0]` | [ADDI](#p3-addi) [R23](#r23), [R4](#r4), 0 |
| 60 | `[1, 4, 22, 15]` | [ANDI](#p3-andi) [R4](#r4), [R22](#r22), 15 |
| 61 | `[0, 4, 4, 1]` | [ADDI](#p3-addi) [R4](#r4), [R4](#r4), 1 |
| 62 | `[4, 1, 147]` | [LINK](#p3-link) [R1](#r1), 147 |
| 63 | `[0, 5, 4, 0]` | [ADDI](#p3-addi) [R5](#r5), [R4](#r4), 0 |
| 64 | `[0, 4, 23, 0]` | [ADDI](#p3-addi) [R4](#r4), [R23](#r23), 0 |
| 65 | `[4, 1, 174]` | [LINK](#p3-link) [R1](#r1), 174 |
| 66 | `[4, 1, 309]` | [LINK](#p3-link) [R1](#r1), 309 |
| 67 | `[0, 7, 0, 1073217536]` | [ADDI](#p3-addi) [R7](#r7), [R0](#r0), 1073217536 |
| 68 | `[0, 6, 0, 0]` | [ADDI](#p3-addi) [R6](#r6), [R0](#r0), 0 |
| 69 | `[4, 1, 348]` | [LINK](#p3-link) [R1](#r1), 348 |
| 70 | `[0, 6, 4, 0]` | [ADDI](#p3-addi) [R6](#r6), [R4](#r4), 0 |
| 71 | `[0, 7, 5, 0]` | [ADDI](#p3-addi) [R7](#r7), [R5](#r5), 0 |
| 72 | `[4, 1, 348]` | [LINK](#p3-link) [R1](#r1), 348 |
| 73 | `[20, 3, 3, 25]` | [ADD](#p3-add) [R3](#r3), [R3](#r3), [R25](#r25) |
| 74 | `[8, 3, 3, 24]` | [SUB](#p3-sub) [R3](#r3), [R3](#r3), [R24](#r24) |
| 75 | `[4, 1, 561]` | [LINK](#p3-link) [R1](#r1), 561 |
| 76 | `[11, 4, 3, 4]` | [XOR](#p3-xor) [R4](#r4), [R3](#r3), [R4](#r4) |
| 77 | `[6, 1, 2, 28]` | [LW](#p3-lw) [R1](#r1), [R2](#r2), 28 |
| 78 | `[6, 3, 2, 24]` | [LW](#p3-lw) [R3](#r3), [R2](#r2), 24 |
| 79 | `[6, 22, 2, 20]` | [LW](#p3-lw) [R22](#r22), [R2](#r2), 20 |
| 80 | `[6, 23, 2, 16]` | [LW](#p3-lw) [R23](#r23), [R2](#r2), 16 |
| 81 | `[6, 24, 2, 12]` | [LW](#p3-lw) [R24](#r24), [R2](#r2), 12 |
| 82 | `[6, 25, 2, 8]` | [LW](#p3-lw) [R25](#r25), [R2](#r2), 8 |
| 83 | `[0, 2, 2, 32]` | [ADDI](#p3-addi) [R2](#r2), [R2](#r2), 32 |
| 84 | `[5, 1]` | [JREG](#p3-jreg) [R1](#r1) |
| 85 | `[2, 9, 5, 31]` | [SRLI](#p3-srli) [R9](#r9), [R5](#r5), 31 |
| 86 | `[3, 9, 1, 95]` | [BR](#p3-br) [R9](#r9), 1, 95 |
| 87 | `[0, 13, 5, 0]` | [ADDI](#p3-addi) [R13](#r13), [R5](#r5), 0 |
| 88 | `[2, 9, 7, 31]` | [SRLI](#p3-srli) [R9](#r9), [R7](#r7), 31 |
| 89 | `[3, 9, 0, 101]` | [BR](#p3-br) [R9](#r9), 0, 101 |
| 90 | `[19, 8, 6, 0]` | [SNEZ](#p3-snez) [R8](#r8), [R6](#r6), 0 |
| 91 | `[8, 6, 0, 6]` | [SUB](#p3-sub) [R6](#r6), [R0](#r0), [R6](#r6) |
| 92 | `[8, 12, 0, 7]` | [SUB](#p3-sub) [R12](#r12), [R0](#r0), [R7](#r7) |
| 93 | `[8, 14, 12, 8]` | [SUB](#p3-sub) [R14](#r14), [R12](#r12), [R8](#r8) |
| 94 | `[4, 0, 102]` | [LINK](#p3-link) [R0](#r0), 102 |
| 95 | `[19, 8, 4, 0]` | [SNEZ](#p3-snez) [R8](#r8), [R4](#r4), 0 |
| 96 | `[8, 4, 0, 4]` | [SUB](#p3-sub) [R4](#r4), [R0](#r0), [R4](#r4) |
| 97 | `[8, 12, 0, 5]` | [SUB](#p3-sub) [R12](#r12), [R0](#r0), [R5](#r5) |
| 98 | `[8, 13, 12, 8]` | [SUB](#p3-sub) [R13](#r13), [R12](#r12), [R8](#r8) |
| 99 | `[2, 9, 7, 31]` | [SRLI](#p3-srli) [R9](#r9), [R7](#r7), 31 |
| 100 | `[3, 9, 1, 90]` | [BR](#p3-br) [R9](#r9), 1, 90 |
| 101 | `[0, 14, 7, 0]` | [ADDI](#p3-addi) [R14](#r14), [R7](#r7), 0 |
| 102 | `[0, 17, 0, 0]` | [ADDI](#p3-addi) [R17](#r17), [R0](#r0), 0 |
| 103 | `[0, 16, 0, 0]` | [ADDI](#p3-addi) [R16](#r16), [R0](#r0), 0 |
| 104 | `[0, 8, 0, 0]` | [ADDI](#p3-addi) [R8](#r8), [R0](#r0), 0 |
| 105 | `[0, 12, 0, 0]` | [ADDI](#p3-addi) [R12](#r12), [R0](#r0), 0 |
| 106 | `[0, 15, 0, 64]` | [ADDI](#p3-addi) [R15](#r15), [R0](#r0), 64 |
| 107 | `[16, 18, 17, 1]` | [SLLI](#p3-slli) [R18](#r18), [R17](#r17), 1 |
| 108 | `[2, 19, 13, 31]` | [SRLI](#p3-srli) [R19](#r19), [R13](#r13), 31 |
| 109 | `[2, 17, 17, 31]` | [SRLI](#p3-srli) [R17](#r17), [R17](#r17), 31 |
| 110 | `[16, 16, 16, 1]` | [SLLI](#p3-slli) [R16](#r16), [R16](#r16), 1 |
| 111 | `[10, 16, 16, 17]` | [OR](#p3-or) [R16](#r16), [R16](#r16), [R17](#r17) |
| 112 | `[10, 17, 18, 19]` | [OR](#p3-or) [R17](#r17), [R18](#r18), [R19](#r19) |
| 113 | `[11, 9, 16, 14]` | [XOR](#p3-xor) [R9](#r9), [R16](#r16), [R14](#r14) |
| 114 | `[3, 9, 0, 117]` | [BR](#p3-br) [R9](#r9), 0, 117 |
| 115 | `[17, 18, 16, 14]` | [SLTU](#p3-sltu) [R18](#r18), [R16](#r16), [R14](#r14) |
| 116 | `[4, 0, 118]` | [LINK](#p3-link) [R0](#r0), 118 |
| 117 | `[17, 18, 17, 6]` | [SLTU](#p3-sltu) [R18](#r18), [R17](#r17), [R6](#r6) |
| 118 | `[2, 19, 4, 31]` | [SRLI](#p3-srli) [R19](#r19), [R4](#r4), 31 |
| 119 | `[16, 13, 13, 1]` | [SLLI](#p3-slli) [R13](#r13), [R13](#r13), 1 |
| 120 | `[10, 13, 13, 19]` | [OR](#p3-or) [R13](#r13), [R13](#r13), [R19](#r19) |
| 121 | `[16, 4, 4, 1]` | [SLLI](#p3-slli) [R4](#r4), [R4](#r4), 1 |
| 122 | `[2, 19, 8, 31]` | [SRLI](#p3-srli) [R19](#r19), [R8](#r8), 31 |
| 123 | `[16, 12, 12, 1]` | [SLLI](#p3-slli) [R12](#r12), [R12](#r12), 1 |
| 124 | `[10, 12, 12, 19]` | [OR](#p3-or) [R12](#r12), [R12](#r12), [R19](#r19) |
| 125 | `[16, 8, 8, 1]` | [SLLI](#p3-slli) [R8](#r8), [R8](#r8), 1 |
| 126 | `[12, 18, 18, 1]` | [XORI](#p3-xori) [R18](#r18), [R18](#r18), 1 |
| 127 | `[10, 8, 8, 18]` | [OR](#p3-or) [R8](#r8), [R8](#r8), [R18](#r18) |
| 128 | `[8, 18, 0, 18]` | [SUB](#p3-sub) [R18](#r18), [R0](#r0), [R18](#r18) |
| 129 | `[9, 19, 18, 14]` | [AND](#p3-and) [R19](#r19), [R18](#r18), [R14](#r14) |
| 130 | `[9, 18, 18, 6]` | [AND](#p3-and) [R18](#r18), [R18](#r18), [R6](#r6) |
| 131 | `[17, 20, 17, 18]` | [SLTU](#p3-sltu) [R20](#r20), [R17](#r17), [R18](#r18) |
| 132 | `[8, 16, 16, 19]` | [SUB](#p3-sub) [R16](#r16), [R16](#r16), [R19](#r19) |
| 133 | `[8, 16, 16, 20]` | [SUB](#p3-sub) [R16](#r16), [R16](#r16), [R20](#r20) |
| 134 | `[0, 15, 15, -1]` | [ADDI](#p3-addi) [R15](#r15), [R15](#r15), -1 |
| 135 | `[8, 17, 17, 18]` | [SUB](#p3-sub) [R17](#r17), [R17](#r17), [R18](#r18) |
| 136 | `[3, 15, 1, 107]` | [BR](#p3-br) [R15](#r15), 1, 107 |
| 137 | `[11, 5, 7, 5]` | [XOR](#p3-xor) [R5](#r5), [R7](#r7), [R5](#r5) |
| 138 | `[2, 9, 5, 31]` | [SRLI](#p3-srli) [R9](#r9), [R5](#r5), 31 |
| 139 | `[3, 9, 0, 144]` | [BR](#p3-br) [R9](#r9), 0, 144 |
| 140 | `[19, 4, 8, 0]` | [SNEZ](#p3-snez) [R4](#r4), [R8](#r8), 0 |
| 141 | `[8, 12, 0, 12]` | [SUB](#p3-sub) [R12](#r12), [R0](#r0), [R12](#r12) |
| 142 | `[8, 12, 12, 4]` | [SUB](#p3-sub) [R12](#r12), [R12](#r12), [R4](#r4) |
| 143 | `[8, 8, 0, 8]` | [SUB](#p3-sub) [R8](#r8), [R0](#r0), [R8](#r8) |
| 144 | `[0, 4, 8, 0]` | [ADDI](#p3-addi) [R4](#r4), [R8](#r8), 0 |
| 145 | `[0, 5, 12, 0]` | [ADDI](#p3-addi) [R5](#r5), [R12](#r12), 0 |
| 146 | `[5, 1]` | [JREG](#p3-jreg) [R1](#r1) |
| 147 | `[3, 4, 0, 173]` | [BR](#p3-br) [R4](#r4), 0, 173 |
| 148 | `[0, 5, 0, 260046848]` | [ADDI](#p3-addi) [R5](#r5), [R0](#r0), 260046848 |
| 149 | `[2, 9, 4, 31]` | [SRLI](#p3-srli) [R9](#r9), [R4](#r4), 31 |
| 150 | `[3, 9, 1, 156]` | [BR](#p3-br) [R9](#r9), 1, 156 |
| 151 | `[0, 6, 0, 4286578688]` | [ADDI](#p3-addi) [R6](#r6), [R0](#r0), 4286578688 |
| 152 | `[16, 4, 4, 1]` | [SLLI](#p3-slli) [R4](#r4), [R4](#r4), 1 |
| 153 | `[20, 5, 5, 6]` | [ADD](#p3-add) [R5](#r5), [R5](#r5), [R6](#r6) |
| 154 | `[2, 9, 4, 31]` | [SRLI](#p3-srli) [R9](#r9), [R4](#r4), 31 |
| 155 | `[3, 9, 0, 152]` | [BR](#p3-br) [R9](#r9), 0, 152 |
| 156 | `[1, 6, 4, 31]` | [ANDI](#p3-andi) [R6](#r6), [R4](#r4), 31 |
| 157 | `[19, 6, 6, 0]` | [SNEZ](#p3-snez) [R6](#r6), [R6](#r6), 0 |
| 158 | `[16, 7, 4, 24]` | [SLLI](#p3-slli) [R7](#r7), [R4](#r4), 24 |
| 159 | `[2, 7, 7, 29]` | [SRLI](#p3-srli) [R7](#r7), [R7](#r7), 29 |
| 160 | `[10, 7, 7, 6]` | [OR](#p3-or) [R7](#r7), [R7](#r7), [R6](#r6) |
| 161 | `[0, 6, 0, 1]` | [ADDI](#p3-addi) [R6](#r6), [R0](#r0), 1 |
| 162 | `[0, 8, 0, 4]` | [ADDI](#p3-addi) [R8](#r8), [R0](#r0), 4 |
| 163 | `[2, 4, 4, 8]` | [SRLI](#p3-srli) [R4](#r4), [R4](#r4), 8 |
| 164 | `[17, 9, 8, 7]` | [SLTU](#p3-sltu) [R9](#r9), [R8](#r8), [R7](#r7) |
| 165 | `[3, 9, 1, 169]` | [BR](#p3-br) [R9](#r9), 1, 169 |
| 166 | `[0, 7, 7, -4]` | [ADDI](#p3-addi) [R7](#r7), [R7](#r7), -4 |
| 167 | `[18, 6, 7, 0]` | [SEQZ](#p3-seqz) [R6](#r6), [R7](#r7), 0 |
| 168 | `[9, 6, 4, 6]` | [AND](#p3-and) [R6](#r6), [R4](#r4), [R6](#r6) |
| 169 | `[20, 4, 5, 4]` | [ADD](#p3-add) [R4](#r4), [R5](#r5), [R4](#r4) |
| 170 | `[0, 5, 0, 1056964608]` | [ADDI](#p3-addi) [R5](#r5), [R0](#r0), 1056964608 |
| 171 | `[20, 5, 6, 5]` | [ADD](#p3-add) [R5](#r5), [R6](#r6), [R5](#r5) |
| 172 | `[20, 4, 4, 5]` | [ADD](#p3-add) [R4](#r4), [R4](#r4), [R5](#r5) |
| 173 | `[5, 1]` | [JREG](#p3-jreg) [R1](#r1) |
| 174 | `[0, 6, 4, 0]` | [ADDI](#p3-addi) [R6](#r6), [R4](#r4), 0 |
| 175 | `[0, 12, 0, 2147483648]` | [ADDI](#p3-addi) [R12](#r12), [R0](#r0), 2147483648 |
| 176 | `[0, 13, 12, -1]` | [ADDI](#p3-addi) [R13](#r13), [R12](#r12), -1 |
| 177 | `[9, 7, 4, 13]` | [AND](#p3-and) [R7](#r7), [R4](#r4), [R13](#r13) |
| 178 | `[0, 14, 0, 2139095040]` | [ADDI](#p3-addi) [R14](#r14), [R0](#r0), 2139095040 |
| 179 | `[0, 4, 0, 2143289344]` | [ADDI](#p3-addi) [R4](#r4), [R0](#r0), 2143289344 |
| 180 | `[17, 9, 14, 7]` | [SLTU](#p3-sltu) [R9](#r9), [R14](#r14), [R7](#r7) |
| 181 | `[3, 9, 1, 193]` | [BR](#p3-br) [R9](#r9), 1, 193 |
| 182 | `[9, 8, 5, 13]` | [AND](#p3-and) [R8](#r8), [R5](#r5), [R13](#r13) |
| 183 | `[17, 9, 14, 8]` | [SLTU](#p3-sltu) [R9](#r9), [R14](#r14), [R8](#r8) |
| 184 | `[3, 9, 1, 193]` | [BR](#p3-br) [R9](#r9), 1, 193 |
| 185 | `[10, 14, 5, 6]` | [OR](#p3-or) [R14](#r14), [R5](#r5), [R6](#r6) |
| 186 | `[9, 13, 14, 13]` | [AND](#p3-and) [R13](#r13), [R14](#r14), [R13](#r13) |
| 187 | `[3, 13, 0, 193]` | [BR](#p3-br) [R13](#r13), 0, 193 |
| 188 | `[0, 13, 0, 2139095040]` | [ADDI](#p3-addi) [R13](#r13), [R0](#r0), 2139095040 |
| 189 | `[11, 9, 7, 13]` | [XOR](#p3-xor) [R9](#r9), [R7](#r7), [R13](#r13) |
| 190 | `[3, 9, 1, 194]` | [BR](#p3-br) [R9](#r9), 1, 194 |
| 191 | `[11, 9, 8, 13]` | [XOR](#p3-xor) [R9](#r9), [R8](#r8), [R13](#r13) |
| 192 | `[3, 9, 1, 194]` | [BR](#p3-br) [R9](#r9), 1, 194 |
| 193 | `[5, 1]` | [JREG](#p3-jreg) [R1](#r1) |
| 194 | `[11, 4, 5, 6]` | [XOR](#p3-xor) [R4](#r4), [R5](#r5), [R6](#r6) |
| 195 | `[9, 4, 4, 12]` | [AND](#p3-and) [R4](#r4), [R4](#r4), [R12](#r12) |
| 196 | `[11, 9, 7, 13]` | [XOR](#p3-xor) [R9](#r9), [R7](#r7), [R13](#r13) |
| 197 | `[3, 9, 0, 255]` | [BR](#p3-br) [R9](#r9), 0, 255 |
| 198 | `[3, 8, 0, 255]` | [BR](#p3-br) [R8](#r8), 0, 255 |
| 199 | `[3, 7, 0, 193]` | [BR](#p3-br) [R7](#r7), 0, 193 |
| 200 | `[0, 12, 0, 2139095040]` | [ADDI](#p3-addi) [R12](#r12), [R0](#r0), 2139095040 |
| 201 | `[11, 9, 8, 12]` | [XOR](#p3-xor) [R9](#r9), [R8](#r8), [R12](#r12) |
| 202 | `[3, 9, 0, 193]` | [BR](#p3-br) [R9](#r9), 0, 193 |
| 203 | `[0, 12, 0, 8388608]` | [ADDI](#p3-addi) [R12](#r12), [R0](#r0), 8388608 |
| 204 | `[0, 13, 12, -1]` | [ADDI](#p3-addi) [R13](#r13), [R12](#r12), -1 |
| 205 | `[2, 7, 7, 23]` | [SRLI](#p3-srli) [R7](#r7), [R7](#r7), 23 |
| 206 | `[9, 6, 6, 13]` | [AND](#p3-and) [R6](#r6), [R6](#r6), [R13](#r13) |
| 207 | `[3, 7, 0, 210]` | [BR](#p3-br) [R7](#r7), 0, 210 |
| 208 | `[10, 12, 6, 12]` | [OR](#p3-or) [R12](#r12), [R6](#r6), [R12](#r12) |
| 209 | `[4, 0, 217]` | [LINK](#p3-link) [R0](#r0), 217 |
| 210 | `[0, 7, 0, 1]` | [ADDI](#p3-addi) [R7](#r7), [R0](#r0), 1 |
| 211 | `[16, 12, 6, 1]` | [SLLI](#p3-slli) [R12](#r12), [R6](#r6), 1 |
| 212 | `[16, 14, 6, 9]` | [SLLI](#p3-slli) [R14](#r14), [R6](#r6), 9 |
| 213 | `[0, 7, 7, -1]` | [ADDI](#p3-addi) [R7](#r7), [R7](#r7), -1 |
| 214 | `[0, 6, 12, 0]` | [ADDI](#p3-addi) [R6](#r6), [R12](#r12), 0 |
| 215 | `[2, 9, 14, 31]` | [SRLI](#p3-srli) [R9](#r9), [R14](#r14), 31 |
| 216 | `[3, 9, 0, 211]` | [BR](#p3-br) [R9](#r9), 0, 211 |
| 217 | `[2, 6, 8, 23]` | [SRLI](#p3-srli) [R6](#r6), [R8](#r8), 23 |
| 218 | `[9, 8, 5, 13]` | [AND](#p3-and) [R8](#r8), [R5](#r5), [R13](#r13) |
| 219 | `[3, 6, 0, 223]` | [BR](#p3-br) [R6](#r6), 0, 223 |
| 220 | `[0, 5, 0, 8388608]` | [ADDI](#p3-addi) [R5](#r5), [R0](#r0), 8388608 |
| 221 | `[10, 5, 8, 5]` | [OR](#p3-or) [R5](#r5), [R8](#r8), [R5](#r5) |
| 222 | `[4, 0, 230]` | [LINK](#p3-link) [R0](#r0), 230 |
| 223 | `[0, 6, 0, 1]` | [ADDI](#p3-addi) [R6](#r6), [R0](#r0), 1 |
| 224 | `[16, 5, 8, 1]` | [SLLI](#p3-slli) [R5](#r5), [R8](#r8), 1 |
| 225 | `[16, 13, 8, 9]` | [SLLI](#p3-slli) [R13](#r13), [R8](#r8), 9 |
| 226 | `[0, 6, 6, -1]` | [ADDI](#p3-addi) [R6](#r6), [R6](#r6), -1 |
| 227 | `[0, 8, 5, 0]` | [ADDI](#p3-addi) [R8](#r8), [R5](#r5), 0 |
| 228 | `[2, 9, 13, 31]` | [SRLI](#p3-srli) [R9](#r9), [R13](#r13), 31 |
| 229 | `[3, 9, 0, 224]` | [BR](#p3-br) [R9](#r9), 0, 224 |
| 230 | `[0, 13, 0, 0]` | [ADDI](#p3-addi) [R13](#r13), [R0](#r0), 0 |
| 231 | `[17, 8, 12, 5]` | [SLTU](#p3-sltu) [R8](#r8), [R12](#r12), [R5](#r5) |
| 232 | `[14, 12, 12, 8]` | [SLL](#p3-sll) [R12](#r12), [R12](#r12), [R8](#r8) |
| 233 | `[12, 8, 8, 127]` | [XORI](#p3-xori) [R8](#r8), [R8](#r8), 127 |
| 234 | `[0, 14, 0, 27]` | [ADDI](#p3-addi) [R14](#r14), [R0](#r0), 27 |
| 235 | `[16, 13, 13, 1]` | [SLLI](#p3-slli) [R13](#r13), [R13](#r13), 1 |
| 236 | `[17, 15, 12, 5]` | [SLTU](#p3-sltu) [R15](#r15), [R12](#r12), [R5](#r5) |
| 237 | `[12, 16, 15, 1]` | [XORI](#p3-xori) [R16](#r16), [R15](#r15), 1 |
| 238 | `[0, 15, 15, -1]` | [ADDI](#p3-addi) [R15](#r15), [R15](#r15), -1 |
| 239 | `[9, 15, 15, 5]` | [AND](#p3-and) [R15](#r15), [R15](#r15), [R5](#r5) |
| 240 | `[8, 12, 12, 15]` | [SUB](#p3-sub) [R12](#r12), [R12](#r12), [R15](#r15) |
| 241 | `[10, 13, 13, 16]` | [OR](#p3-or) [R13](#r13), [R13](#r13), [R16](#r16) |
| 242 | `[0, 14, 14, -1]` | [ADDI](#p3-addi) [R14](#r14), [R14](#r14), -1 |
| 243 | `[16, 12, 12, 1]` | [SLLI](#p3-slli) [R12](#r12), [R12](#r12), 1 |
| 244 | `[3, 14, 1, 235]` | [BR](#p3-br) [R14](#r14), 1, 235 |
| 245 | `[8, 6, 7, 6]` | [SUB](#p3-sub) [R6](#r6), [R7](#r7), [R6](#r6) |
| 246 | `[20, 6, 6, 8]` | [ADD](#p3-add) [R6](#r6), [R6](#r6), [R8](#r8) |
| 247 | `[19, 5, 12, 0]` | [SNEZ](#p3-snez) [R5](#r5), [R12](#r12), 0 |
| 248 | `[10, 5, 13, 5]` | [OR](#p3-or) [R5](#r5), [R13](#r13), [R5](#r5) |
| 249 | `[3, 6, 0, 258]` | [BR](#p3-br) [R6](#r6), 0, 258 |
| 250 | `[2, 9, 6, 31]` | [SRLI](#p3-srli) [R9](#r9), [R6](#r6), 31 |
| 251 | `[3, 9, 1, 258]` | [BR](#p3-br) [R9](#r9), 1, 258 |
| 252 | `[0, 7, 0, 255]` | [ADDI](#p3-addi) [R7](#r7), [R0](#r0), 255 |
| 253 | `[17, 9, 6, 7]` | [SLTU](#p3-sltu) [R9](#r9), [R6](#r6), [R7](#r7) |
| 254 | `[3, 9, 1, 293]` | [BR](#p3-br) [R9](#r9), 1, 293 |
| 255 | `[0, 5, 0, 2139095040]` | [ADDI](#p3-addi) [R5](#r5), [R0](#r0), 2139095040 |
| 256 | `[10, 4, 4, 5]` | [OR](#p3-or) [R4](#r4), [R4](#r4), [R5](#r5) |
| 257 | `[5, 1]` | [JREG](#p3-jreg) [R1](#r1) |
| 258 | `[0, 7, 0, 1]` | [ADDI](#p3-addi) [R7](#r7), [R0](#r0), 1 |
| 259 | `[8, 7, 7, 6]` | [SUB](#p3-sub) [R7](#r7), [R7](#r7), [R6](#r6) |
| 260 | `[0, 8, 0, 64]` | [ADDI](#p3-addi) [R8](#r8), [R0](#r0), 64 |
| 261 | `[17, 9, 7, 8]` | [SLTU](#p3-sltu) [R9](#r9), [R7](#r7), [R8](#r8) |
| 262 | `[3, 9, 1, 265]` | [BR](#p3-br) [R9](#r9), 1, 265 |
| 263 | `[19, 5, 5, 0]` | [SNEZ](#p3-snez) [R5](#r5), [R5](#r5), 0 |
| 264 | `[4, 0, 292]` | [LINK](#p3-link) [R0](#r0), 292 |
| 265 | `[15, 8, 5, 7]` | [SRL](#p3-srl) [R8](#r8), [R5](#r5), [R7](#r7) |
| 266 | `[0, 7, 7, -32]` | [ADDI](#p3-addi) [R7](#r7), [R7](#r7), -32 |
| 267 | `[2, 9, 7, 31]` | [SRLI](#p3-srli) [R9](#r9), [R7](#r7), 31 |
| 268 | `[8, 9, 0, 9]` | [SUB](#p3-sub) [R9](#r9), [R0](#r0), [R9](#r9) |
| 269 | `[16, 9, 9, 1]` | [SLLI](#p3-slli) [R9](#r9), [R9](#r9), 1 |
| 270 | `[2, 7, 7, 31]` | [SRLI](#p3-srli) [R7](#r7), [R7](#r7), 31 |
| 271 | `[10, 7, 7, 9]` | [OR](#p3-or) [R7](#r7), [R7](#r7), [R9](#r9) |
| 272 | `[9, 7, 7, 8]` | [AND](#p3-and) [R7](#r7), [R7](#r7), [R8](#r8) |
| 273 | `[0, 8, 6, 31]` | [ADDI](#p3-addi) [R8](#r8), [R6](#r6), 31 |
| 274 | `[0, 12, 6, 63]` | [ADDI](#p3-addi) [R12](#r12), [R6](#r6), 63 |
| 275 | `[2, 9, 8, 31]` | [SRLI](#p3-srli) [R9](#r9), [R8](#r8), 31 |
| 276 | `[3, 9, 1, 279]` | [BR](#p3-br) [R9](#r9), 1, 279 |
| 277 | `[14, 6, 5, 8]` | [SLL](#p3-sll) [R6](#r6), [R5](#r5), [R8](#r8) |
| 278 | `[4, 0, 282]` | [LINK](#p3-link) [R0](#r0), 282 |
| 279 | `[8, 6, 0, 6]` | [SUB](#p3-sub) [R6](#r6), [R0](#r0), [R6](#r6) |
| 280 | `[2, 13, 5, 1]` | [SRLI](#p3-srli) [R13](#r13), [R5](#r5), 1 |
| 281 | `[15, 6, 13, 6]` | [SRL](#p3-srl) [R6](#r6), [R13](#r13), [R6](#r6) |
| 282 | `[14, 5, 5, 12]` | [SLL](#p3-sll) [R5](#r5), [R5](#r5), [R12](#r12) |
| 283 | `[2, 9, 8, 31]` | [SRLI](#p3-srli) [R9](#r9), [R8](#r8), 31 |
| 284 | `[8, 9, 0, 9]` | [SUB](#p3-sub) [R9](#r9), [R0](#r0), [R9](#r9) |
| 285 | `[16, 9, 9, 1]` | [SLLI](#p3-slli) [R9](#r9), [R9](#r9), 1 |
| 286 | `[2, 8, 8, 31]` | [SRLI](#p3-srli) [R8](#r8), [R8](#r8), 31 |
| 287 | `[10, 8, 8, 9]` | [OR](#p3-or) [R8](#r8), [R8](#r8), [R9](#r9) |
| 288 | `[9, 5, 8, 5]` | [AND](#p3-and) [R5](#r5), [R8](#r8), [R5](#r5) |
| 289 | `[10, 5, 5, 6]` | [OR](#p3-or) [R5](#r5), [R5](#r5), [R6](#r6) |
| 290 | `[19, 5, 5, 0]` | [SNEZ](#p3-snez) [R5](#r5), [R5](#r5), 0 |
| 291 | `[10, 5, 7, 5]` | [OR](#p3-or) [R5](#r5), [R7](#r7), [R5](#r5) |
| 292 | `[0, 6, 0, 1]` | [ADDI](#p3-addi) [R6](#r6), [R0](#r0), 1 |
| 293 | `[16, 6, 6, 23]` | [SLLI](#p3-slli) [R6](#r6), [R6](#r6), 23 |
| 294 | `[1, 7, 5, 7]` | [ANDI](#p3-andi) [R7](#r7), [R5](#r5), 7 |
| 295 | `[0, 9, 0, 5]` | [ADDI](#p3-addi) [R9](#r9), [R0](#r0), 5 |
| 296 | `[17, 7, 7, 9]` | [SLTU](#p3-sltu) [R7](#r7), [R7](#r7), [R9](#r9) |
| 297 | `[12, 7, 7, 1]` | [XORI](#p3-xori) [R7](#r7), [R7](#r7), 1 |
| 298 | `[1, 8, 5, 15]` | [ANDI](#p3-andi) [R8](#r8), [R5](#r5), 15 |
| 299 | `[0, 8, 8, -12]` | [ADDI](#p3-addi) [R8](#r8), [R8](#r8), -12 |
| 300 | `[18, 8, 8, 0]` | [SEQZ](#p3-seqz) [R8](#r8), [R8](#r8), 0 |
| 301 | `[10, 7, 7, 8]` | [OR](#p3-or) [R7](#r7), [R7](#r7), [R8](#r8) |
| 302 | `[2, 5, 5, 3]` | [SRLI](#p3-srli) [R5](#r5), [R5](#r5), 3 |
| 303 | `[20, 5, 5, 6]` | [ADD](#p3-add) [R5](#r5), [R5](#r5), [R6](#r6) |
| 304 | `[0, 6, 0, 4286578688]` | [ADDI](#p3-addi) [R6](#r6), [R0](#r0), 4286578688 |
| 305 | `[20, 5, 5, 6]` | [ADD](#p3-add) [R5](#r5), [R5](#r5), [R6](#r6) |
| 306 | `[20, 5, 5, 7]` | [ADD](#p3-add) [R5](#r5), [R5](#r5), [R7](#r7) |
| 307 | `[10, 4, 5, 4]` | [OR](#p3-or) [R4](#r4), [R5](#r5), [R4](#r4) |
| 308 | `[5, 1]` | [JREG](#p3-jreg) [R1](#r1) |
| 309 | `[0, 6, 4, 0]` | [ADDI](#p3-addi) [R6](#r6), [R4](#r4), 0 |
| 310 | `[0, 8, 0, 8388608]` | [ADDI](#p3-addi) [R8](#r8), [R0](#r0), 8388608 |
| 311 | `[0, 8, 8, -2]` | [ADDI](#p3-addi) [R8](#r8), [R8](#r8), -2 |
| 312 | `[0, 5, 0, 2147483648]` | [ADDI](#p3-addi) [R5](#r5), [R0](#r0), 2147483648 |
| 313 | `[9, 5, 4, 5]` | [AND](#p3-and) [R5](#r5), [R4](#r4), [R5](#r5) |
| 314 | `[16, 12, 4, 1]` | [SLLI](#p3-slli) [R12](#r12), [R4](#r4), 1 |
| 315 | `[2, 4, 12, 24]` | [SRLI](#p3-srli) [R4](#r4), [R12](#r12), 24 |
| 316 | `[0, 7, 8, 1]` | [ADDI](#p3-addi) [R7](#r7), [R8](#r8), 1 |
| 317 | `[0, 13, 0, 255]` | [ADDI](#p3-addi) [R13](#r13), [R0](#r0), 255 |
| 318 | `[9, 7, 6, 7]` | [AND](#p3-and) [R7](#r7), [R6](#r6), [R7](#r7) |
| 319 | `[11, 9, 4, 13]` | [XOR](#p3-xor) [R9](#r9), [R4](#r4), [R13](#r13) |
| 320 | `[3, 9, 1, 330]` | [BR](#p3-br) [R9](#r9), 1, 330 |
| 321 | `[16, 4, 6, 29]` | [SLLI](#p3-slli) [R4](#r4), [R6](#r6), 29 |
| 322 | `[2, 6, 6, 3]` | [SRLI](#p3-srli) [R6](#r6), [R6](#r6), 3 |
| 323 | `[19, 7, 7, 0]` | [SNEZ](#p3-snez) [R7](#r7), [R7](#r7), 0 |
| 324 | `[16, 7, 7, 19]` | [SLLI](#p3-slli) [R7](#r7), [R7](#r7), 19 |
| 325 | `[10, 5, 6, 5]` | [OR](#p3-or) [R5](#r5), [R6](#r6), [R5](#r5) |
| 326 | `[0, 6, 0, 2146435072]` | [ADDI](#p3-addi) [R6](#r6), [R0](#r0), 2146435072 |
| 327 | `[10, 5, 5, 6]` | [OR](#p3-or) [R5](#r5), [R5](#r5), [R6](#r6) |
| 328 | `[10, 5, 5, 7]` | [OR](#p3-or) [R5](#r5), [R5](#r5), [R7](#r7) |
| 329 | `[5, 1]` | [JREG](#p3-jreg) [R1](#r1) |
| 330 | `[3, 12, 0, 346]` | [BR](#p3-br) [R12](#r12), 0, 346 |
| 331 | `[3, 4, 1, 339]` | [BR](#p3-br) [R4](#r4), 1, 339 |
| 332 | `[0, 4, 0, 1]` | [ADDI](#p3-addi) [R4](#r4), [R0](#r0), 1 |
| 333 | `[16, 6, 7, 9]` | [SLLI](#p3-slli) [R6](#r6), [R7](#r7), 9 |
| 334 | `[16, 7, 7, 1]` | [SLLI](#p3-slli) [R7](#r7), [R7](#r7), 1 |
| 335 | `[0, 4, 4, -1]` | [ADDI](#p3-addi) [R4](#r4), [R4](#r4), -1 |
| 336 | `[2, 9, 6, 31]` | [SRLI](#p3-srli) [R9](#r9), [R6](#r6), 31 |
| 337 | `[3, 9, 0, 333]` | [BR](#p3-br) [R9](#r9), 0, 333 |
| 338 | `[9, 7, 7, 8]` | [AND](#p3-and) [R7](#r7), [R7](#r7), [R8](#r8) |
| 339 | `[0, 4, 4, 896]` | [ADDI](#p3-addi) [R4](#r4), [R4](#r4), 896 |
| 340 | `[16, 6, 4, 20]` | [SLLI](#p3-slli) [R6](#r6), [R4](#r4), 20 |
| 341 | `[16, 4, 7, 29]` | [SLLI](#p3-slli) [R4](#r4), [R7](#r7), 29 |
| 342 | `[2, 7, 7, 3]` | [SRLI](#p3-srli) [R7](#r7), [R7](#r7), 3 |
| 343 | `[10, 6, 6, 7]` | [OR](#p3-or) [R6](#r6), [R6](#r6), [R7](#r7) |
| 344 | `[10, 5, 6, 5]` | [OR](#p3-or) [R5](#r5), [R6](#r6), [R5](#r5) |
| 345 | `[5, 1]` | [JREG](#p3-jreg) [R1](#r1) |
| 346 | `[0, 4, 0, 0]` | [ADDI](#p3-addi) [R4](#r4), [R0](#r0), 0 |
| 347 | `[5, 1]` | [JREG](#p3-jreg) [R1](#r1) |
| 348 | `[0, 8, 5, 0]` | [ADDI](#p3-addi) [R8](#r8), [R5](#r5), 0 |
| 349 | `[0, 14, 0, 2147483648]` | [ADDI](#p3-addi) [R14](#r14), [R0](#r0), 2147483648 |
| 350 | `[0, 14, 14, -1]` | [ADDI](#p3-addi) [R14](#r14), [R14](#r14), -1 |
| 351 | `[9, 5, 5, 14]` | [AND](#p3-and) [R5](#r5), [R5](#r5), [R14](#r14) |
| 352 | `[9, 13, 7, 14]` | [AND](#p3-and) [R13](#r13), [R7](#r7), [R14](#r14) |
| 353 | `[0, 12, 4, 0]` | [ADDI](#p3-addi) [R12](#r12), [R4](#r4), 0 |
| 354 | `[11, 9, 5, 13]` | [XOR](#p3-xor) [R9](#r9), [R5](#r5), [R13](#r13) |
| 355 | `[3, 9, 0, 358]` | [BR](#p3-br) [R9](#r9), 0, 358 |
| 356 | `[17, 13, 5, 13]` | [SLTU](#p3-sltu) [R13](#r13), [R5](#r5), [R13](#r13) |
| 357 | `[4, 0, 359]` | [LINK](#p3-link) [R0](#r0), 359 |
| 358 | `[17, 13, 12, 6]` | [SLTU](#p3-sltu) [R13](#r13), [R12](#r12), [R6](#r6) |
| 359 | `[0, 16, 12, 0]` | [ADDI](#p3-addi) [R16](#r16), [R12](#r12), 0 |
| 360 | `[0, 15, 8, 0]` | [ADDI](#p3-addi) [R15](#r15), [R8](#r8), 0 |
| 361 | `[0, 4, 6, 0]` | [ADDI](#p3-addi) [R4](#r4), [R6](#r6), 0 |
| 362 | `[0, 5, 7, 0]` | [ADDI](#p3-addi) [R5](#r5), [R7](#r7), 0 |
| 363 | `[3, 13, 1, 368]` | [BR](#p3-br) [R13](#r13), 1, 368 |
| 364 | `[0, 16, 6, 0]` | [ADDI](#p3-addi) [R16](#r16), [R6](#r6), 0 |
| 365 | `[0, 15, 7, 0]` | [ADDI](#p3-addi) [R15](#r15), [R7](#r7), 0 |
| 366 | `[0, 4, 12, 0]` | [ADDI](#p3-addi) [R4](#r4), [R12](#r12), 0 |
| 367 | `[0, 5, 8, 0]` | [ADDI](#p3-addi) [R5](#r5), [R8](#r8), 0 |
| 368 | `[9, 18, 5, 14]` | [AND](#p3-and) [R18](#r18), [R5](#r5), [R14](#r14) |
| 369 | `[2, 13, 18, 20]` | [SRLI](#p3-srli) [R13](#r13), [R18](#r18), 20 |
| 370 | `[0, 19, 0, 2047]` | [ADDI](#p3-addi) [R19](#r19), [R0](#r0), 2047 |
| 371 | `[9, 17, 15, 14]` | [AND](#p3-and) [R17](#r17), [R15](#r15), [R14](#r14) |
| 372 | `[17, 9, 13, 19]` | [SLTU](#p3-sltu) [R9](#r9), [R13](#r13), [R19](#r19) |
| 373 | `[3, 9, 1, 392]` | [BR](#p3-br) [R9](#r9), 1, 392 |
| 374 | `[0, 6, 0, 2146435072]` | [ADDI](#p3-addi) [R6](#r6), [R0](#r0), 2146435072 |
| 375 | `[11, 12, 18, 6]` | [XOR](#p3-xor) [R12](#r12), [R18](#r18), [R6](#r6) |
| 376 | `[10, 12, 4, 12]` | [OR](#p3-or) [R12](#r12), [R4](#r4), [R12](#r12) |
| 377 | `[3, 12, 1, 429]` | [BR](#p3-br) [R12](#r12), 1, 429 |
| 378 | `[11, 6, 17, 6]` | [XOR](#p3-xor) [R6](#r6), [R17](#r17), [R6](#r6) |
| 379 | `[10, 6, 16, 6]` | [OR](#p3-or) [R6](#r6), [R16](#r16), [R6](#r6) |
| 380 | `[19, 6, 6, 0]` | [SNEZ](#p3-snez) [R6](#r6), [R6](#r6), 0 |
| 381 | `[11, 7, 7, 8]` | [XOR](#p3-xor) [R7](#r7), [R7](#r7), [R8](#r8) |
| 382 | `[12, 10, 7, 2147483648]` | [XORI](#p3-xori) [R10](#r10), [R7](#r7), 2147483648 |
| 383 | `[0, 9, 0, 2147483648]` | [ADDI](#p3-addi) [R9](#r9), [R0](#r0), 2147483648 |
| 384 | `[17, 7, 10, 9]` | [SLTU](#p3-sltu) [R7](#r7), [R10](#r10), [R9](#r9) |
| 385 | `[12, 7, 7, 1]` | [XORI](#p3-xori) [R7](#r7), [R7](#r7), 1 |
| 386 | `[10, 6, 7, 6]` | [OR](#p3-or) [R6](#r6), [R7](#r7), [R6](#r6) |
| 387 | `[3, 6, 1, 389]` | [BR](#p3-br) [R6](#r6), 1, 389 |
| 388 | `[0, 5, 0, 2146959360]` | [ADDI](#p3-addi) [R5](#r5), [R0](#r0), 2146959360 |
| 389 | `[8, 6, 0, 6]` | [SUB](#p3-sub) [R6](#r6), [R0](#r0), [R6](#r6) |
| 390 | `[9, 4, 6, 4]` | [AND](#p3-and) [R4](#r4), [R6](#r6), [R4](#r4) |
| 391 | `[5, 1]` | [JREG](#p3-jreg) [R1](#r1) |
| 392 | `[10, 19, 16, 17]` | [OR](#p3-or) [R19](#r19), [R16](#r16), [R17](#r17) |
| 393 | `[3, 19, 0, 432]` | [BR](#p3-br) [R19](#r19), 0, 432 |
| 394 | `[0, 6, 0, -1]` | [ADDI](#p3-addi) [R6](#r6), [R0](#r0), -1 |
| 395 | `[0, 6, 6, 1]` | [ADDI](#p3-addi) [R6](#r6), [R6](#r6), 1 |
| 396 | `[18, 12, 6, 0]` | [SEQZ](#p3-seqz) [R12](#r12), [R6](#r6), 0 |
| 397 | `[20, 12, 12, 14]` | [ADD](#p3-add) [R12](#r12), [R12](#r12), [R14](#r14) |
| 398 | `[19, 14, 13, 0]` | [SNEZ](#p3-snez) [R14](#r14), [R13](#r13), 0 |
| 399 | `[2, 20, 17, 20]` | [SRLI](#p3-srli) [R20](#r20), [R17](#r17), 20 |
| 400 | `[19, 6, 20, 0]` | [SNEZ](#p3-snez) [R6](#r6), [R20](#r20), 0 |
| 401 | `[0, 17, 0, 1048576]` | [ADDI](#p3-addi) [R17](#r17), [R0](#r0), 1048576 |
| 402 | `[0, 17, 17, -1]` | [ADDI](#p3-addi) [R17](#r17), [R17](#r17), -1 |
| 403 | `[9, 18, 5, 17]` | [AND](#p3-and) [R18](#r18), [R5](#r5), [R17](#r17) |
| 404 | `[9, 15, 15, 17]` | [AND](#p3-and) [R15](#r15), [R15](#r15), [R17](#r17) |
| 405 | `[16, 6, 6, 20]` | [SLLI](#p3-slli) [R6](#r6), [R6](#r6), 20 |
| 406 | `[10, 19, 6, 15]` | [OR](#p3-or) [R19](#r19), [R6](#r6), [R15](#r15) |
| 407 | `[18, 6, 13, 0]` | [SEQZ](#p3-seqz) [R6](#r6), [R13](#r13), 0 |
| 408 | `[20, 6, 13, 6]` | [ADD](#p3-add) [R6](#r6), [R13](#r13), [R6](#r6) |
| 409 | `[18, 15, 20, 0]` | [SEQZ](#p3-seqz) [R15](#r15), [R20](#r20), 0 |
| 410 | `[20, 20, 20, 15]` | [ADD](#p3-add) [R20](#r20), [R20](#r20), [R15](#r15) |
| 411 | `[16, 18, 18, 3]` | [SLLI](#p3-slli) [R18](#r18), [R18](#r18), 3 |
| 412 | `[16, 14, 14, 23]` | [SLLI](#p3-slli) [R14](#r14), [R14](#r14), 23 |
| 413 | `[10, 14, 14, 18]` | [OR](#p3-or) [R14](#r14), [R14](#r14), [R18](#r18) |
| 414 | `[2, 15, 4, 29]` | [SRLI](#p3-srli) [R15](#r15), [R4](#r4), 29 |
| 415 | `[16, 17, 19, 3]` | [SLLI](#p3-slli) [R17](#r17), [R19](#r19), 3 |
| 416 | `[2, 18, 16, 29]` | [SRLI](#p3-srli) [R18](#r18), [R16](#r16), 29 |
| 417 | `[10, 18, 17, 18]` | [OR](#p3-or) [R18](#r18), [R17](#r17), [R18](#r18) |
| 418 | `[16, 17, 16, 3]` | [SLLI](#p3-slli) [R17](#r17), [R16](#r16), 3 |
| 419 | `[11, 9, 6, 20]` | [XOR](#p3-xor) [R9](#r9), [R6](#r6), [R20](#r20) |
| 420 | `[3, 9, 0, 488]` | [BR](#p3-br) [R9](#r9), 0, 488 |
| 421 | `[8, 20, 6, 20]` | [SUB](#p3-sub) [R20](#r20), [R6](#r6), [R20](#r20) |
| 422 | `[0, 21, 0, 64]` | [ADDI](#p3-addi) [R21](#r21), [R0](#r0), 64 |
| 423 | `[17, 9, 20, 21]` | [SLTU](#p3-sltu) [R9](#r9), [R20](#r20), [R21](#r21) |
| 424 | `[3, 9, 1, 437]` | [BR](#p3-br) [R9](#r9), 1, 437 |
| 425 | `[0, 18, 0, 0]` | [ADDI](#p3-addi) [R18](#r18), [R0](#r0), 0 |
| 426 | `[10, 16, 16, 19]` | [OR](#p3-or) [R16](#r16), [R16](#r16), [R19](#r19) |
| 427 | `[19, 17, 16, 0]` | [SNEZ](#p3-snez) [R17](#r17), [R16](#r16), 0 |
| 428 | `[4, 0, 488]` | [LINK](#p3-link) [R0](#r0), 488 |
| 429 | `[0, 4, 0, 0]` | [ADDI](#p3-addi) [R4](#r4), [R0](#r0), 0 |
| 430 | `[0, 5, 0, 2146959360]` | [ADDI](#p3-addi) [R5](#r5), [R0](#r0), 2146959360 |
| 431 | `[5, 1]` | [JREG](#p3-jreg) [R1](#r1) |
| 432 | `[10, 13, 4, 18]` | [OR](#p3-or) [R13](#r13), [R4](#r4), [R18](#r18) |
| 433 | `[3, 13, 1, 557]` | [BR](#p3-br) [R13](#r13), 1, 557 |
| 434 | `[9, 4, 6, 12]` | [AND](#p3-and) [R4](#r4), [R6](#r6), [R12](#r12) |
| 435 | `[9, 5, 7, 8]` | [AND](#p3-and) [R5](#r5), [R7](#r7), [R8](#r8) |
| 436 | `[5, 1]` | [JREG](#p3-jreg) [R1](#r1) |
| 437 | `[0, 2, 2, -16]` | [ADDI](#p3-addi) [R2](#r2), [R2](#r2), -16 |
| 438 | `[7, 3, 2, 12]` | [SW](#p3-sw) [R3](#r3), [R2](#r2), 12 |
| 439 | `[7, 22, 2, 8]` | [SW](#p3-sw) [R22](#r22), [R2](#r2), 8 |
| 440 | `[7, 23, 2, 4]` | [SW](#p3-sw) [R23](#r23), [R2](#r2), 4 |
| 441 | `[7, 24, 2, 0]` | [SW](#p3-sw) [R24](#r24), [R2](#r2), 0 |
| 442 | `[0, 21, 20, -32]` | [ADDI](#p3-addi) [R21](#r21), [R20](#r20), -32 |
| 443 | `[15, 16, 18, 20]` | [SRL](#p3-srl) [R16](#r16), [R18](#r18), [R20](#r20) |
| 444 | `[2, 9, 21, 31]` | [SRLI](#p3-srli) [R9](#r9), [R21](#r21), 31 |
| 445 | `[3, 9, 1, 448]` | [BR](#p3-br) [R9](#r9), 1, 448 |
| 446 | `[0, 19, 16, 0]` | [ADDI](#p3-addi) [R19](#r19), [R16](#r16), 0 |
| 447 | `[4, 0, 453]` | [LINK](#p3-link) [R0](#r0), 453 |
| 448 | `[15, 19, 17, 20]` | [SRL](#p3-srl) [R19](#r19), [R17](#r17), [R20](#r20) |
| 449 | `[12, 3, 20, -1]` | [XORI](#p3-xori) [R3](#r3), [R20](#r20), -1 |
| 450 | `[16, 22, 18, 1]` | [SLLI](#p3-slli) [R22](#r22), [R18](#r18), 1 |
| 451 | `[14, 3, 22, 3]` | [SLL](#p3-sll) [R3](#r3), [R22](#r22), [R3](#r3) |
| 452 | `[10, 19, 19, 3]` | [OR](#p3-or) [R19](#r19), [R19](#r19), [R3](#r3) |
| 453 | `[2, 9, 21, 31]` | [SRLI](#p3-srli) [R9](#r9), [R21](#r21), 31 |
| 454 | `[8, 9, 0, 9]` | [SUB](#p3-sub) [R9](#r9), [R0](#r0), [R9](#r9) |
| 455 | `[16, 9, 9, 1]` | [SLLI](#p3-slli) [R9](#r9), [R9](#r9), 1 |
| 456 | `[2, 21, 21, 31]` | [SRLI](#p3-srli) [R21](#r21), [R21](#r21), 31 |
| 457 | `[10, 21, 21, 9]` | [OR](#p3-or) [R21](#r21), [R21](#r21), [R9](#r9) |
| 458 | `[8, 23, 0, 20]` | [SUB](#p3-sub) [R23](#r23), [R0](#r0), [R20](#r20) |
| 459 | `[0, 3, 0, 32]` | [ADDI](#p3-addi) [R3](#r3), [R0](#r0), 32 |
| 460 | `[8, 3, 3, 20]` | [SUB](#p3-sub) [R3](#r3), [R3](#r3), [R20](#r20) |
| 461 | `[14, 22, 17, 23]` | [SLL](#p3-sll) [R22](#r22), [R17](#r17), [R23](#r23) |
| 462 | `[2, 9, 3, 31]` | [SRLI](#p3-srli) [R9](#r9), [R3](#r3), 31 |
| 463 | `[3, 9, 1, 466]` | [BR](#p3-br) [R9](#r9), 1, 466 |
| 464 | `[0, 17, 22, 0]` | [ADDI](#p3-addi) [R17](#r17), [R22](#r22), 0 |
| 465 | `[4, 0, 473]` | [LINK](#p3-link) [R0](#r0), 473 |
| 466 | `[0, 24, 0, 64]` | [ADDI](#p3-addi) [R24](#r24), [R0](#r0), 64 |
| 467 | `[8, 20, 24, 20]` | [SUB](#p3-sub) [R20](#r20), [R24](#r24), [R20](#r20) |
| 468 | `[14, 18, 18, 23]` | [SLL](#p3-sll) [R18](#r18), [R18](#r18), [R23](#r23) |
| 469 | `[12, 20, 20, -1]` | [XORI](#p3-xori) [R20](#r20), [R20](#r20), -1 |
| 470 | `[2, 17, 17, 1]` | [SRLI](#p3-srli) [R17](#r17), [R17](#r17), 1 |
| 471 | `[15, 17, 17, 20]` | [SRL](#p3-srl) [R17](#r17), [R17](#r17), [R20](#r20) |
| 472 | `[10, 17, 18, 17]` | [OR](#p3-or) [R17](#r17), [R18](#r18), [R17](#r17) |
| 473 | `[9, 18, 21, 16]` | [AND](#p3-and) [R18](#r18), [R21](#r21), [R16](#r16) |
| 474 | `[2, 9, 3, 31]` | [SRLI](#p3-srli) [R9](#r9), [R3](#r3), 31 |
| 475 | `[8, 9, 0, 9]` | [SUB](#p3-sub) [R9](#r9), [R0](#r0), [R9](#r9) |
| 476 | `[16, 9, 9, 1]` | [SLLI](#p3-slli) [R9](#r9), [R9](#r9), 1 |
| 477 | `[2, 3, 3, 31]` | [SRLI](#p3-srli) [R3](#r3), [R3](#r3), 31 |
| 478 | `[10, 3, 3, 9]` | [OR](#p3-or) [R3](#r3), [R3](#r3), [R9](#r9) |
| 479 | `[9, 3, 3, 22]` | [AND](#p3-and) [R3](#r3), [R3](#r3), [R22](#r22) |
| 480 | `[10, 16, 3, 17]` | [OR](#p3-or) [R16](#r16), [R3](#r3), [R17](#r17) |
| 481 | `[19, 16, 16, 0]` | [SNEZ](#p3-snez) [R16](#r16), [R16](#r16), 0 |
| 482 | `[10, 17, 19, 16]` | [OR](#p3-or) [R17](#r17), [R19](#r19), [R16](#r16) |
| 483 | `[6, 3, 2, 12]` | [LW](#p3-lw) [R3](#r3), [R2](#r2), 12 |
| 484 | `[6, 22, 2, 8]` | [LW](#p3-lw) [R22](#r22), [R2](#r2), 8 |
| 485 | `[6, 23, 2, 4]` | [LW](#p3-lw) [R23](#r23), [R2](#r2), 4 |
| 486 | `[6, 24, 2, 0]` | [LW](#p3-lw) [R24](#r24), [R2](#r2), 0 |
| 487 | `[0, 2, 2, 16]` | [ADDI](#p3-addi) [R2](#r2), [R2](#r2), 16 |
| 488 | `[9, 5, 5, 12]` | [AND](#p3-and) [R5](#r5), [R5](#r5), [R12](#r12) |
| 489 | `[10, 12, 14, 15]` | [OR](#p3-or) [R12](#r12), [R14](#r14), [R15](#r15) |
| 490 | `[11, 7, 7, 8]` | [XOR](#p3-xor) [R7](#r7), [R7](#r7), [R8](#r8) |
| 491 | `[16, 4, 4, 3]` | [SLLI](#p3-slli) [R4](#r4), [R4](#r4), 3 |
| 492 | `[2, 9, 7, 31]` | [SRLI](#p3-srli) [R9](#r9), [R7](#r7), 31 |
| 493 | `[3, 9, 1, 515]` | [BR](#p3-br) [R9](#r9), 1, 515 |
| 494 | `[20, 4, 17, 4]` | [ADD](#p3-add) [R4](#r4), [R17](#r17), [R4](#r4) |
| 495 | `[17, 7, 4, 17]` | [SLTU](#p3-sltu) [R7](#r7), [R4](#r4), [R17](#r17) |
| 496 | `[20, 12, 18, 12]` | [ADD](#p3-add) [R12](#r12), [R18](#r18), [R12](#r12) |
| 497 | `[20, 7, 12, 7]` | [ADD](#p3-add) [R7](#r7), [R12](#r12), [R7](#r7) |
| 498 | `[2, 8, 7, 24]` | [SRLI](#p3-srli) [R8](#r8), [R7](#r7), 24 |
| 499 | `[3, 8, 0, 538]` | [BR](#p3-br) [R8](#r8), 0, 538 |
| 500 | `[2, 4, 4, 1]` | [SRLI](#p3-srli) [R4](#r4), [R4](#r4), 1 |
| 501 | `[16, 12, 7, 31]` | [SLLI](#p3-slli) [R12](#r12), [R7](#r7), 31 |
| 502 | `[2, 8, 7, 1]` | [SRLI](#p3-srli) [R8](#r8), [R7](#r7), 1 |
| 503 | `[1, 7, 17, 1]` | [ANDI](#p3-andi) [R7](#r7), [R17](#r17), 1 |
| 504 | `[10, 4, 4, 7]` | [OR](#p3-or) [R4](#r4), [R4](#r4), [R7](#r7) |
| 505 | `[10, 4, 4, 12]` | [OR](#p3-or) [R4](#r4), [R4](#r4), [R12](#r12) |
| 506 | `[0, 6, 6, 1]` | [ADDI](#p3-addi) [R6](#r6), [R6](#r6), 1 |
| 507 | `[0, 12, 0, 2047]` | [ADDI](#p3-addi) [R12](#r12), [R0](#r0), 2047 |
| 508 | `[0, 7, 8, 0]` | [ADDI](#p3-addi) [R7](#r7), [R8](#r8), 0 |
| 509 | `[17, 9, 6, 12]` | [SLTU](#p3-sltu) [R9](#r9), [R6](#r6), [R12](#r12) |
| 510 | `[3, 9, 1, 538]` | [BR](#p3-br) [R9](#r9), 1, 538 |
| 511 | `[0, 4, 0, 0]` | [ADDI](#p3-addi) [R4](#r4), [R0](#r0), 0 |
| 512 | `[0, 6, 0, 2146435072]` | [ADDI](#p3-addi) [R6](#r6), [R0](#r0), 2146435072 |
| 513 | `[10, 5, 5, 6]` | [OR](#p3-or) [R5](#r5), [R5](#r5), [R6](#r6) |
| 514 | `[5, 1]` | [JREG](#p3-jreg) [R1](#r1) |
| 515 | `[17, 7, 4, 17]` | [SLTU](#p3-sltu) [R7](#r7), [R4](#r4), [R17](#r17) |
| 516 | `[8, 8, 12, 18]` | [SUB](#p3-sub) [R8](#r8), [R12](#r12), [R18](#r18) |
| 517 | `[8, 7, 8, 7]` | [SUB](#p3-sub) [R7](#r7), [R8](#r8), [R7](#r7) |
| 518 | `[8, 4, 4, 17]` | [SUB](#p3-sub) [R4](#r4), [R4](#r4), [R17](#r17) |
| 519 | `[10, 8, 4, 7]` | [OR](#p3-or) [R8](#r8), [R4](#r4), [R7](#r7) |
| 520 | `[3, 8, 0, 558]` | [BR](#p3-br) [R8](#r8), 0, 558 |
| 521 | `[0, 8, 0, 2]` | [ADDI](#p3-addi) [R8](#r8), [R0](#r0), 2 |
| 522 | `[17, 9, 13, 8]` | [SLTU](#p3-sltu) [R9](#r9), [R13](#r13), [R8](#r8) |
| 523 | `[3, 9, 1, 538]` | [BR](#p3-br) [R9](#r9), 1, 538 |
| 524 | `[2, 8, 7, 23]` | [SRLI](#p3-srli) [R8](#r8), [R7](#r7), 23 |
| 525 | `[3, 8, 1, 538]` | [BR](#p3-br) [R8](#r8), 1, 538 |
| 526 | `[0, 12, 0, 2]` | [ADDI](#p3-addi) [R12](#r12), [R0](#r0), 2 |
| 527 | `[2, 8, 4, 31]` | [SRLI](#p3-srli) [R8](#r8), [R4](#r4), 31 |
| 528 | `[16, 13, 7, 1]` | [SLLI](#p3-slli) [R13](#r13), [R7](#r7), 1 |
| 529 | `[10, 8, 13, 8]` | [OR](#p3-or) [R8](#r8), [R13](#r13), [R8](#r8) |
| 530 | `[0, 6, 6, -1]` | [ADDI](#p3-addi) [R6](#r6), [R6](#r6), -1 |
| 531 | `[16, 4, 4, 1]` | [SLLI](#p3-slli) [R4](#r4), [R4](#r4), 1 |
| 532 | `[17, 9, 6, 12]` | [SLTU](#p3-sltu) [R9](#r9), [R6](#r6), [R12](#r12) |
| 533 | `[3, 9, 1, 507]` | [BR](#p3-br) [R9](#r9), 1, 507 |
| 534 | `[2, 13, 7, 22]` | [SRLI](#p3-srli) [R13](#r13), [R7](#r7), 22 |
| 535 | `[0, 7, 8, 0]` | [ADDI](#p3-addi) [R7](#r7), [R8](#r8), 0 |
| 536 | `[3, 13, 0, 527]` | [BR](#p3-br) [R13](#r13), 0, 527 |
| 537 | `[4, 0, 507]` | [LINK](#p3-link) [R0](#r0), 507 |
| 538 | `[0, 6, 6, -1]` | [ADDI](#p3-addi) [R6](#r6), [R6](#r6), -1 |
| 539 | `[16, 6, 6, 20]` | [SLLI](#p3-slli) [R6](#r6), [R6](#r6), 20 |
| 540 | `[1, 12, 4, 7]` | [ANDI](#p3-andi) [R12](#r12), [R4](#r4), 7 |
| 541 | `[0, 8, 0, 1]` | [ADDI](#p3-addi) [R8](#r8), [R0](#r0), 1 |
| 542 | `[0, 13, 0, 4]` | [ADDI](#p3-addi) [R13](#r13), [R0](#r0), 4 |
| 543 | `[2, 4, 4, 3]` | [SRLI](#p3-srli) [R4](#r4), [R4](#r4), 3 |
| 544 | `[17, 9, 13, 12]` | [SLTU](#p3-sltu) [R9](#r9), [R13](#r13), [R12](#r12) |
| 545 | `[3, 9, 1, 549]` | [BR](#p3-br) [R9](#r9), 1, 549 |
| 546 | `[0, 12, 12, -4]` | [ADDI](#p3-addi) [R12](#r12), [R12](#r12), -4 |
| 547 | `[18, 8, 12, 0]` | [SEQZ](#p3-seqz) [R8](#r8), [R12](#r12), 0 |
| 548 | `[9, 8, 4, 8]` | [AND](#p3-and) [R8](#r8), [R4](#r4), [R8](#r8) |
| 549 | `[16, 12, 7, 29]` | [SLLI](#p3-slli) [R12](#r12), [R7](#r7), 29 |
| 550 | `[10, 12, 4, 12]` | [OR](#p3-or) [R12](#r12), [R4](#r4), [R12](#r12) |
| 551 | `[2, 7, 7, 3]` | [SRLI](#p3-srli) [R7](#r7), [R7](#r7), 3 |
| 552 | `[20, 6, 6, 7]` | [ADD](#p3-add) [R6](#r6), [R6](#r6), [R7](#r7) |
| 553 | `[20, 4, 12, 8]` | [ADD](#p3-add) [R4](#r4), [R12](#r12), [R8](#r8) |
| 554 | `[17, 7, 4, 12]` | [SLTU](#p3-sltu) [R7](#r7), [R4](#r4), [R12](#r12) |
| 555 | `[20, 6, 6, 7]` | [ADD](#p3-add) [R6](#r6), [R6](#r6), [R7](#r7) |
| 556 | `[10, 5, 6, 5]` | [OR](#p3-or) [R5](#r5), [R6](#r6), [R5](#r5) |
| 557 | `[5, 1]` | [JREG](#p3-jreg) [R1](#r1) |
| 558 | `[0, 4, 0, 0]` | [ADDI](#p3-addi) [R4](#r4), [R0](#r0), 0 |
| 559 | `[0, 5, 0, 0]` | [ADDI](#p3-addi) [R5](#r5), [R0](#r0), 0 |
| 560 | `[5, 1]` | [JREG](#p3-jreg) [R1](#r1) |
| 561 | `[0, 6, 4, 0]` | [ADDI](#p3-addi) [R6](#r6), [R4](#r4), 0 |
| 562 | `[0, 4, 0, 0]` | [ADDI](#p3-addi) [R4](#r4), [R0](#r0), 0 |
| 563 | `[2, 9, 5, 31]` | [SRLI](#p3-srli) [R9](#r9), [R5](#r5), 31 |
| 564 | `[3, 9, 1, 589]` | [BR](#p3-br) [R9](#r9), 1, 589 |
| 565 | `[16, 7, 5, 1]` | [SLLI](#p3-slli) [R7](#r7), [R5](#r5), 1 |
| 566 | `[2, 7, 7, 21]` | [SRLI](#p3-srli) [R7](#r7), [R7](#r7), 21 |
| 567 | `[0, 8, 0, 1023]` | [ADDI](#p3-addi) [R8](#r8), [R0](#r0), 1023 |
| 568 | `[17, 9, 7, 8]` | [SLTU](#p3-sltu) [R9](#r9), [R7](#r7), [R8](#r8) |
| 569 | `[3, 9, 1, 589]` | [BR](#p3-br) [R9](#r9), 1, 589 |
| 570 | `[0, 8, 0, 1054]` | [ADDI](#p3-addi) [R8](#r8), [R0](#r0), 1054 |
| 571 | `[0, 4, 0, -1]` | [ADDI](#p3-addi) [R4](#r4), [R0](#r0), -1 |
| 572 | `[17, 9, 8, 7]` | [SLTU](#p3-sltu) [R9](#r9), [R8](#r8), [R7](#r7) |
| 573 | `[3, 9, 1, 589]` | [BR](#p3-br) [R9](#r9), 1, 589 |
| 574 | `[0, 4, 0, 1048576]` | [ADDI](#p3-addi) [R4](#r4), [R0](#r0), 1048576 |
| 575 | `[0, 8, 4, -1]` | [ADDI](#p3-addi) [R8](#r8), [R4](#r4), -1 |
| 576 | `[9, 5, 5, 8]` | [AND](#p3-and) [R5](#r5), [R5](#r5), [R8](#r8) |
| 577 | `[19, 4, 6, 0]` | [SNEZ](#p3-snez) [R4](#r4), [R6](#r6), 0 |
| 578 | `[20, 5, 5, 4]` | [ADD](#p3-add) [R5](#r5), [R5](#r5), [R4](#r4) |
| 579 | `[0, 4, 6, -1]` | [ADDI](#p3-addi) [R4](#r4), [R6](#r6), -1 |
| 580 | `[0, 4, 4, 1]` | [ADDI](#p3-addi) [R4](#r4), [R4](#r4), 1 |
| 581 | `[18, 6, 4, 0]` | [SEQZ](#p3-seqz) [R6](#r6), [R4](#r4), 0 |
| 582 | `[20, 8, 6, 8]` | [ADD](#p3-add) [R8](#r8), [R6](#r6), [R8](#r8) |
| 583 | `[0, 6, 0, 1043]` | [ADDI](#p3-addi) [R6](#r6), [R0](#r0), 1043 |
| 584 | `[8, 6, 6, 7]` | [SUB](#p3-sub) [R6](#r6), [R6](#r6), [R7](#r7) |
| 585 | `[20, 5, 5, 8]` | [ADD](#p3-add) [R5](#r5), [R5](#r5), [R8](#r8) |
| 586 | `[2, 9, 6, 31]` | [SRLI](#p3-srli) [R9](#r9), [R6](#r6), 31 |
| 587 | `[3, 9, 1, 590]` | [BR](#p3-br) [R9](#r9), 1, 590 |
| 588 | `[15, 4, 5, 6]` | [SRL](#p3-srl) [R4](#r4), [R5](#r5), [R6](#r6) |
| 589 | `[5, 1]` | [JREG](#p3-jreg) [R1](#r1) |
| 590 | `[0, 6, 0, 1075]` | [ADDI](#p3-addi) [R6](#r6), [R0](#r0), 1075 |
| 591 | `[8, 6, 6, 7]` | [SUB](#p3-sub) [R6](#r6), [R6](#r6), [R7](#r7) |
| 592 | `[12, 7, 6, -1]` | [XORI](#p3-xori) [R7](#r7), [R6](#r6), -1 |
| 593 | `[16, 5, 5, 1]` | [SLLI](#p3-slli) [R5](#r5), [R5](#r5), 1 |
| 594 | `[14, 5, 5, 7]` | [SLL](#p3-sll) [R5](#r5), [R5](#r5), [R7](#r7) |
| 595 | `[15, 4, 4, 6]` | [SRL](#p3-srl) [R4](#r4), [R4](#r4), [R6](#r6) |
| 596 | `[10, 4, 4, 5]` | [OR](#p3-or) [R4](#r4), [R4](#r4), [R5](#r5) |
| 597 | `[5, 1]` | [JREG](#p3-jreg) [R1](#r1) |

</details>

## Ports with software multiply

<a id="32b-32r-26i-vera"></a>**[32b-32r-26i-Vera](#candidate-id)**. All data values are 32 bits wide. The [register layout](#regs) and [hardwired control](../../README.md#hardware-control-contract) apply here.

**One [test case](#cases) on this machine.** The [power program](../../examples/power.c) reads 3 and 5, then writes 243. This run takes 184 [executed instructions](#executed) and 194 [estimated clock ticks](#cycles).

[Opcode map](#opcode): 0 [ADDI](#p4-addi), 1 [ANDI](#p4-andi), 2 [SRLI](#p4-srli), 3 [BR](#p4-br), 4 [LINK](#p4-link), 5 [JREG](#p4-jreg), 6 [LW](#p4-lw), 7 [SW](#p4-sw), 8 [SUB](#p4-sub), 9 [AND](#p4-and), 10 [OR](#p4-or), 11 [XOR](#p4-xor), 12 [XORI](#p4-xori), 13 [ORI](#p4-ori), 14 [SLL](#p4-sll), 15 [SRL](#p4-srl), 16 [SLLI](#p4-slli), 17 [SLTU](#p4-sltu), 18 [SEQZ](#p4-seqz), 19 [SNEZ](#p4-snez), 20 [ADD](#p4-add), 21 [MULH](#p4-mulh), 22 [DIVU](#p4-divu), 23 [REMU](#p4-remu), 24 [IN](#p4-in), 25 [OUT](#p4-out).

| [Opcode](#opcode) | Instruction and [operands](#operands) | What it does |
|---:|---|---|
| 0 | <a id="p4-addi"></a>`ADDI` [dst](#operands), [src](#operands), [constant](#operands) | Add the [constant](#operands) to [src](#operands) and store the low 32 bits in [dst](#operands). |
| 1 | <a id="p4-andi"></a>`ANDI` [dst](#operands), [src](#operands), [mask](#operands) | Keep the bits of [src](#operands) whose [mask](#operands) bits are 1. Store the result in [dst](#operands). |
| 2 | <a id="p4-srli"></a>`SRLI` [dst](#operands), [src](#operands), count | Shift [src](#operands) [right](#operands) by the stored count, filling from the [left](#operands) with zeros. |
| 3 | <a id="p4-br"></a>`BR` [src](#operands), test, [target](#operands) | Jump to the absolute instruction address [target](#operands) when [src](#operands) is zero (test 0) or nonzero (test 1). Otherwise continue to the next instruction. |
| 4 | <a id="p4-link"></a>`LINK` [dst](#operands), [target](#operands) | Save the address of the next instruction in [dst](#operands), then jump to [target](#operands). Using [R0](#r0) discards the saved address. |
| 5 | <a id="p4-jreg"></a>`JREG` [src](#operands) | Jump to the address in [src](#operands). Returning to the initial return address 0xFFFFFFFF ends the simulation. |
| 6 | <a id="p4-lw"></a>`LW` [dst](#operands), base, [offset](#operands) | Read one 32-bit [word](#size) at byte address base + [offset](#operands) into [dst](#operands). The address must be divisible by four. |
| 7 | <a id="p4-sw"></a>`SW` [src](#operands), base, [offset](#operands) | Write [src](#operands) as one 32-bit [word](#size) at byte address base + [offset](#operands). The address must be divisible by four. |
| 8 | <a id="p4-sub"></a>`SUB` [dst](#operands), [left](#operands), [right](#operands) | Subtract [right](#operands) from [left](#operands) and store the low 32 bits in [dst](#operands). |
| 9 | <a id="p4-and"></a>`AND` [dst](#operands), [left](#operands), [right](#operands) | Set each result bit when both corresponding input bits are 1. |
| 10 | <a id="p4-or"></a>`OR` [dst](#operands), [left](#operands), [right](#operands) | Set each result bit when either or both corresponding input bits are 1. |
| 11 | <a id="p4-xor"></a>`XOR` [dst](#operands), [left](#operands), [right](#operands) | Set each result bit when the corresponding input bits differ. |
| 12 | <a id="p4-xori"></a>`XORI` [dst](#operands), [src](#operands), [mask](#operands) | Flip the bits of [src](#operands) selected by the [constant](#operands) [mask](#operands). |
| 13 | <a id="p4-ori"></a>`ORI` [dst](#operands), [src](#operands), [mask](#operands) | Set the bits selected by the [constant](#operands) [mask](#operands) and keep the other bits of [src](#operands). |
| 14 | <a id="p4-sll"></a>`SLL` [dst](#operands), [src](#operands), [countReg](#operands) | Shift [src](#operands) [left](#operands), dropping bits above bit 31 and filling with zeros. The low five bits of [countReg](#operands) give the shift count. |
| 15 | <a id="p4-srl"></a>`SRL` [dst](#operands), [src](#operands), [countReg](#operands) | Shift [src](#operands) [right](#operands), filling with zeros. The low five bits of [countReg](#operands) give the shift count. |
| 16 | <a id="p4-slli"></a>`SLLI` [dst](#operands), [src](#operands), count | Shift [src](#operands) [left](#operands) by the stored count, filling with zeros and keeping the low 32 bits. |
| 17 | <a id="p4-sltu"></a>`SLTU` [dst](#operands), [left](#operands), [right](#operands) | Store 1 if [left](#operands) is smaller than [right](#operands) when both are read as unsigned integers. Otherwise store 0. |
| 18 | <a id="p4-seqz"></a>`SEQZ` [dst](#operands), [src](#operands), 0 | Store 1 if [src](#operands) is zero, or 0 otherwise. The trailing field is unused. |
| 19 | <a id="p4-snez"></a>`SNEZ` [dst](#operands), [src](#operands), 0 | Store 1 if [src](#operands) is nonzero, or 0 otherwise. The trailing field is unused. |
| 20 | <a id="p4-add"></a>`ADD` [dst](#operands), [left](#operands), [right](#operands) | Add both source [registers](#regs) and store the low 32 bits in [dst](#operands). |
| 21 | <a id="p4-mulh"></a>`MULH` [dst](#operands), [left](#operands), [right](#operands) | Interpret both [registers](#regs) as signed 32-bit integers, multiply them and store bits 32–63 of the product. |
| 22 | <a id="p4-divu"></a>`DIVU` [dst](#operands), [left](#operands), [right](#operands) | Store the whole-number quotient of unsigned [left](#operands) divided by unsigned [right](#operands). A zero divisor produces 0xFFFFFFFF. |
| 23 | <a id="p4-remu"></a>`REMU` [dst](#operands), [left](#operands), [right](#operands) | Store the remainder of unsigned [left](#operands) divided by unsigned [right](#operands). A zero divisor returns [left](#operands). |
| 24 | <a id="p4-in"></a>`IN` [dst](#operands), [portReg](#operands) | Read the [device](#io) [port](#io) numbered by [portReg](#operands) into [dst](#operands). [Ports](#io) 0 and 1 supply the two inputs. |
| 25 | <a id="p4-out"></a>`OUT` [src](#operands), [portReg](#operands) | Send [src](#operands) to the [device](#io) [port](#io) numbered by [portReg](#operands). [Port](#io) 2 accepts the result. |

| Program | [Test cases](#cases) | [Start address](#start) ([entry PC](#start)) | [Program size](#size) ([words](#size)) | [Instructions executed across cases](#executed) | [Estimated clock ticks](#cycles) |
|---|---:|---:|---:|---:|---:|
| [examples/power.c](../../examples/power.c) | 6 | 34 | 52 | 1,410 | 1,470 |
| [examples/operators.c](../../examples/operators.c) | 13 | 0 | 120 | 4,052 | 5,443 |
| [examples/numeric.c](../../examples/numeric.c) | 13 | 0 | 604 | 34,943 | 35,688 |

<details>
<summary><a href="../../examples/power.c">examples/power.c</a> — 52 <a href="#size">words</a></summary>

| [PC](#start) | [Encoded word](#opcode) | [Assembly](#opcode) |
|---:|---|---|
| 0 | `[3, 5, 0, 32]` | [BR](#p4-br) [R5](#r5), 0, 32 |
| 1 | `[0, 6, 4, 0]` | [ADDI](#p4-addi) [R6](#r6), [R4](#r4), 0 |
| 2 | `[0, 4, 0, 1]` | [ADDI](#p4-addi) [R4](#r4), [R0](#r0), 1 |
| 3 | `[4, 0, 26]` | [LINK](#p4-link) [R0](#r0), 26 |
| 4 | `[0, 9, 7, 0]` | [ADDI](#p4-addi) [R9](#r9), [R7](#r7), 0 |
| 5 | `[0, 10, 4, 0]` | [ADDI](#p4-addi) [R10](#r10), [R4](#r4), 0 |
| 6 | `[0, 4, 0, 0]` | [ADDI](#p4-addi) [R4](#r4), [R0](#r0), 0 |
| 7 | `[3, 10, 0, 14]` | [BR](#p4-br) [R10](#r10), 0, 14 |
| 8 | `[1, 11, 10, 1]` | [ANDI](#p4-andi) [R11](#r11), [R10](#r10), 1 |
| 9 | `[3, 11, 0, 11]` | [BR](#p4-br) [R11](#r11), 0, 11 |
| 10 | `[20, 4, 4, 9]` | [ADD](#p4-add) [R4](#r4), [R4](#r4), [R9](#r9) |
| 11 | `[20, 9, 9, 9]` | [ADD](#p4-add) [R9](#r9), [R9](#r9), [R9](#r9) |
| 12 | `[2, 10, 10, 1]` | [SRLI](#p4-srli) [R10](#r10), [R10](#r10), 1 |
| 13 | `[4, 0, 7]` | [LINK](#p4-link) [R0](#r0), 7 |
| 14 | `[2, 5, 5, 1]` | [SRLI](#p4-srli) [R5](#r5), [R5](#r5), 1 |
| 15 | `[0, 9, 6, 0]` | [ADDI](#p4-addi) [R9](#r9), [R6](#r6), 0 |
| 16 | `[0, 10, 6, 0]` | [ADDI](#p4-addi) [R10](#r10), [R6](#r6), 0 |
| 17 | `[0, 6, 0, 0]` | [ADDI](#p4-addi) [R6](#r6), [R0](#r0), 0 |
| 18 | `[3, 10, 0, 25]` | [BR](#p4-br) [R10](#r10), 0, 25 |
| 19 | `[1, 11, 10, 1]` | [ANDI](#p4-andi) [R11](#r11), [R10](#r10), 1 |
| 20 | `[3, 11, 0, 22]` | [BR](#p4-br) [R11](#r11), 0, 22 |
| 21 | `[20, 6, 6, 9]` | [ADD](#p4-add) [R6](#r6), [R6](#r6), [R9](#r9) |
| 22 | `[20, 9, 9, 9]` | [ADD](#p4-add) [R9](#r9), [R9](#r9), [R9](#r9) |
| 23 | `[2, 10, 10, 1]` | [SRLI](#p4-srli) [R10](#r10), [R10](#r10), 1 |
| 24 | `[4, 0, 18]` | [LINK](#p4-link) [R0](#r0), 18 |
| 25 | `[3, 5, 0, 31]` | [BR](#p4-br) [R5](#r5), 0, 31 |
| 26 | `[1, 8, 5, 1]` | [ANDI](#p4-andi) [R8](#r8), [R5](#r5), 1 |
| 27 | `[0, 7, 6, 0]` | [ADDI](#p4-addi) [R7](#r7), [R6](#r6), 0 |
| 28 | `[3, 8, 1, 4]` | [BR](#p4-br) [R8](#r8), 1, 4 |
| 29 | `[0, 7, 0, 1]` | [ADDI](#p4-addi) [R7](#r7), [R0](#r0), 1 |
| 30 | `[4, 0, 4]` | [LINK](#p4-link) [R0](#r0), 4 |
| 31 | `[5, 1]` | [JREG](#p4-jreg) [R1](#r1) |
| 32 | `[0, 4, 0, 1]` | [ADDI](#p4-addi) [R4](#r4), [R0](#r0), 1 |
| 33 | `[5, 1]` | [JREG](#p4-jreg) [R1](#r1) |
| 34 | `[0, 2, 2, -16]` | [ADDI](#p4-addi) [R2](#r2), [R2](#r2), -16 |
| 35 | `[7, 1, 2, 12]` | [SW](#p4-sw) [R1](#r1), [R2](#r2), 12 |
| 36 | `[7, 3, 2, 8]` | [SW](#p4-sw) [R3](#r3), [R2](#r2), 8 |
| 37 | `[0, 4, 0, 0]` | [ADDI](#p4-addi) [R4](#r4), [R0](#r0), 0 |
| 38 | `[24, 4, 4]` | [IN](#p4-in) [R4](#r4), [R4](#r4) |
| 39 | `[0, 3, 4, 0]` | [ADDI](#p4-addi) [R3](#r3), [R4](#r4), 0 |
| 40 | `[0, 4, 0, 1]` | [ADDI](#p4-addi) [R4](#r4), [R0](#r0), 1 |
| 41 | `[24, 4, 4]` | [IN](#p4-in) [R4](#r4), [R4](#r4) |
| 42 | `[0, 5, 4, 0]` | [ADDI](#p4-addi) [R5](#r5), [R4](#r4), 0 |
| 43 | `[0, 4, 3, 0]` | [ADDI](#p4-addi) [R4](#r4), [R3](#r3), 0 |
| 44 | `[4, 1, 0]` | [LINK](#p4-link) [R1](#r1), 0 |
| 45 | `[0, 5, 4, 0]` | [ADDI](#p4-addi) [R5](#r5), [R4](#r4), 0 |
| 46 | `[0, 4, 0, 2]` | [ADDI](#p4-addi) [R4](#r4), [R0](#r0), 2 |
| 47 | `[25, 5, 4]` | [OUT](#p4-out) [R5](#r5), [R4](#r4) |
| 48 | `[6, 1, 2, 12]` | [LW](#p4-lw) [R1](#r1), [R2](#r2), 12 |
| 49 | `[6, 3, 2, 8]` | [LW](#p4-lw) [R3](#r3), [R2](#r2), 8 |
| 50 | `[0, 2, 2, 16]` | [ADDI](#p4-addi) [R2](#r2), [R2](#r2), 16 |
| 51 | `[5, 1]` | [JREG](#p4-jreg) [R1](#r1) |

</details>

<details>
<summary><a href="../../examples/operators.c">examples/operators.c</a> — 120 <a href="#size">words</a></summary>

| [PC](#start) | [Encoded word](#opcode) | [Assembly](#opcode) |
|---:|---|---|
| 0 | `[0, 2, 2, -16]` | [ADDI](#p4-addi) [R2](#r2), [R2](#r2), -16 |
| 1 | `[7, 1, 2, 12]` | [SW](#p4-sw) [R1](#r1), [R2](#r2), 12 |
| 2 | `[7, 3, 2, 8]` | [SW](#p4-sw) [R3](#r3), [R2](#r2), 8 |
| 3 | `[0, 4, 0, 0]` | [ADDI](#p4-addi) [R4](#r4), [R0](#r0), 0 |
| 4 | `[24, 4, 4]` | [IN](#p4-in) [R4](#r4), [R4](#r4) |
| 5 | `[0, 3, 4, 0]` | [ADDI](#p4-addi) [R3](#r3), [R4](#r4), 0 |
| 6 | `[0, 4, 0, 1]` | [ADDI](#p4-addi) [R4](#r4), [R0](#r0), 1 |
| 7 | `[24, 4, 4]` | [IN](#p4-in) [R4](#r4), [R4](#r4) |
| 8 | `[0, 5, 4, 0]` | [ADDI](#p4-addi) [R5](#r5), [R4](#r4), 0 |
| 9 | `[0, 4, 3, 0]` | [ADDI](#p4-addi) [R4](#r4), [R3](#r3), 0 |
| 10 | `[4, 1, 18]` | [LINK](#p4-link) [R1](#r1), 18 |
| 11 | `[0, 5, 4, 0]` | [ADDI](#p4-addi) [R5](#r5), [R4](#r4), 0 |
| 12 | `[0, 4, 0, 2]` | [ADDI](#p4-addi) [R4](#r4), [R0](#r0), 2 |
| 13 | `[25, 5, 4]` | [OUT](#p4-out) [R5](#r5), [R4](#r4) |
| 14 | `[6, 1, 2, 12]` | [LW](#p4-lw) [R1](#r1), [R2](#r2), 12 |
| 15 | `[6, 3, 2, 8]` | [LW](#p4-lw) [R3](#r3), [R2](#r2), 8 |
| 16 | `[0, 2, 2, 16]` | [ADDI](#p4-addi) [R2](#r2), [R2](#r2), 16 |
| 17 | `[5, 1]` | [JREG](#p4-jreg) [R1](#r1) |
| 18 | `[0, 2, 2, -16]` | [ADDI](#p4-addi) [R2](#r2), [R2](#r2), -16 |
| 19 | `[11, 12, 4, 5]` | [XOR](#p4-xor) [R12](#r12), [R4](#r4), [R5](#r5) |
| 20 | `[19, 13, 12, 0]` | [SNEZ](#p4-snez) [R13](#r13), [R12](#r12), 0 |
| 21 | `[17, 14, 4, 5]` | [SLTU](#p4-sltu) [R14](#r14), [R4](#r4), [R5](#r5) |
| 22 | `[12, 15, 14, 1]` | [XORI](#p4-xori) [R15](#r15), [R14](#r14), 1 |
| 23 | `[17, 16, 5, 4]` | [SLTU](#p4-sltu) [R16](#r16), [R5](#r5), [R4](#r4) |
| 24 | `[12, 17, 16, 1]` | [XORI](#p4-xori) [R17](#r17), [R16](#r16), 1 |
| 25 | `[7, 4, 2, 12]` | [SW](#p4-sw) [R4](#r4), [R2](#r2), 12 |
| 26 | `[7, 5, 2, 8]` | [SW](#p4-sw) [R5](#r5), [R2](#r2), 8 |
| 27 | `[6, 8, 2, 12]` | [LW](#p4-lw) [R8](#r8), [R2](#r2), 12 |
| 28 | `[6, 6, 2, 8]` | [LW](#p4-lw) [R6](#r6), [R2](#r2), 8 |
| 29 | `[13, 7, 5, 1]` | [ORI](#p4-ori) [R7](#r7), [R5](#r5), 1 |
| 30 | `[22, 18, 4, 7]` | [DIVU](#p4-divu) [R18](#r18), [R4](#r4), [R7](#r7) |
| 31 | `[0, 9, 18, 0]` | [ADDI](#p4-addi) [R9](#r9), [R18](#r18), 0 |
| 32 | `[0, 10, 7, 0]` | [ADDI](#p4-addi) [R10](#r10), [R7](#r7), 0 |
| 33 | `[0, 19, 0, 0]` | [ADDI](#p4-addi) [R19](#r19), [R0](#r0), 0 |
| 34 | `[3, 10, 0, 41]` | [BR](#p4-br) [R10](#r10), 0, 41 |
| 35 | `[1, 11, 10, 1]` | [ANDI](#p4-andi) [R11](#r11), [R10](#r10), 1 |
| 36 | `[3, 11, 0, 38]` | [BR](#p4-br) [R11](#r11), 0, 38 |
| 37 | `[20, 19, 19, 9]` | [ADD](#p4-add) [R19](#r19), [R19](#r19), [R9](#r9) |
| 38 | `[20, 9, 9, 9]` | [ADD](#p4-add) [R9](#r9), [R9](#r9), [R9](#r9) |
| 39 | `[2, 10, 10, 1]` | [SRLI](#p4-srli) [R10](#r10), [R10](#r10), 1 |
| 40 | `[4, 0, 34]` | [LINK](#p4-link) [R0](#r0), 34 |
| 41 | `[8, 19, 4, 19]` | [SUB](#p4-sub) [R19](#r19), [R4](#r4), [R19](#r19) |
| 42 | `[20, 20, 5, 4]` | [ADD](#p4-add) [R20](#r20), [R5](#r5), [R4](#r4) |
| 43 | `[8, 21, 4, 5]` | [SUB](#p4-sub) [R21](#r21), [R4](#r4), [R5](#r5) |
| 44 | `[0, 9, 20, 0]` | [ADDI](#p4-addi) [R9](#r9), [R20](#r20), 0 |
| 45 | `[0, 10, 21, 0]` | [ADDI](#p4-addi) [R10](#r10), [R21](#r21), 0 |
| 46 | `[0, 20, 0, 0]` | [ADDI](#p4-addi) [R20](#r20), [R0](#r0), 0 |
| 47 | `[3, 10, 0, 54]` | [BR](#p4-br) [R10](#r10), 0, 54 |
| 48 | `[1, 11, 10, 1]` | [ANDI](#p4-andi) [R11](#r11), [R10](#r10), 1 |
| 49 | `[3, 11, 0, 51]` | [BR](#p4-br) [R11](#r11), 0, 51 |
| 50 | `[20, 20, 20, 9]` | [ADD](#p4-add) [R20](#r20), [R20](#r20), [R9](#r9) |
| 51 | `[20, 9, 9, 9]` | [ADD](#p4-add) [R9](#r9), [R9](#r9), [R9](#r9) |
| 52 | `[2, 10, 10, 1]` | [SRLI](#p4-srli) [R10](#r10), [R10](#r10), 1 |
| 53 | `[4, 0, 47]` | [LINK](#p4-link) [R0](#r0), 47 |
| 54 | `[11, 18, 18, 20]` | [XOR](#p4-xor) [R18](#r18), [R18](#r18), [R20](#r20) |
| 55 | `[11, 18, 18, 19]` | [XOR](#p4-xor) [R18](#r18), [R18](#r18), [R19](#r19) |
| 56 | `[14, 19, 4, 5]` | [SLL](#p4-sll) [R19](#r19), [R4](#r4), [R5](#r5) |
| 57 | `[15, 20, 4, 5]` | [SRL](#p4-srl) [R20](#r20), [R4](#r4), [R5](#r5) |
| 58 | `[10, 19, 19, 20]` | [OR](#p4-or) [R19](#r19), [R19](#r19), [R20](#r20) |
| 59 | `[12, 20, 4, -1]` | [XORI](#p4-xori) [R20](#r20), [R4](#r4), -1 |
| 60 | `[9, 20, 20, 5]` | [AND](#p4-and) [R20](#r20), [R20](#r20), [R5](#r5) |
| 61 | `[8, 21, 0, 5]` | [SUB](#p4-sub) [R21](#r21), [R0](#r0), [R5](#r5) |
| 62 | `[10, 21, 21, 4]` | [OR](#p4-or) [R21](#r21), [R21](#r21), [R4](#r4) |
| 63 | `[11, 20, 20, 21]` | [XOR](#p4-xor) [R20](#r20), [R20](#r20), [R21](#r21) |
| 64 | `[20, 19, 19, 20]` | [ADD](#p4-add) [R19](#r19), [R19](#r19), [R20](#r20) |
| 65 | `[20, 18, 19, 18]` | [ADD](#p4-add) [R18](#r18), [R19](#r19), [R18](#r18) |
| 66 | `[16, 16, 16, 1]` | [SLLI](#p4-slli) [R16](#r16), [R16](#r16), 1 |
| 67 | `[10, 14, 16, 14]` | [OR](#p4-or) [R14](#r14), [R16](#r16), [R14](#r14) |
| 68 | `[16, 17, 17, 2]` | [SLLI](#p4-slli) [R17](#r17), [R17](#r17), 2 |
| 69 | `[10, 14, 14, 17]` | [OR](#p4-or) [R14](#r14), [R14](#r14), [R17](#r17) |
| 70 | `[16, 15, 15, 3]` | [SLLI](#p4-slli) [R15](#r15), [R15](#r15), 3 |
| 71 | `[10, 14, 14, 15]` | [OR](#p4-or) [R14](#r14), [R14](#r14), [R15](#r15) |
| 72 | `[11, 14, 18, 14]` | [XOR](#p4-xor) [R14](#r14), [R18](#r18), [R14](#r14) |
| 73 | `[18, 12, 12, 0]` | [SEQZ](#p4-seqz) [R12](#r12), [R12](#r12), 0 |
| 74 | `[16, 13, 13, 1]` | [SLLI](#p4-slli) [R13](#r13), [R13](#r13), 1 |
| 75 | `[10, 12, 13, 12]` | [OR](#p4-or) [R12](#r12), [R13](#r13), [R12](#r12) |
| 76 | `[20, 12, 14, 12]` | [ADD](#p4-add) [R12](#r12), [R14](#r14), [R12](#r12) |
| 77 | `[3, 4, 0, 80]` | [BR](#p4-br) [R4](#r4), 0, 80 |
| 78 | `[0, 8, 8, 1]` | [ADDI](#p4-addi) [R8](#r8), [R8](#r8), 1 |
| 79 | `[3, 8, 1, 83]` | [BR](#p4-br) [R8](#r8), 1, 83 |
| 80 | `[3, 5, 1, 84]` | [BR](#p4-br) [R5](#r5), 1, 84 |
| 81 | `[0, 6, 6, -1]` | [ADDI](#p4-addi) [R6](#r6), [R6](#r6), -1 |
| 82 | `[3, 6, 0, 84]` | [BR](#p4-br) [R6](#r6), 0, 84 |
| 83 | `[11, 12, 8, 12]` | [XOR](#p4-xor) [R12](#r12), [R8](#r8), [R12](#r12) |
| 84 | `[1, 13, 5, 31]` | [ANDI](#p4-andi) [R13](#r13), [R5](#r5), 31 |
| 85 | `[0, 14, 5, 0]` | [ADDI](#p4-addi) [R14](#r14), [R5](#r5), 0 |
| 86 | `[3, 4, 0, 88]` | [BR](#p4-br) [R4](#r4), 0, 88 |
| 87 | `[0, 14, 6, 0]` | [ADDI](#p4-addi) [R14](#r14), [R6](#r6), 0 |
| 88 | `[20, 12, 12, 14]` | [ADD](#p4-add) [R12](#r12), [R12](#r12), [R14](#r14) |
| 89 | `[8, 14, 5, 4]` | [SUB](#p4-sub) [R14](#r14), [R5](#r5), [R4](#r4) |
| 90 | `[20, 8, 14, 8]` | [ADD](#p4-add) [R8](#r8), [R14](#r14), [R8](#r8) |
| 91 | `[0, 9, 8, 0]` | [ADDI](#p4-addi) [R9](#r9), [R8](#r8), 0 |
| 92 | `[0, 10, 7, 0]` | [ADDI](#p4-addi) [R10](#r10), [R7](#r7), 0 |
| 93 | `[0, 8, 0, 0]` | [ADDI](#p4-addi) [R8](#r8), [R0](#r0), 0 |
| 94 | `[3, 10, 0, 101]` | [BR](#p4-br) [R10](#r10), 0, 101 |
| 95 | `[1, 11, 10, 1]` | [ANDI](#p4-andi) [R11](#r11), [R10](#r10), 1 |
| 96 | `[3, 11, 0, 98]` | [BR](#p4-br) [R11](#r11), 0, 98 |
| 97 | `[20, 8, 8, 9]` | [ADD](#p4-add) [R8](#r8), [R8](#r8), [R9](#r9) |
| 98 | `[20, 9, 9, 9]` | [ADD](#p4-add) [R9](#r9), [R9](#r9), [R9](#r9) |
| 99 | `[2, 10, 10, 1]` | [SRLI](#p4-srli) [R10](#r10), [R10](#r10), 1 |
| 100 | `[4, 0, 94]` | [LINK](#p4-link) [R0](#r0), 94 |
| 101 | `[22, 7, 8, 7]` | [DIVU](#p4-divu) [R7](#r7), [R8](#r8), [R7](#r7) |
| 102 | `[13, 8, 4, 1]` | [ORI](#p4-ori) [R8](#r8), [R4](#r4), 1 |
| 103 | `[23, 7, 7, 8]` | [REMU](#p4-remu) [R7](#r7), [R7](#r7), [R8](#r8) |
| 104 | `[0, 8, 0, -1]` | [ADDI](#p4-addi) [R8](#r8), [R0](#r0), -1 |
| 105 | `[15, 8, 8, 13]` | [SRL](#p4-srl) [R8](#r8), [R8](#r8), [R13](#r13) |
| 106 | `[9, 4, 8, 4]` | [AND](#p4-and) [R4](#r4), [R8](#r8), [R4](#r4) |
| 107 | `[9, 4, 4, 7]` | [AND](#p4-and) [R4](#r4), [R4](#r4), [R7](#r7) |
| 108 | `[10, 4, 4, 5]` | [OR](#p4-or) [R4](#r4), [R4](#r4), [R5](#r5) |
| 109 | `[11, 4, 4, 6]` | [XOR](#p4-xor) [R4](#r4), [R4](#r4), [R6](#r6) |
| 110 | `[0, 7, 4, 1]` | [ADDI](#p4-addi) [R7](#r7), [R4](#r4), 1 |
| 111 | `[11, 6, 7, 6]` | [XOR](#p4-xor) [R6](#r6), [R7](#r7), [R6](#r6) |
| 112 | `[20, 6, 12, 6]` | [ADD](#p4-add) [R6](#r6), [R12](#r12), [R6](#r6) |
| 113 | `[16, 5, 5, 16]` | [SLLI](#p4-slli) [R5](#r5), [R5](#r5), 16 |
| 114 | `[2, 5, 5, 16]` | [SRLI](#p4-srli) [R5](#r5), [R5](#r5), 16 |
| 115 | `[11, 5, 6, 5]` | [XOR](#p4-xor) [R5](#r5), [R6](#r6), [R5](#r5) |
| 116 | `[20, 4, 4, 5]` | [ADD](#p4-add) [R4](#r4), [R4](#r4), [R5](#r5) |
| 117 | `[0, 4, 4, 13]` | [ADDI](#p4-addi) [R4](#r4), [R4](#r4), 13 |
| 118 | `[0, 2, 2, 16]` | [ADDI](#p4-addi) [R2](#r2), [R2](#r2), 16 |
| 119 | `[5, 1]` | [JREG](#p4-jreg) [R1](#r1) |

</details>

<details>
<summary><a href="../../examples/numeric.c">examples/numeric.c</a> — 604 <a href="#size">words</a></summary>

| [PC](#start) | [Encoded word](#opcode) | [Assembly](#opcode) |
|---:|---|---|
| 0 | `[0, 2, 2, -16]` | [ADDI](#p4-addi) [R2](#r2), [R2](#r2), -16 |
| 1 | `[7, 1, 2, 12]` | [SW](#p4-sw) [R1](#r1), [R2](#r2), 12 |
| 2 | `[7, 3, 2, 8]` | [SW](#p4-sw) [R3](#r3), [R2](#r2), 8 |
| 3 | `[0, 4, 0, 0]` | [ADDI](#p4-addi) [R4](#r4), [R0](#r0), 0 |
| 4 | `[24, 4, 4]` | [IN](#p4-in) [R4](#r4), [R4](#r4) |
| 5 | `[0, 3, 4, 0]` | [ADDI](#p4-addi) [R3](#r3), [R4](#r4), 0 |
| 6 | `[0, 4, 0, 1]` | [ADDI](#p4-addi) [R4](#r4), [R0](#r0), 1 |
| 7 | `[24, 4, 4]` | [IN](#p4-in) [R4](#r4), [R4](#r4) |
| 8 | `[0, 5, 4, 0]` | [ADDI](#p4-addi) [R5](#r5), [R4](#r4), 0 |
| 9 | `[0, 4, 3, 0]` | [ADDI](#p4-addi) [R4](#r4), [R3](#r3), 0 |
| 10 | `[4, 1, 18]` | [LINK](#p4-link) [R1](#r1), 18 |
| 11 | `[0, 5, 4, 0]` | [ADDI](#p4-addi) [R5](#r5), [R4](#r4), 0 |
| 12 | `[0, 4, 0, 2]` | [ADDI](#p4-addi) [R4](#r4), [R0](#r0), 2 |
| 13 | `[25, 5, 4]` | [OUT](#p4-out) [R5](#r5), [R4](#r4) |
| 14 | `[6, 1, 2, 12]` | [LW](#p4-lw) [R1](#r1), [R2](#r2), 12 |
| 15 | `[6, 3, 2, 8]` | [LW](#p4-lw) [R3](#r3), [R2](#r2), 8 |
| 16 | `[0, 2, 2, 16]` | [ADDI](#p4-addi) [R2](#r2), [R2](#r2), 16 |
| 17 | `[5, 1]` | [JREG](#p4-jreg) [R1](#r1) |
| 18 | `[0, 2, 2, -32]` | [ADDI](#p4-addi) [R2](#r2), [R2](#r2), -32 |
| 19 | `[7, 1, 2, 28]` | [SW](#p4-sw) [R1](#r1), [R2](#r2), 28 |
| 20 | `[7, 3, 2, 24]` | [SW](#p4-sw) [R3](#r3), [R2](#r2), 24 |
| 21 | `[7, 22, 2, 20]` | [SW](#p4-sw) [R22](#r22), [R2](#r2), 20 |
| 22 | `[7, 23, 2, 16]` | [SW](#p4-sw) [R23](#r23), [R2](#r2), 16 |
| 23 | `[7, 24, 2, 12]` | [SW](#p4-sw) [R24](#r24), [R2](#r2), 12 |
| 24 | `[7, 25, 2, 8]` | [SW](#p4-sw) [R25](#r25), [R2](#r2), 8 |
| 25 | `[0, 22, 5, 0]` | [ADDI](#p4-addi) [R22](#r22), [R5](#r5), 0 |
| 26 | `[0, 23, 4, 0]` | [ADDI](#p4-addi) [R23](#r23), [R4](#r4), 0 |
| 27 | `[0, 4, 0, 65536]` | [ADDI](#p4-addi) [R4](#r4), [R0](#r0), 65536 |
| 28 | `[0, 4, 4, -1]` | [ADDI](#p4-addi) [R4](#r4), [R4](#r4), -1 |
| 29 | `[9, 5, 23, 4]` | [AND](#p4-and) [R5](#r5), [R23](#r23), [R4](#r4) |
| 30 | `[0, 6, 0, 4294934528]` | [ADDI](#p4-addi) [R6](#r6), [R0](#r0), 4294934528 |
| 31 | `[20, 5, 5, 6]` | [ADD](#p4-add) [R5](#r5), [R5](#r5), [R6](#r6) |
| 32 | `[9, 4, 22, 4]` | [AND](#p4-and) [R4](#r4), [R22](#r22), [R4](#r4) |
| 33 | `[0, 24, 4, 1]` | [ADDI](#p4-addi) [R24](#r24), [R4](#r4), 1 |
| 34 | `[21, 4, 5, 24]` | [MULH](#p4-mulh) [R4](#r4), [R5](#r5), [R24](#r24) |
| 35 | `[0, 9, 5, 0]` | [ADDI](#p4-addi) [R9](#r9), [R5](#r5), 0 |
| 36 | `[0, 10, 24, 0]` | [ADDI](#p4-addi) [R10](#r10), [R24](#r24), 0 |
| 37 | `[0, 5, 0, 0]` | [ADDI](#p4-addi) [R5](#r5), [R0](#r0), 0 |
| 38 | `[3, 10, 0, 45]` | [BR](#p4-br) [R10](#r10), 0, 45 |
| 39 | `[1, 11, 10, 1]` | [ANDI](#p4-andi) [R11](#r11), [R10](#r10), 1 |
| 40 | `[3, 11, 0, 42]` | [BR](#p4-br) [R11](#r11), 0, 42 |
| 41 | `[20, 5, 5, 9]` | [ADD](#p4-add) [R5](#r5), [R5](#r5), [R9](#r9) |
| 42 | `[20, 9, 9, 9]` | [ADD](#p4-add) [R9](#r9), [R9](#r9), [R9](#r9) |
| 43 | `[2, 10, 10, 1]` | [SRLI](#p4-srli) [R10](#r10), [R10](#r10), 1 |
| 44 | `[4, 0, 38]` | [LINK](#p4-link) [R0](#r0), 38 |
| 45 | `[0, 3, 5, 17]` | [ADDI](#p4-addi) [R3](#r3), [R5](#r5), 17 |
| 46 | `[17, 5, 3, 5]` | [SLTU](#p4-sltu) [R5](#r5), [R3](#r3), [R5](#r5) |
| 47 | `[20, 5, 4, 5]` | [ADD](#p4-add) [R5](#r5), [R4](#r4), [R5](#r5) |
| 48 | `[0, 4, 3, 0]` | [ADDI](#p4-addi) [R4](#r4), [R3](#r3), 0 |
| 49 | `[0, 6, 24, 0]` | [ADDI](#p4-addi) [R6](#r6), [R24](#r24), 0 |
| 50 | `[0, 7, 0, 0]` | [ADDI](#p4-addi) [R7](#r7), [R0](#r0), 0 |
| 51 | `[4, 1, 91]` | [LINK](#p4-link) [R1](#r1), 91 |
| 52 | `[0, 25, 4, 0]` | [ADDI](#p4-addi) [R25](#r25), [R4](#r4), 0 |
| 53 | `[0, 9, 4, 0]` | [ADDI](#p4-addi) [R9](#r9), [R4](#r4), 0 |
| 54 | `[0, 10, 24, 0]` | [ADDI](#p4-addi) [R10](#r10), [R24](#r24), 0 |
| 55 | `[0, 24, 0, 0]` | [ADDI](#p4-addi) [R24](#r24), [R0](#r0), 0 |
| 56 | `[3, 10, 0, 63]` | [BR](#p4-br) [R10](#r10), 0, 63 |
| 57 | `[1, 11, 10, 1]` | [ANDI](#p4-andi) [R11](#r11), [R10](#r10), 1 |
| 58 | `[3, 11, 0, 60]` | [BR](#p4-br) [R11](#r11), 0, 60 |
| 59 | `[20, 24, 24, 9]` | [ADD](#p4-add) [R24](#r24), [R24](#r24), [R9](#r9) |
| 60 | `[20, 9, 9, 9]` | [ADD](#p4-add) [R9](#r9), [R9](#r9), [R9](#r9) |
| 61 | `[2, 10, 10, 1]` | [SRLI](#p4-srli) [R10](#r10), [R10](#r10), 1 |
| 62 | `[4, 0, 56]` | [LINK](#p4-link) [R0](#r0), 56 |
| 63 | `[1, 4, 23, 255]` | [ANDI](#p4-andi) [R4](#r4), [R23](#r23), 255 |
| 64 | `[4, 1, 153]` | [LINK](#p4-link) [R1](#r1), 153 |
| 65 | `[0, 23, 4, 0]` | [ADDI](#p4-addi) [R23](#r23), [R4](#r4), 0 |
| 66 | `[1, 4, 22, 15]` | [ANDI](#p4-andi) [R4](#r4), [R22](#r22), 15 |
| 67 | `[0, 4, 4, 1]` | [ADDI](#p4-addi) [R4](#r4), [R4](#r4), 1 |
| 68 | `[4, 1, 153]` | [LINK](#p4-link) [R1](#r1), 153 |
| 69 | `[0, 5, 4, 0]` | [ADDI](#p4-addi) [R5](#r5), [R4](#r4), 0 |
| 70 | `[0, 4, 23, 0]` | [ADDI](#p4-addi) [R4](#r4), [R23](#r23), 0 |
| 71 | `[4, 1, 180]` | [LINK](#p4-link) [R1](#r1), 180 |
| 72 | `[4, 1, 315]` | [LINK](#p4-link) [R1](#r1), 315 |
| 73 | `[0, 7, 0, 1073217536]` | [ADDI](#p4-addi) [R7](#r7), [R0](#r0), 1073217536 |
| 74 | `[0, 6, 0, 0]` | [ADDI](#p4-addi) [R6](#r6), [R0](#r0), 0 |
| 75 | `[4, 1, 354]` | [LINK](#p4-link) [R1](#r1), 354 |
| 76 | `[0, 6, 4, 0]` | [ADDI](#p4-addi) [R6](#r6), [R4](#r4), 0 |
| 77 | `[0, 7, 5, 0]` | [ADDI](#p4-addi) [R7](#r7), [R5](#r5), 0 |
| 78 | `[4, 1, 354]` | [LINK](#p4-link) [R1](#r1), 354 |
| 79 | `[20, 3, 3, 25]` | [ADD](#p4-add) [R3](#r3), [R3](#r3), [R25](#r25) |
| 80 | `[8, 3, 3, 24]` | [SUB](#p4-sub) [R3](#r3), [R3](#r3), [R24](#r24) |
| 81 | `[4, 1, 567]` | [LINK](#p4-link) [R1](#r1), 567 |
| 82 | `[11, 4, 3, 4]` | [XOR](#p4-xor) [R4](#r4), [R3](#r3), [R4](#r4) |
| 83 | `[6, 1, 2, 28]` | [LW](#p4-lw) [R1](#r1), [R2](#r2), 28 |
| 84 | `[6, 3, 2, 24]` | [LW](#p4-lw) [R3](#r3), [R2](#r2), 24 |
| 85 | `[6, 22, 2, 20]` | [LW](#p4-lw) [R22](#r22), [R2](#r2), 20 |
| 86 | `[6, 23, 2, 16]` | [LW](#p4-lw) [R23](#r23), [R2](#r2), 16 |
| 87 | `[6, 24, 2, 12]` | [LW](#p4-lw) [R24](#r24), [R2](#r2), 12 |
| 88 | `[6, 25, 2, 8]` | [LW](#p4-lw) [R25](#r25), [R2](#r2), 8 |
| 89 | `[0, 2, 2, 32]` | [ADDI](#p4-addi) [R2](#r2), [R2](#r2), 32 |
| 90 | `[5, 1]` | [JREG](#p4-jreg) [R1](#r1) |
| 91 | `[2, 9, 5, 31]` | [SRLI](#p4-srli) [R9](#r9), [R5](#r5), 31 |
| 92 | `[3, 9, 1, 101]` | [BR](#p4-br) [R9](#r9), 1, 101 |
| 93 | `[0, 13, 5, 0]` | [ADDI](#p4-addi) [R13](#r13), [R5](#r5), 0 |
| 94 | `[2, 9, 7, 31]` | [SRLI](#p4-srli) [R9](#r9), [R7](#r7), 31 |
| 95 | `[3, 9, 0, 107]` | [BR](#p4-br) [R9](#r9), 0, 107 |
| 96 | `[19, 8, 6, 0]` | [SNEZ](#p4-snez) [R8](#r8), [R6](#r6), 0 |
| 97 | `[8, 6, 0, 6]` | [SUB](#p4-sub) [R6](#r6), [R0](#r0), [R6](#r6) |
| 98 | `[8, 12, 0, 7]` | [SUB](#p4-sub) [R12](#r12), [R0](#r0), [R7](#r7) |
| 99 | `[8, 14, 12, 8]` | [SUB](#p4-sub) [R14](#r14), [R12](#r12), [R8](#r8) |
| 100 | `[4, 0, 108]` | [LINK](#p4-link) [R0](#r0), 108 |
| 101 | `[19, 8, 4, 0]` | [SNEZ](#p4-snez) [R8](#r8), [R4](#r4), 0 |
| 102 | `[8, 4, 0, 4]` | [SUB](#p4-sub) [R4](#r4), [R0](#r0), [R4](#r4) |
| 103 | `[8, 12, 0, 5]` | [SUB](#p4-sub) [R12](#r12), [R0](#r0), [R5](#r5) |
| 104 | `[8, 13, 12, 8]` | [SUB](#p4-sub) [R13](#r13), [R12](#r12), [R8](#r8) |
| 105 | `[2, 9, 7, 31]` | [SRLI](#p4-srli) [R9](#r9), [R7](#r7), 31 |
| 106 | `[3, 9, 1, 96]` | [BR](#p4-br) [R9](#r9), 1, 96 |
| 107 | `[0, 14, 7, 0]` | [ADDI](#p4-addi) [R14](#r14), [R7](#r7), 0 |
| 108 | `[0, 17, 0, 0]` | [ADDI](#p4-addi) [R17](#r17), [R0](#r0), 0 |
| 109 | `[0, 16, 0, 0]` | [ADDI](#p4-addi) [R16](#r16), [R0](#r0), 0 |
| 110 | `[0, 8, 0, 0]` | [ADDI](#p4-addi) [R8](#r8), [R0](#r0), 0 |
| 111 | `[0, 12, 0, 0]` | [ADDI](#p4-addi) [R12](#r12), [R0](#r0), 0 |
| 112 | `[0, 15, 0, 64]` | [ADDI](#p4-addi) [R15](#r15), [R0](#r0), 64 |
| 113 | `[16, 18, 17, 1]` | [SLLI](#p4-slli) [R18](#r18), [R17](#r17), 1 |
| 114 | `[2, 19, 13, 31]` | [SRLI](#p4-srli) [R19](#r19), [R13](#r13), 31 |
| 115 | `[2, 17, 17, 31]` | [SRLI](#p4-srli) [R17](#r17), [R17](#r17), 31 |
| 116 | `[16, 16, 16, 1]` | [SLLI](#p4-slli) [R16](#r16), [R16](#r16), 1 |
| 117 | `[10, 16, 16, 17]` | [OR](#p4-or) [R16](#r16), [R16](#r16), [R17](#r17) |
| 118 | `[10, 17, 18, 19]` | [OR](#p4-or) [R17](#r17), [R18](#r18), [R19](#r19) |
| 119 | `[11, 9, 16, 14]` | [XOR](#p4-xor) [R9](#r9), [R16](#r16), [R14](#r14) |
| 120 | `[3, 9, 0, 123]` | [BR](#p4-br) [R9](#r9), 0, 123 |
| 121 | `[17, 18, 16, 14]` | [SLTU](#p4-sltu) [R18](#r18), [R16](#r16), [R14](#r14) |
| 122 | `[4, 0, 124]` | [LINK](#p4-link) [R0](#r0), 124 |
| 123 | `[17, 18, 17, 6]` | [SLTU](#p4-sltu) [R18](#r18), [R17](#r17), [R6](#r6) |
| 124 | `[2, 19, 4, 31]` | [SRLI](#p4-srli) [R19](#r19), [R4](#r4), 31 |
| 125 | `[16, 13, 13, 1]` | [SLLI](#p4-slli) [R13](#r13), [R13](#r13), 1 |
| 126 | `[10, 13, 13, 19]` | [OR](#p4-or) [R13](#r13), [R13](#r13), [R19](#r19) |
| 127 | `[16, 4, 4, 1]` | [SLLI](#p4-slli) [R4](#r4), [R4](#r4), 1 |
| 128 | `[2, 19, 8, 31]` | [SRLI](#p4-srli) [R19](#r19), [R8](#r8), 31 |
| 129 | `[16, 12, 12, 1]` | [SLLI](#p4-slli) [R12](#r12), [R12](#r12), 1 |
| 130 | `[10, 12, 12, 19]` | [OR](#p4-or) [R12](#r12), [R12](#r12), [R19](#r19) |
| 131 | `[16, 8, 8, 1]` | [SLLI](#p4-slli) [R8](#r8), [R8](#r8), 1 |
| 132 | `[12, 18, 18, 1]` | [XORI](#p4-xori) [R18](#r18), [R18](#r18), 1 |
| 133 | `[10, 8, 8, 18]` | [OR](#p4-or) [R8](#r8), [R8](#r8), [R18](#r18) |
| 134 | `[8, 18, 0, 18]` | [SUB](#p4-sub) [R18](#r18), [R0](#r0), [R18](#r18) |
| 135 | `[9, 19, 18, 14]` | [AND](#p4-and) [R19](#r19), [R18](#r18), [R14](#r14) |
| 136 | `[9, 18, 18, 6]` | [AND](#p4-and) [R18](#r18), [R18](#r18), [R6](#r6) |
| 137 | `[17, 20, 17, 18]` | [SLTU](#p4-sltu) [R20](#r20), [R17](#r17), [R18](#r18) |
| 138 | `[8, 16, 16, 19]` | [SUB](#p4-sub) [R16](#r16), [R16](#r16), [R19](#r19) |
| 139 | `[8, 16, 16, 20]` | [SUB](#p4-sub) [R16](#r16), [R16](#r16), [R20](#r20) |
| 140 | `[0, 15, 15, -1]` | [ADDI](#p4-addi) [R15](#r15), [R15](#r15), -1 |
| 141 | `[8, 17, 17, 18]` | [SUB](#p4-sub) [R17](#r17), [R17](#r17), [R18](#r18) |
| 142 | `[3, 15, 1, 113]` | [BR](#p4-br) [R15](#r15), 1, 113 |
| 143 | `[11, 5, 7, 5]` | [XOR](#p4-xor) [R5](#r5), [R7](#r7), [R5](#r5) |
| 144 | `[2, 9, 5, 31]` | [SRLI](#p4-srli) [R9](#r9), [R5](#r5), 31 |
| 145 | `[3, 9, 0, 150]` | [BR](#p4-br) [R9](#r9), 0, 150 |
| 146 | `[19, 4, 8, 0]` | [SNEZ](#p4-snez) [R4](#r4), [R8](#r8), 0 |
| 147 | `[8, 12, 0, 12]` | [SUB](#p4-sub) [R12](#r12), [R0](#r0), [R12](#r12) |
| 148 | `[8, 12, 12, 4]` | [SUB](#p4-sub) [R12](#r12), [R12](#r12), [R4](#r4) |
| 149 | `[8, 8, 0, 8]` | [SUB](#p4-sub) [R8](#r8), [R0](#r0), [R8](#r8) |
| 150 | `[0, 4, 8, 0]` | [ADDI](#p4-addi) [R4](#r4), [R8](#r8), 0 |
| 151 | `[0, 5, 12, 0]` | [ADDI](#p4-addi) [R5](#r5), [R12](#r12), 0 |
| 152 | `[5, 1]` | [JREG](#p4-jreg) [R1](#r1) |
| 153 | `[3, 4, 0, 179]` | [BR](#p4-br) [R4](#r4), 0, 179 |
| 154 | `[0, 5, 0, 260046848]` | [ADDI](#p4-addi) [R5](#r5), [R0](#r0), 260046848 |
| 155 | `[2, 9, 4, 31]` | [SRLI](#p4-srli) [R9](#r9), [R4](#r4), 31 |
| 156 | `[3, 9, 1, 162]` | [BR](#p4-br) [R9](#r9), 1, 162 |
| 157 | `[0, 6, 0, 4286578688]` | [ADDI](#p4-addi) [R6](#r6), [R0](#r0), 4286578688 |
| 158 | `[16, 4, 4, 1]` | [SLLI](#p4-slli) [R4](#r4), [R4](#r4), 1 |
| 159 | `[20, 5, 5, 6]` | [ADD](#p4-add) [R5](#r5), [R5](#r5), [R6](#r6) |
| 160 | `[2, 9, 4, 31]` | [SRLI](#p4-srli) [R9](#r9), [R4](#r4), 31 |
| 161 | `[3, 9, 0, 158]` | [BR](#p4-br) [R9](#r9), 0, 158 |
| 162 | `[1, 6, 4, 31]` | [ANDI](#p4-andi) [R6](#r6), [R4](#r4), 31 |
| 163 | `[19, 6, 6, 0]` | [SNEZ](#p4-snez) [R6](#r6), [R6](#r6), 0 |
| 164 | `[16, 7, 4, 24]` | [SLLI](#p4-slli) [R7](#r7), [R4](#r4), 24 |
| 165 | `[2, 7, 7, 29]` | [SRLI](#p4-srli) [R7](#r7), [R7](#r7), 29 |
| 166 | `[10, 7, 7, 6]` | [OR](#p4-or) [R7](#r7), [R7](#r7), [R6](#r6) |
| 167 | `[0, 6, 0, 1]` | [ADDI](#p4-addi) [R6](#r6), [R0](#r0), 1 |
| 168 | `[0, 8, 0, 4]` | [ADDI](#p4-addi) [R8](#r8), [R0](#r0), 4 |
| 169 | `[2, 4, 4, 8]` | [SRLI](#p4-srli) [R4](#r4), [R4](#r4), 8 |
| 170 | `[17, 9, 8, 7]` | [SLTU](#p4-sltu) [R9](#r9), [R8](#r8), [R7](#r7) |
| 171 | `[3, 9, 1, 175]` | [BR](#p4-br) [R9](#r9), 1, 175 |
| 172 | `[0, 7, 7, -4]` | [ADDI](#p4-addi) [R7](#r7), [R7](#r7), -4 |
| 173 | `[18, 6, 7, 0]` | [SEQZ](#p4-seqz) [R6](#r6), [R7](#r7), 0 |
| 174 | `[9, 6, 4, 6]` | [AND](#p4-and) [R6](#r6), [R4](#r4), [R6](#r6) |
| 175 | `[20, 4, 5, 4]` | [ADD](#p4-add) [R4](#r4), [R5](#r5), [R4](#r4) |
| 176 | `[0, 5, 0, 1056964608]` | [ADDI](#p4-addi) [R5](#r5), [R0](#r0), 1056964608 |
| 177 | `[20, 5, 6, 5]` | [ADD](#p4-add) [R5](#r5), [R6](#r6), [R5](#r5) |
| 178 | `[20, 4, 4, 5]` | [ADD](#p4-add) [R4](#r4), [R4](#r4), [R5](#r5) |
| 179 | `[5, 1]` | [JREG](#p4-jreg) [R1](#r1) |
| 180 | `[0, 6, 4, 0]` | [ADDI](#p4-addi) [R6](#r6), [R4](#r4), 0 |
| 181 | `[0, 12, 0, 2147483648]` | [ADDI](#p4-addi) [R12](#r12), [R0](#r0), 2147483648 |
| 182 | `[0, 13, 12, -1]` | [ADDI](#p4-addi) [R13](#r13), [R12](#r12), -1 |
| 183 | `[9, 7, 4, 13]` | [AND](#p4-and) [R7](#r7), [R4](#r4), [R13](#r13) |
| 184 | `[0, 14, 0, 2139095040]` | [ADDI](#p4-addi) [R14](#r14), [R0](#r0), 2139095040 |
| 185 | `[0, 4, 0, 2143289344]` | [ADDI](#p4-addi) [R4](#r4), [R0](#r0), 2143289344 |
| 186 | `[17, 9, 14, 7]` | [SLTU](#p4-sltu) [R9](#r9), [R14](#r14), [R7](#r7) |
| 187 | `[3, 9, 1, 199]` | [BR](#p4-br) [R9](#r9), 1, 199 |
| 188 | `[9, 8, 5, 13]` | [AND](#p4-and) [R8](#r8), [R5](#r5), [R13](#r13) |
| 189 | `[17, 9, 14, 8]` | [SLTU](#p4-sltu) [R9](#r9), [R14](#r14), [R8](#r8) |
| 190 | `[3, 9, 1, 199]` | [BR](#p4-br) [R9](#r9), 1, 199 |
| 191 | `[10, 14, 5, 6]` | [OR](#p4-or) [R14](#r14), [R5](#r5), [R6](#r6) |
| 192 | `[9, 13, 14, 13]` | [AND](#p4-and) [R13](#r13), [R14](#r14), [R13](#r13) |
| 193 | `[3, 13, 0, 199]` | [BR](#p4-br) [R13](#r13), 0, 199 |
| 194 | `[0, 13, 0, 2139095040]` | [ADDI](#p4-addi) [R13](#r13), [R0](#r0), 2139095040 |
| 195 | `[11, 9, 7, 13]` | [XOR](#p4-xor) [R9](#r9), [R7](#r7), [R13](#r13) |
| 196 | `[3, 9, 1, 200]` | [BR](#p4-br) [R9](#r9), 1, 200 |
| 197 | `[11, 9, 8, 13]` | [XOR](#p4-xor) [R9](#r9), [R8](#r8), [R13](#r13) |
| 198 | `[3, 9, 1, 200]` | [BR](#p4-br) [R9](#r9), 1, 200 |
| 199 | `[5, 1]` | [JREG](#p4-jreg) [R1](#r1) |
| 200 | `[11, 4, 5, 6]` | [XOR](#p4-xor) [R4](#r4), [R5](#r5), [R6](#r6) |
| 201 | `[9, 4, 4, 12]` | [AND](#p4-and) [R4](#r4), [R4](#r4), [R12](#r12) |
| 202 | `[11, 9, 7, 13]` | [XOR](#p4-xor) [R9](#r9), [R7](#r7), [R13](#r13) |
| 203 | `[3, 9, 0, 261]` | [BR](#p4-br) [R9](#r9), 0, 261 |
| 204 | `[3, 8, 0, 261]` | [BR](#p4-br) [R8](#r8), 0, 261 |
| 205 | `[3, 7, 0, 199]` | [BR](#p4-br) [R7](#r7), 0, 199 |
| 206 | `[0, 12, 0, 2139095040]` | [ADDI](#p4-addi) [R12](#r12), [R0](#r0), 2139095040 |
| 207 | `[11, 9, 8, 12]` | [XOR](#p4-xor) [R9](#r9), [R8](#r8), [R12](#r12) |
| 208 | `[3, 9, 0, 199]` | [BR](#p4-br) [R9](#r9), 0, 199 |
| 209 | `[0, 12, 0, 8388608]` | [ADDI](#p4-addi) [R12](#r12), [R0](#r0), 8388608 |
| 210 | `[0, 13, 12, -1]` | [ADDI](#p4-addi) [R13](#r13), [R12](#r12), -1 |
| 211 | `[2, 7, 7, 23]` | [SRLI](#p4-srli) [R7](#r7), [R7](#r7), 23 |
| 212 | `[9, 6, 6, 13]` | [AND](#p4-and) [R6](#r6), [R6](#r6), [R13](#r13) |
| 213 | `[3, 7, 0, 216]` | [BR](#p4-br) [R7](#r7), 0, 216 |
| 214 | `[10, 12, 6, 12]` | [OR](#p4-or) [R12](#r12), [R6](#r6), [R12](#r12) |
| 215 | `[4, 0, 223]` | [LINK](#p4-link) [R0](#r0), 223 |
| 216 | `[0, 7, 0, 1]` | [ADDI](#p4-addi) [R7](#r7), [R0](#r0), 1 |
| 217 | `[16, 12, 6, 1]` | [SLLI](#p4-slli) [R12](#r12), [R6](#r6), 1 |
| 218 | `[16, 14, 6, 9]` | [SLLI](#p4-slli) [R14](#r14), [R6](#r6), 9 |
| 219 | `[0, 7, 7, -1]` | [ADDI](#p4-addi) [R7](#r7), [R7](#r7), -1 |
| 220 | `[0, 6, 12, 0]` | [ADDI](#p4-addi) [R6](#r6), [R12](#r12), 0 |
| 221 | `[2, 9, 14, 31]` | [SRLI](#p4-srli) [R9](#r9), [R14](#r14), 31 |
| 222 | `[3, 9, 0, 217]` | [BR](#p4-br) [R9](#r9), 0, 217 |
| 223 | `[2, 6, 8, 23]` | [SRLI](#p4-srli) [R6](#r6), [R8](#r8), 23 |
| 224 | `[9, 8, 5, 13]` | [AND](#p4-and) [R8](#r8), [R5](#r5), [R13](#r13) |
| 225 | `[3, 6, 0, 229]` | [BR](#p4-br) [R6](#r6), 0, 229 |
| 226 | `[0, 5, 0, 8388608]` | [ADDI](#p4-addi) [R5](#r5), [R0](#r0), 8388608 |
| 227 | `[10, 5, 8, 5]` | [OR](#p4-or) [R5](#r5), [R8](#r8), [R5](#r5) |
| 228 | `[4, 0, 236]` | [LINK](#p4-link) [R0](#r0), 236 |
| 229 | `[0, 6, 0, 1]` | [ADDI](#p4-addi) [R6](#r6), [R0](#r0), 1 |
| 230 | `[16, 5, 8, 1]` | [SLLI](#p4-slli) [R5](#r5), [R8](#r8), 1 |
| 231 | `[16, 13, 8, 9]` | [SLLI](#p4-slli) [R13](#r13), [R8](#r8), 9 |
| 232 | `[0, 6, 6, -1]` | [ADDI](#p4-addi) [R6](#r6), [R6](#r6), -1 |
| 233 | `[0, 8, 5, 0]` | [ADDI](#p4-addi) [R8](#r8), [R5](#r5), 0 |
| 234 | `[2, 9, 13, 31]` | [SRLI](#p4-srli) [R9](#r9), [R13](#r13), 31 |
| 235 | `[3, 9, 0, 230]` | [BR](#p4-br) [R9](#r9), 0, 230 |
| 236 | `[0, 13, 0, 0]` | [ADDI](#p4-addi) [R13](#r13), [R0](#r0), 0 |
| 237 | `[17, 8, 12, 5]` | [SLTU](#p4-sltu) [R8](#r8), [R12](#r12), [R5](#r5) |
| 238 | `[14, 12, 12, 8]` | [SLL](#p4-sll) [R12](#r12), [R12](#r12), [R8](#r8) |
| 239 | `[12, 8, 8, 127]` | [XORI](#p4-xori) [R8](#r8), [R8](#r8), 127 |
| 240 | `[0, 14, 0, 27]` | [ADDI](#p4-addi) [R14](#r14), [R0](#r0), 27 |
| 241 | `[16, 13, 13, 1]` | [SLLI](#p4-slli) [R13](#r13), [R13](#r13), 1 |
| 242 | `[17, 15, 12, 5]` | [SLTU](#p4-sltu) [R15](#r15), [R12](#r12), [R5](#r5) |
| 243 | `[12, 16, 15, 1]` | [XORI](#p4-xori) [R16](#r16), [R15](#r15), 1 |
| 244 | `[0, 15, 15, -1]` | [ADDI](#p4-addi) [R15](#r15), [R15](#r15), -1 |
| 245 | `[9, 15, 15, 5]` | [AND](#p4-and) [R15](#r15), [R15](#r15), [R5](#r5) |
| 246 | `[8, 12, 12, 15]` | [SUB](#p4-sub) [R12](#r12), [R12](#r12), [R15](#r15) |
| 247 | `[10, 13, 13, 16]` | [OR](#p4-or) [R13](#r13), [R13](#r13), [R16](#r16) |
| 248 | `[0, 14, 14, -1]` | [ADDI](#p4-addi) [R14](#r14), [R14](#r14), -1 |
| 249 | `[16, 12, 12, 1]` | [SLLI](#p4-slli) [R12](#r12), [R12](#r12), 1 |
| 250 | `[3, 14, 1, 241]` | [BR](#p4-br) [R14](#r14), 1, 241 |
| 251 | `[8, 6, 7, 6]` | [SUB](#p4-sub) [R6](#r6), [R7](#r7), [R6](#r6) |
| 252 | `[20, 6, 6, 8]` | [ADD](#p4-add) [R6](#r6), [R6](#r6), [R8](#r8) |
| 253 | `[19, 5, 12, 0]` | [SNEZ](#p4-snez) [R5](#r5), [R12](#r12), 0 |
| 254 | `[10, 5, 13, 5]` | [OR](#p4-or) [R5](#r5), [R13](#r13), [R5](#r5) |
| 255 | `[3, 6, 0, 264]` | [BR](#p4-br) [R6](#r6), 0, 264 |
| 256 | `[2, 9, 6, 31]` | [SRLI](#p4-srli) [R9](#r9), [R6](#r6), 31 |
| 257 | `[3, 9, 1, 264]` | [BR](#p4-br) [R9](#r9), 1, 264 |
| 258 | `[0, 7, 0, 255]` | [ADDI](#p4-addi) [R7](#r7), [R0](#r0), 255 |
| 259 | `[17, 9, 6, 7]` | [SLTU](#p4-sltu) [R9](#r9), [R6](#r6), [R7](#r7) |
| 260 | `[3, 9, 1, 299]` | [BR](#p4-br) [R9](#r9), 1, 299 |
| 261 | `[0, 5, 0, 2139095040]` | [ADDI](#p4-addi) [R5](#r5), [R0](#r0), 2139095040 |
| 262 | `[10, 4, 4, 5]` | [OR](#p4-or) [R4](#r4), [R4](#r4), [R5](#r5) |
| 263 | `[5, 1]` | [JREG](#p4-jreg) [R1](#r1) |
| 264 | `[0, 7, 0, 1]` | [ADDI](#p4-addi) [R7](#r7), [R0](#r0), 1 |
| 265 | `[8, 7, 7, 6]` | [SUB](#p4-sub) [R7](#r7), [R7](#r7), [R6](#r6) |
| 266 | `[0, 8, 0, 64]` | [ADDI](#p4-addi) [R8](#r8), [R0](#r0), 64 |
| 267 | `[17, 9, 7, 8]` | [SLTU](#p4-sltu) [R9](#r9), [R7](#r7), [R8](#r8) |
| 268 | `[3, 9, 1, 271]` | [BR](#p4-br) [R9](#r9), 1, 271 |
| 269 | `[19, 5, 5, 0]` | [SNEZ](#p4-snez) [R5](#r5), [R5](#r5), 0 |
| 270 | `[4, 0, 298]` | [LINK](#p4-link) [R0](#r0), 298 |
| 271 | `[15, 8, 5, 7]` | [SRL](#p4-srl) [R8](#r8), [R5](#r5), [R7](#r7) |
| 272 | `[0, 7, 7, -32]` | [ADDI](#p4-addi) [R7](#r7), [R7](#r7), -32 |
| 273 | `[2, 9, 7, 31]` | [SRLI](#p4-srli) [R9](#r9), [R7](#r7), 31 |
| 274 | `[8, 9, 0, 9]` | [SUB](#p4-sub) [R9](#r9), [R0](#r0), [R9](#r9) |
| 275 | `[16, 9, 9, 1]` | [SLLI](#p4-slli) [R9](#r9), [R9](#r9), 1 |
| 276 | `[2, 7, 7, 31]` | [SRLI](#p4-srli) [R7](#r7), [R7](#r7), 31 |
| 277 | `[10, 7, 7, 9]` | [OR](#p4-or) [R7](#r7), [R7](#r7), [R9](#r9) |
| 278 | `[9, 7, 7, 8]` | [AND](#p4-and) [R7](#r7), [R7](#r7), [R8](#r8) |
| 279 | `[0, 8, 6, 31]` | [ADDI](#p4-addi) [R8](#r8), [R6](#r6), 31 |
| 280 | `[0, 12, 6, 63]` | [ADDI](#p4-addi) [R12](#r12), [R6](#r6), 63 |
| 281 | `[2, 9, 8, 31]` | [SRLI](#p4-srli) [R9](#r9), [R8](#r8), 31 |
| 282 | `[3, 9, 1, 285]` | [BR](#p4-br) [R9](#r9), 1, 285 |
| 283 | `[14, 6, 5, 8]` | [SLL](#p4-sll) [R6](#r6), [R5](#r5), [R8](#r8) |
| 284 | `[4, 0, 288]` | [LINK](#p4-link) [R0](#r0), 288 |
| 285 | `[8, 6, 0, 6]` | [SUB](#p4-sub) [R6](#r6), [R0](#r0), [R6](#r6) |
| 286 | `[2, 13, 5, 1]` | [SRLI](#p4-srli) [R13](#r13), [R5](#r5), 1 |
| 287 | `[15, 6, 13, 6]` | [SRL](#p4-srl) [R6](#r6), [R13](#r13), [R6](#r6) |
| 288 | `[14, 5, 5, 12]` | [SLL](#p4-sll) [R5](#r5), [R5](#r5), [R12](#r12) |
| 289 | `[2, 9, 8, 31]` | [SRLI](#p4-srli) [R9](#r9), [R8](#r8), 31 |
| 290 | `[8, 9, 0, 9]` | [SUB](#p4-sub) [R9](#r9), [R0](#r0), [R9](#r9) |
| 291 | `[16, 9, 9, 1]` | [SLLI](#p4-slli) [R9](#r9), [R9](#r9), 1 |
| 292 | `[2, 8, 8, 31]` | [SRLI](#p4-srli) [R8](#r8), [R8](#r8), 31 |
| 293 | `[10, 8, 8, 9]` | [OR](#p4-or) [R8](#r8), [R8](#r8), [R9](#r9) |
| 294 | `[9, 5, 8, 5]` | [AND](#p4-and) [R5](#r5), [R8](#r8), [R5](#r5) |
| 295 | `[10, 5, 5, 6]` | [OR](#p4-or) [R5](#r5), [R5](#r5), [R6](#r6) |
| 296 | `[19, 5, 5, 0]` | [SNEZ](#p4-snez) [R5](#r5), [R5](#r5), 0 |
| 297 | `[10, 5, 7, 5]` | [OR](#p4-or) [R5](#r5), [R7](#r7), [R5](#r5) |
| 298 | `[0, 6, 0, 1]` | [ADDI](#p4-addi) [R6](#r6), [R0](#r0), 1 |
| 299 | `[16, 6, 6, 23]` | [SLLI](#p4-slli) [R6](#r6), [R6](#r6), 23 |
| 300 | `[1, 7, 5, 7]` | [ANDI](#p4-andi) [R7](#r7), [R5](#r5), 7 |
| 301 | `[0, 9, 0, 5]` | [ADDI](#p4-addi) [R9](#r9), [R0](#r0), 5 |
| 302 | `[17, 7, 7, 9]` | [SLTU](#p4-sltu) [R7](#r7), [R7](#r7), [R9](#r9) |
| 303 | `[12, 7, 7, 1]` | [XORI](#p4-xori) [R7](#r7), [R7](#r7), 1 |
| 304 | `[1, 8, 5, 15]` | [ANDI](#p4-andi) [R8](#r8), [R5](#r5), 15 |
| 305 | `[0, 8, 8, -12]` | [ADDI](#p4-addi) [R8](#r8), [R8](#r8), -12 |
| 306 | `[18, 8, 8, 0]` | [SEQZ](#p4-seqz) [R8](#r8), [R8](#r8), 0 |
| 307 | `[10, 7, 7, 8]` | [OR](#p4-or) [R7](#r7), [R7](#r7), [R8](#r8) |
| 308 | `[2, 5, 5, 3]` | [SRLI](#p4-srli) [R5](#r5), [R5](#r5), 3 |
| 309 | `[20, 5, 5, 6]` | [ADD](#p4-add) [R5](#r5), [R5](#r5), [R6](#r6) |
| 310 | `[0, 6, 0, 4286578688]` | [ADDI](#p4-addi) [R6](#r6), [R0](#r0), 4286578688 |
| 311 | `[20, 5, 5, 6]` | [ADD](#p4-add) [R5](#r5), [R5](#r5), [R6](#r6) |
| 312 | `[20, 5, 5, 7]` | [ADD](#p4-add) [R5](#r5), [R5](#r5), [R7](#r7) |
| 313 | `[10, 4, 5, 4]` | [OR](#p4-or) [R4](#r4), [R5](#r5), [R4](#r4) |
| 314 | `[5, 1]` | [JREG](#p4-jreg) [R1](#r1) |
| 315 | `[0, 6, 4, 0]` | [ADDI](#p4-addi) [R6](#r6), [R4](#r4), 0 |
| 316 | `[0, 8, 0, 8388608]` | [ADDI](#p4-addi) [R8](#r8), [R0](#r0), 8388608 |
| 317 | `[0, 8, 8, -2]` | [ADDI](#p4-addi) [R8](#r8), [R8](#r8), -2 |
| 318 | `[0, 5, 0, 2147483648]` | [ADDI](#p4-addi) [R5](#r5), [R0](#r0), 2147483648 |
| 319 | `[9, 5, 4, 5]` | [AND](#p4-and) [R5](#r5), [R4](#r4), [R5](#r5) |
| 320 | `[16, 12, 4, 1]` | [SLLI](#p4-slli) [R12](#r12), [R4](#r4), 1 |
| 321 | `[2, 4, 12, 24]` | [SRLI](#p4-srli) [R4](#r4), [R12](#r12), 24 |
| 322 | `[0, 7, 8, 1]` | [ADDI](#p4-addi) [R7](#r7), [R8](#r8), 1 |
| 323 | `[0, 13, 0, 255]` | [ADDI](#p4-addi) [R13](#r13), [R0](#r0), 255 |
| 324 | `[9, 7, 6, 7]` | [AND](#p4-and) [R7](#r7), [R6](#r6), [R7](#r7) |
| 325 | `[11, 9, 4, 13]` | [XOR](#p4-xor) [R9](#r9), [R4](#r4), [R13](#r13) |
| 326 | `[3, 9, 1, 336]` | [BR](#p4-br) [R9](#r9), 1, 336 |
| 327 | `[16, 4, 6, 29]` | [SLLI](#p4-slli) [R4](#r4), [R6](#r6), 29 |
| 328 | `[2, 6, 6, 3]` | [SRLI](#p4-srli) [R6](#r6), [R6](#r6), 3 |
| 329 | `[19, 7, 7, 0]` | [SNEZ](#p4-snez) [R7](#r7), [R7](#r7), 0 |
| 330 | `[16, 7, 7, 19]` | [SLLI](#p4-slli) [R7](#r7), [R7](#r7), 19 |
| 331 | `[10, 5, 6, 5]` | [OR](#p4-or) [R5](#r5), [R6](#r6), [R5](#r5) |
| 332 | `[0, 6, 0, 2146435072]` | [ADDI](#p4-addi) [R6](#r6), [R0](#r0), 2146435072 |
| 333 | `[10, 5, 5, 6]` | [OR](#p4-or) [R5](#r5), [R5](#r5), [R6](#r6) |
| 334 | `[10, 5, 5, 7]` | [OR](#p4-or) [R5](#r5), [R5](#r5), [R7](#r7) |
| 335 | `[5, 1]` | [JREG](#p4-jreg) [R1](#r1) |
| 336 | `[3, 12, 0, 352]` | [BR](#p4-br) [R12](#r12), 0, 352 |
| 337 | `[3, 4, 1, 345]` | [BR](#p4-br) [R4](#r4), 1, 345 |
| 338 | `[0, 4, 0, 1]` | [ADDI](#p4-addi) [R4](#r4), [R0](#r0), 1 |
| 339 | `[16, 6, 7, 9]` | [SLLI](#p4-slli) [R6](#r6), [R7](#r7), 9 |
| 340 | `[16, 7, 7, 1]` | [SLLI](#p4-slli) [R7](#r7), [R7](#r7), 1 |
| 341 | `[0, 4, 4, -1]` | [ADDI](#p4-addi) [R4](#r4), [R4](#r4), -1 |
| 342 | `[2, 9, 6, 31]` | [SRLI](#p4-srli) [R9](#r9), [R6](#r6), 31 |
| 343 | `[3, 9, 0, 339]` | [BR](#p4-br) [R9](#r9), 0, 339 |
| 344 | `[9, 7, 7, 8]` | [AND](#p4-and) [R7](#r7), [R7](#r7), [R8](#r8) |
| 345 | `[0, 4, 4, 896]` | [ADDI](#p4-addi) [R4](#r4), [R4](#r4), 896 |
| 346 | `[16, 6, 4, 20]` | [SLLI](#p4-slli) [R6](#r6), [R4](#r4), 20 |
| 347 | `[16, 4, 7, 29]` | [SLLI](#p4-slli) [R4](#r4), [R7](#r7), 29 |
| 348 | `[2, 7, 7, 3]` | [SRLI](#p4-srli) [R7](#r7), [R7](#r7), 3 |
| 349 | `[10, 6, 6, 7]` | [OR](#p4-or) [R6](#r6), [R6](#r6), [R7](#r7) |
| 350 | `[10, 5, 6, 5]` | [OR](#p4-or) [R5](#r5), [R6](#r6), [R5](#r5) |
| 351 | `[5, 1]` | [JREG](#p4-jreg) [R1](#r1) |
| 352 | `[0, 4, 0, 0]` | [ADDI](#p4-addi) [R4](#r4), [R0](#r0), 0 |
| 353 | `[5, 1]` | [JREG](#p4-jreg) [R1](#r1) |
| 354 | `[0, 8, 5, 0]` | [ADDI](#p4-addi) [R8](#r8), [R5](#r5), 0 |
| 355 | `[0, 14, 0, 2147483648]` | [ADDI](#p4-addi) [R14](#r14), [R0](#r0), 2147483648 |
| 356 | `[0, 14, 14, -1]` | [ADDI](#p4-addi) [R14](#r14), [R14](#r14), -1 |
| 357 | `[9, 5, 5, 14]` | [AND](#p4-and) [R5](#r5), [R5](#r5), [R14](#r14) |
| 358 | `[9, 13, 7, 14]` | [AND](#p4-and) [R13](#r13), [R7](#r7), [R14](#r14) |
| 359 | `[0, 12, 4, 0]` | [ADDI](#p4-addi) [R12](#r12), [R4](#r4), 0 |
| 360 | `[11, 9, 5, 13]` | [XOR](#p4-xor) [R9](#r9), [R5](#r5), [R13](#r13) |
| 361 | `[3, 9, 0, 364]` | [BR](#p4-br) [R9](#r9), 0, 364 |
| 362 | `[17, 13, 5, 13]` | [SLTU](#p4-sltu) [R13](#r13), [R5](#r5), [R13](#r13) |
| 363 | `[4, 0, 365]` | [LINK](#p4-link) [R0](#r0), 365 |
| 364 | `[17, 13, 12, 6]` | [SLTU](#p4-sltu) [R13](#r13), [R12](#r12), [R6](#r6) |
| 365 | `[0, 16, 12, 0]` | [ADDI](#p4-addi) [R16](#r16), [R12](#r12), 0 |
| 366 | `[0, 15, 8, 0]` | [ADDI](#p4-addi) [R15](#r15), [R8](#r8), 0 |
| 367 | `[0, 4, 6, 0]` | [ADDI](#p4-addi) [R4](#r4), [R6](#r6), 0 |
| 368 | `[0, 5, 7, 0]` | [ADDI](#p4-addi) [R5](#r5), [R7](#r7), 0 |
| 369 | `[3, 13, 1, 374]` | [BR](#p4-br) [R13](#r13), 1, 374 |
| 370 | `[0, 16, 6, 0]` | [ADDI](#p4-addi) [R16](#r16), [R6](#r6), 0 |
| 371 | `[0, 15, 7, 0]` | [ADDI](#p4-addi) [R15](#r15), [R7](#r7), 0 |
| 372 | `[0, 4, 12, 0]` | [ADDI](#p4-addi) [R4](#r4), [R12](#r12), 0 |
| 373 | `[0, 5, 8, 0]` | [ADDI](#p4-addi) [R5](#r5), [R8](#r8), 0 |
| 374 | `[9, 18, 5, 14]` | [AND](#p4-and) [R18](#r18), [R5](#r5), [R14](#r14) |
| 375 | `[2, 13, 18, 20]` | [SRLI](#p4-srli) [R13](#r13), [R18](#r18), 20 |
| 376 | `[0, 19, 0, 2047]` | [ADDI](#p4-addi) [R19](#r19), [R0](#r0), 2047 |
| 377 | `[9, 17, 15, 14]` | [AND](#p4-and) [R17](#r17), [R15](#r15), [R14](#r14) |
| 378 | `[17, 9, 13, 19]` | [SLTU](#p4-sltu) [R9](#r9), [R13](#r13), [R19](#r19) |
| 379 | `[3, 9, 1, 398]` | [BR](#p4-br) [R9](#r9), 1, 398 |
| 380 | `[0, 6, 0, 2146435072]` | [ADDI](#p4-addi) [R6](#r6), [R0](#r0), 2146435072 |
| 381 | `[11, 12, 18, 6]` | [XOR](#p4-xor) [R12](#r12), [R18](#r18), [R6](#r6) |
| 382 | `[10, 12, 4, 12]` | [OR](#p4-or) [R12](#r12), [R4](#r4), [R12](#r12) |
| 383 | `[3, 12, 1, 435]` | [BR](#p4-br) [R12](#r12), 1, 435 |
| 384 | `[11, 6, 17, 6]` | [XOR](#p4-xor) [R6](#r6), [R17](#r17), [R6](#r6) |
| 385 | `[10, 6, 16, 6]` | [OR](#p4-or) [R6](#r6), [R16](#r16), [R6](#r6) |
| 386 | `[19, 6, 6, 0]` | [SNEZ](#p4-snez) [R6](#r6), [R6](#r6), 0 |
| 387 | `[11, 7, 7, 8]` | [XOR](#p4-xor) [R7](#r7), [R7](#r7), [R8](#r8) |
| 388 | `[12, 10, 7, 2147483648]` | [XORI](#p4-xori) [R10](#r10), [R7](#r7), 2147483648 |
| 389 | `[0, 9, 0, 2147483648]` | [ADDI](#p4-addi) [R9](#r9), [R0](#r0), 2147483648 |
| 390 | `[17, 7, 10, 9]` | [SLTU](#p4-sltu) [R7](#r7), [R10](#r10), [R9](#r9) |
| 391 | `[12, 7, 7, 1]` | [XORI](#p4-xori) [R7](#r7), [R7](#r7), 1 |
| 392 | `[10, 6, 7, 6]` | [OR](#p4-or) [R6](#r6), [R7](#r7), [R6](#r6) |
| 393 | `[3, 6, 1, 395]` | [BR](#p4-br) [R6](#r6), 1, 395 |
| 394 | `[0, 5, 0, 2146959360]` | [ADDI](#p4-addi) [R5](#r5), [R0](#r0), 2146959360 |
| 395 | `[8, 6, 0, 6]` | [SUB](#p4-sub) [R6](#r6), [R0](#r0), [R6](#r6) |
| 396 | `[9, 4, 6, 4]` | [AND](#p4-and) [R4](#r4), [R6](#r6), [R4](#r4) |
| 397 | `[5, 1]` | [JREG](#p4-jreg) [R1](#r1) |
| 398 | `[10, 19, 16, 17]` | [OR](#p4-or) [R19](#r19), [R16](#r16), [R17](#r17) |
| 399 | `[3, 19, 0, 438]` | [BR](#p4-br) [R19](#r19), 0, 438 |
| 400 | `[0, 6, 0, -1]` | [ADDI](#p4-addi) [R6](#r6), [R0](#r0), -1 |
| 401 | `[0, 6, 6, 1]` | [ADDI](#p4-addi) [R6](#r6), [R6](#r6), 1 |
| 402 | `[18, 12, 6, 0]` | [SEQZ](#p4-seqz) [R12](#r12), [R6](#r6), 0 |
| 403 | `[20, 12, 12, 14]` | [ADD](#p4-add) [R12](#r12), [R12](#r12), [R14](#r14) |
| 404 | `[19, 14, 13, 0]` | [SNEZ](#p4-snez) [R14](#r14), [R13](#r13), 0 |
| 405 | `[2, 20, 17, 20]` | [SRLI](#p4-srli) [R20](#r20), [R17](#r17), 20 |
| 406 | `[19, 6, 20, 0]` | [SNEZ](#p4-snez) [R6](#r6), [R20](#r20), 0 |
| 407 | `[0, 17, 0, 1048576]` | [ADDI](#p4-addi) [R17](#r17), [R0](#r0), 1048576 |
| 408 | `[0, 17, 17, -1]` | [ADDI](#p4-addi) [R17](#r17), [R17](#r17), -1 |
| 409 | `[9, 18, 5, 17]` | [AND](#p4-and) [R18](#r18), [R5](#r5), [R17](#r17) |
| 410 | `[9, 15, 15, 17]` | [AND](#p4-and) [R15](#r15), [R15](#r15), [R17](#r17) |
| 411 | `[16, 6, 6, 20]` | [SLLI](#p4-slli) [R6](#r6), [R6](#r6), 20 |
| 412 | `[10, 19, 6, 15]` | [OR](#p4-or) [R19](#r19), [R6](#r6), [R15](#r15) |
| 413 | `[18, 6, 13, 0]` | [SEQZ](#p4-seqz) [R6](#r6), [R13](#r13), 0 |
| 414 | `[20, 6, 13, 6]` | [ADD](#p4-add) [R6](#r6), [R13](#r13), [R6](#r6) |
| 415 | `[18, 15, 20, 0]` | [SEQZ](#p4-seqz) [R15](#r15), [R20](#r20), 0 |
| 416 | `[20, 20, 20, 15]` | [ADD](#p4-add) [R20](#r20), [R20](#r20), [R15](#r15) |
| 417 | `[16, 18, 18, 3]` | [SLLI](#p4-slli) [R18](#r18), [R18](#r18), 3 |
| 418 | `[16, 14, 14, 23]` | [SLLI](#p4-slli) [R14](#r14), [R14](#r14), 23 |
| 419 | `[10, 14, 14, 18]` | [OR](#p4-or) [R14](#r14), [R14](#r14), [R18](#r18) |
| 420 | `[2, 15, 4, 29]` | [SRLI](#p4-srli) [R15](#r15), [R4](#r4), 29 |
| 421 | `[16, 17, 19, 3]` | [SLLI](#p4-slli) [R17](#r17), [R19](#r19), 3 |
| 422 | `[2, 18, 16, 29]` | [SRLI](#p4-srli) [R18](#r18), [R16](#r16), 29 |
| 423 | `[10, 18, 17, 18]` | [OR](#p4-or) [R18](#r18), [R17](#r17), [R18](#r18) |
| 424 | `[16, 17, 16, 3]` | [SLLI](#p4-slli) [R17](#r17), [R16](#r16), 3 |
| 425 | `[11, 9, 6, 20]` | [XOR](#p4-xor) [R9](#r9), [R6](#r6), [R20](#r20) |
| 426 | `[3, 9, 0, 494]` | [BR](#p4-br) [R9](#r9), 0, 494 |
| 427 | `[8, 20, 6, 20]` | [SUB](#p4-sub) [R20](#r20), [R6](#r6), [R20](#r20) |
| 428 | `[0, 21, 0, 64]` | [ADDI](#p4-addi) [R21](#r21), [R0](#r0), 64 |
| 429 | `[17, 9, 20, 21]` | [SLTU](#p4-sltu) [R9](#r9), [R20](#r20), [R21](#r21) |
| 430 | `[3, 9, 1, 443]` | [BR](#p4-br) [R9](#r9), 1, 443 |
| 431 | `[0, 18, 0, 0]` | [ADDI](#p4-addi) [R18](#r18), [R0](#r0), 0 |
| 432 | `[10, 16, 16, 19]` | [OR](#p4-or) [R16](#r16), [R16](#r16), [R19](#r19) |
| 433 | `[19, 17, 16, 0]` | [SNEZ](#p4-snez) [R17](#r17), [R16](#r16), 0 |
| 434 | `[4, 0, 494]` | [LINK](#p4-link) [R0](#r0), 494 |
| 435 | `[0, 4, 0, 0]` | [ADDI](#p4-addi) [R4](#r4), [R0](#r0), 0 |
| 436 | `[0, 5, 0, 2146959360]` | [ADDI](#p4-addi) [R5](#r5), [R0](#r0), 2146959360 |
| 437 | `[5, 1]` | [JREG](#p4-jreg) [R1](#r1) |
| 438 | `[10, 13, 4, 18]` | [OR](#p4-or) [R13](#r13), [R4](#r4), [R18](#r18) |
| 439 | `[3, 13, 1, 563]` | [BR](#p4-br) [R13](#r13), 1, 563 |
| 440 | `[9, 4, 6, 12]` | [AND](#p4-and) [R4](#r4), [R6](#r6), [R12](#r12) |
| 441 | `[9, 5, 7, 8]` | [AND](#p4-and) [R5](#r5), [R7](#r7), [R8](#r8) |
| 442 | `[5, 1]` | [JREG](#p4-jreg) [R1](#r1) |
| 443 | `[0, 2, 2, -16]` | [ADDI](#p4-addi) [R2](#r2), [R2](#r2), -16 |
| 444 | `[7, 3, 2, 12]` | [SW](#p4-sw) [R3](#r3), [R2](#r2), 12 |
| 445 | `[7, 22, 2, 8]` | [SW](#p4-sw) [R22](#r22), [R2](#r2), 8 |
| 446 | `[7, 23, 2, 4]` | [SW](#p4-sw) [R23](#r23), [R2](#r2), 4 |
| 447 | `[7, 24, 2, 0]` | [SW](#p4-sw) [R24](#r24), [R2](#r2), 0 |
| 448 | `[0, 21, 20, -32]` | [ADDI](#p4-addi) [R21](#r21), [R20](#r20), -32 |
| 449 | `[15, 16, 18, 20]` | [SRL](#p4-srl) [R16](#r16), [R18](#r18), [R20](#r20) |
| 450 | `[2, 9, 21, 31]` | [SRLI](#p4-srli) [R9](#r9), [R21](#r21), 31 |
| 451 | `[3, 9, 1, 454]` | [BR](#p4-br) [R9](#r9), 1, 454 |
| 452 | `[0, 19, 16, 0]` | [ADDI](#p4-addi) [R19](#r19), [R16](#r16), 0 |
| 453 | `[4, 0, 459]` | [LINK](#p4-link) [R0](#r0), 459 |
| 454 | `[15, 19, 17, 20]` | [SRL](#p4-srl) [R19](#r19), [R17](#r17), [R20](#r20) |
| 455 | `[12, 3, 20, -1]` | [XORI](#p4-xori) [R3](#r3), [R20](#r20), -1 |
| 456 | `[16, 22, 18, 1]` | [SLLI](#p4-slli) [R22](#r22), [R18](#r18), 1 |
| 457 | `[14, 3, 22, 3]` | [SLL](#p4-sll) [R3](#r3), [R22](#r22), [R3](#r3) |
| 458 | `[10, 19, 19, 3]` | [OR](#p4-or) [R19](#r19), [R19](#r19), [R3](#r3) |
| 459 | `[2, 9, 21, 31]` | [SRLI](#p4-srli) [R9](#r9), [R21](#r21), 31 |
| 460 | `[8, 9, 0, 9]` | [SUB](#p4-sub) [R9](#r9), [R0](#r0), [R9](#r9) |
| 461 | `[16, 9, 9, 1]` | [SLLI](#p4-slli) [R9](#r9), [R9](#r9), 1 |
| 462 | `[2, 21, 21, 31]` | [SRLI](#p4-srli) [R21](#r21), [R21](#r21), 31 |
| 463 | `[10, 21, 21, 9]` | [OR](#p4-or) [R21](#r21), [R21](#r21), [R9](#r9) |
| 464 | `[8, 23, 0, 20]` | [SUB](#p4-sub) [R23](#r23), [R0](#r0), [R20](#r20) |
| 465 | `[0, 3, 0, 32]` | [ADDI](#p4-addi) [R3](#r3), [R0](#r0), 32 |
| 466 | `[8, 3, 3, 20]` | [SUB](#p4-sub) [R3](#r3), [R3](#r3), [R20](#r20) |
| 467 | `[14, 22, 17, 23]` | [SLL](#p4-sll) [R22](#r22), [R17](#r17), [R23](#r23) |
| 468 | `[2, 9, 3, 31]` | [SRLI](#p4-srli) [R9](#r9), [R3](#r3), 31 |
| 469 | `[3, 9, 1, 472]` | [BR](#p4-br) [R9](#r9), 1, 472 |
| 470 | `[0, 17, 22, 0]` | [ADDI](#p4-addi) [R17](#r17), [R22](#r22), 0 |
| 471 | `[4, 0, 479]` | [LINK](#p4-link) [R0](#r0), 479 |
| 472 | `[0, 24, 0, 64]` | [ADDI](#p4-addi) [R24](#r24), [R0](#r0), 64 |
| 473 | `[8, 20, 24, 20]` | [SUB](#p4-sub) [R20](#r20), [R24](#r24), [R20](#r20) |
| 474 | `[14, 18, 18, 23]` | [SLL](#p4-sll) [R18](#r18), [R18](#r18), [R23](#r23) |
| 475 | `[12, 20, 20, -1]` | [XORI](#p4-xori) [R20](#r20), [R20](#r20), -1 |
| 476 | `[2, 17, 17, 1]` | [SRLI](#p4-srli) [R17](#r17), [R17](#r17), 1 |
| 477 | `[15, 17, 17, 20]` | [SRL](#p4-srl) [R17](#r17), [R17](#r17), [R20](#r20) |
| 478 | `[10, 17, 18, 17]` | [OR](#p4-or) [R17](#r17), [R18](#r18), [R17](#r17) |
| 479 | `[9, 18, 21, 16]` | [AND](#p4-and) [R18](#r18), [R21](#r21), [R16](#r16) |
| 480 | `[2, 9, 3, 31]` | [SRLI](#p4-srli) [R9](#r9), [R3](#r3), 31 |
| 481 | `[8, 9, 0, 9]` | [SUB](#p4-sub) [R9](#r9), [R0](#r0), [R9](#r9) |
| 482 | `[16, 9, 9, 1]` | [SLLI](#p4-slli) [R9](#r9), [R9](#r9), 1 |
| 483 | `[2, 3, 3, 31]` | [SRLI](#p4-srli) [R3](#r3), [R3](#r3), 31 |
| 484 | `[10, 3, 3, 9]` | [OR](#p4-or) [R3](#r3), [R3](#r3), [R9](#r9) |
| 485 | `[9, 3, 3, 22]` | [AND](#p4-and) [R3](#r3), [R3](#r3), [R22](#r22) |
| 486 | `[10, 16, 3, 17]` | [OR](#p4-or) [R16](#r16), [R3](#r3), [R17](#r17) |
| 487 | `[19, 16, 16, 0]` | [SNEZ](#p4-snez) [R16](#r16), [R16](#r16), 0 |
| 488 | `[10, 17, 19, 16]` | [OR](#p4-or) [R17](#r17), [R19](#r19), [R16](#r16) |
| 489 | `[6, 3, 2, 12]` | [LW](#p4-lw) [R3](#r3), [R2](#r2), 12 |
| 490 | `[6, 22, 2, 8]` | [LW](#p4-lw) [R22](#r22), [R2](#r2), 8 |
| 491 | `[6, 23, 2, 4]` | [LW](#p4-lw) [R23](#r23), [R2](#r2), 4 |
| 492 | `[6, 24, 2, 0]` | [LW](#p4-lw) [R24](#r24), [R2](#r2), 0 |
| 493 | `[0, 2, 2, 16]` | [ADDI](#p4-addi) [R2](#r2), [R2](#r2), 16 |
| 494 | `[9, 5, 5, 12]` | [AND](#p4-and) [R5](#r5), [R5](#r5), [R12](#r12) |
| 495 | `[10, 12, 14, 15]` | [OR](#p4-or) [R12](#r12), [R14](#r14), [R15](#r15) |
| 496 | `[11, 7, 7, 8]` | [XOR](#p4-xor) [R7](#r7), [R7](#r7), [R8](#r8) |
| 497 | `[16, 4, 4, 3]` | [SLLI](#p4-slli) [R4](#r4), [R4](#r4), 3 |
| 498 | `[2, 9, 7, 31]` | [SRLI](#p4-srli) [R9](#r9), [R7](#r7), 31 |
| 499 | `[3, 9, 1, 521]` | [BR](#p4-br) [R9](#r9), 1, 521 |
| 500 | `[20, 4, 17, 4]` | [ADD](#p4-add) [R4](#r4), [R17](#r17), [R4](#r4) |
| 501 | `[17, 7, 4, 17]` | [SLTU](#p4-sltu) [R7](#r7), [R4](#r4), [R17](#r17) |
| 502 | `[20, 12, 18, 12]` | [ADD](#p4-add) [R12](#r12), [R18](#r18), [R12](#r12) |
| 503 | `[20, 7, 12, 7]` | [ADD](#p4-add) [R7](#r7), [R12](#r12), [R7](#r7) |
| 504 | `[2, 8, 7, 24]` | [SRLI](#p4-srli) [R8](#r8), [R7](#r7), 24 |
| 505 | `[3, 8, 0, 544]` | [BR](#p4-br) [R8](#r8), 0, 544 |
| 506 | `[2, 4, 4, 1]` | [SRLI](#p4-srli) [R4](#r4), [R4](#r4), 1 |
| 507 | `[16, 12, 7, 31]` | [SLLI](#p4-slli) [R12](#r12), [R7](#r7), 31 |
| 508 | `[2, 8, 7, 1]` | [SRLI](#p4-srli) [R8](#r8), [R7](#r7), 1 |
| 509 | `[1, 7, 17, 1]` | [ANDI](#p4-andi) [R7](#r7), [R17](#r17), 1 |
| 510 | `[10, 4, 4, 7]` | [OR](#p4-or) [R4](#r4), [R4](#r4), [R7](#r7) |
| 511 | `[10, 4, 4, 12]` | [OR](#p4-or) [R4](#r4), [R4](#r4), [R12](#r12) |
| 512 | `[0, 6, 6, 1]` | [ADDI](#p4-addi) [R6](#r6), [R6](#r6), 1 |
| 513 | `[0, 12, 0, 2047]` | [ADDI](#p4-addi) [R12](#r12), [R0](#r0), 2047 |
| 514 | `[0, 7, 8, 0]` | [ADDI](#p4-addi) [R7](#r7), [R8](#r8), 0 |
| 515 | `[17, 9, 6, 12]` | [SLTU](#p4-sltu) [R9](#r9), [R6](#r6), [R12](#r12) |
| 516 | `[3, 9, 1, 544]` | [BR](#p4-br) [R9](#r9), 1, 544 |
| 517 | `[0, 4, 0, 0]` | [ADDI](#p4-addi) [R4](#r4), [R0](#r0), 0 |
| 518 | `[0, 6, 0, 2146435072]` | [ADDI](#p4-addi) [R6](#r6), [R0](#r0), 2146435072 |
| 519 | `[10, 5, 5, 6]` | [OR](#p4-or) [R5](#r5), [R5](#r5), [R6](#r6) |
| 520 | `[5, 1]` | [JREG](#p4-jreg) [R1](#r1) |
| 521 | `[17, 7, 4, 17]` | [SLTU](#p4-sltu) [R7](#r7), [R4](#r4), [R17](#r17) |
| 522 | `[8, 8, 12, 18]` | [SUB](#p4-sub) [R8](#r8), [R12](#r12), [R18](#r18) |
| 523 | `[8, 7, 8, 7]` | [SUB](#p4-sub) [R7](#r7), [R8](#r8), [R7](#r7) |
| 524 | `[8, 4, 4, 17]` | [SUB](#p4-sub) [R4](#r4), [R4](#r4), [R17](#r17) |
| 525 | `[10, 8, 4, 7]` | [OR](#p4-or) [R8](#r8), [R4](#r4), [R7](#r7) |
| 526 | `[3, 8, 0, 564]` | [BR](#p4-br) [R8](#r8), 0, 564 |
| 527 | `[0, 8, 0, 2]` | [ADDI](#p4-addi) [R8](#r8), [R0](#r0), 2 |
| 528 | `[17, 9, 13, 8]` | [SLTU](#p4-sltu) [R9](#r9), [R13](#r13), [R8](#r8) |
| 529 | `[3, 9, 1, 544]` | [BR](#p4-br) [R9](#r9), 1, 544 |
| 530 | `[2, 8, 7, 23]` | [SRLI](#p4-srli) [R8](#r8), [R7](#r7), 23 |
| 531 | `[3, 8, 1, 544]` | [BR](#p4-br) [R8](#r8), 1, 544 |
| 532 | `[0, 12, 0, 2]` | [ADDI](#p4-addi) [R12](#r12), [R0](#r0), 2 |
| 533 | `[2, 8, 4, 31]` | [SRLI](#p4-srli) [R8](#r8), [R4](#r4), 31 |
| 534 | `[16, 13, 7, 1]` | [SLLI](#p4-slli) [R13](#r13), [R7](#r7), 1 |
| 535 | `[10, 8, 13, 8]` | [OR](#p4-or) [R8](#r8), [R13](#r13), [R8](#r8) |
| 536 | `[0, 6, 6, -1]` | [ADDI](#p4-addi) [R6](#r6), [R6](#r6), -1 |
| 537 | `[16, 4, 4, 1]` | [SLLI](#p4-slli) [R4](#r4), [R4](#r4), 1 |
| 538 | `[17, 9, 6, 12]` | [SLTU](#p4-sltu) [R9](#r9), [R6](#r6), [R12](#r12) |
| 539 | `[3, 9, 1, 513]` | [BR](#p4-br) [R9](#r9), 1, 513 |
| 540 | `[2, 13, 7, 22]` | [SRLI](#p4-srli) [R13](#r13), [R7](#r7), 22 |
| 541 | `[0, 7, 8, 0]` | [ADDI](#p4-addi) [R7](#r7), [R8](#r8), 0 |
| 542 | `[3, 13, 0, 533]` | [BR](#p4-br) [R13](#r13), 0, 533 |
| 543 | `[4, 0, 513]` | [LINK](#p4-link) [R0](#r0), 513 |
| 544 | `[0, 6, 6, -1]` | [ADDI](#p4-addi) [R6](#r6), [R6](#r6), -1 |
| 545 | `[16, 6, 6, 20]` | [SLLI](#p4-slli) [R6](#r6), [R6](#r6), 20 |
| 546 | `[1, 12, 4, 7]` | [ANDI](#p4-andi) [R12](#r12), [R4](#r4), 7 |
| 547 | `[0, 8, 0, 1]` | [ADDI](#p4-addi) [R8](#r8), [R0](#r0), 1 |
| 548 | `[0, 13, 0, 4]` | [ADDI](#p4-addi) [R13](#r13), [R0](#r0), 4 |
| 549 | `[2, 4, 4, 3]` | [SRLI](#p4-srli) [R4](#r4), [R4](#r4), 3 |
| 550 | `[17, 9, 13, 12]` | [SLTU](#p4-sltu) [R9](#r9), [R13](#r13), [R12](#r12) |
| 551 | `[3, 9, 1, 555]` | [BR](#p4-br) [R9](#r9), 1, 555 |
| 552 | `[0, 12, 12, -4]` | [ADDI](#p4-addi) [R12](#r12), [R12](#r12), -4 |
| 553 | `[18, 8, 12, 0]` | [SEQZ](#p4-seqz) [R8](#r8), [R12](#r12), 0 |
| 554 | `[9, 8, 4, 8]` | [AND](#p4-and) [R8](#r8), [R4](#r4), [R8](#r8) |
| 555 | `[16, 12, 7, 29]` | [SLLI](#p4-slli) [R12](#r12), [R7](#r7), 29 |
| 556 | `[10, 12, 4, 12]` | [OR](#p4-or) [R12](#r12), [R4](#r4), [R12](#r12) |
| 557 | `[2, 7, 7, 3]` | [SRLI](#p4-srli) [R7](#r7), [R7](#r7), 3 |
| 558 | `[20, 6, 6, 7]` | [ADD](#p4-add) [R6](#r6), [R6](#r6), [R7](#r7) |
| 559 | `[20, 4, 12, 8]` | [ADD](#p4-add) [R4](#r4), [R12](#r12), [R8](#r8) |
| 560 | `[17, 7, 4, 12]` | [SLTU](#p4-sltu) [R7](#r7), [R4](#r4), [R12](#r12) |
| 561 | `[20, 6, 6, 7]` | [ADD](#p4-add) [R6](#r6), [R6](#r6), [R7](#r7) |
| 562 | `[10, 5, 6, 5]` | [OR](#p4-or) [R5](#r5), [R6](#r6), [R5](#r5) |
| 563 | `[5, 1]` | [JREG](#p4-jreg) [R1](#r1) |
| 564 | `[0, 4, 0, 0]` | [ADDI](#p4-addi) [R4](#r4), [R0](#r0), 0 |
| 565 | `[0, 5, 0, 0]` | [ADDI](#p4-addi) [R5](#r5), [R0](#r0), 0 |
| 566 | `[5, 1]` | [JREG](#p4-jreg) [R1](#r1) |
| 567 | `[0, 6, 4, 0]` | [ADDI](#p4-addi) [R6](#r6), [R4](#r4), 0 |
| 568 | `[0, 4, 0, 0]` | [ADDI](#p4-addi) [R4](#r4), [R0](#r0), 0 |
| 569 | `[2, 9, 5, 31]` | [SRLI](#p4-srli) [R9](#r9), [R5](#r5), 31 |
| 570 | `[3, 9, 1, 595]` | [BR](#p4-br) [R9](#r9), 1, 595 |
| 571 | `[16, 7, 5, 1]` | [SLLI](#p4-slli) [R7](#r7), [R5](#r5), 1 |
| 572 | `[2, 7, 7, 21]` | [SRLI](#p4-srli) [R7](#r7), [R7](#r7), 21 |
| 573 | `[0, 8, 0, 1023]` | [ADDI](#p4-addi) [R8](#r8), [R0](#r0), 1023 |
| 574 | `[17, 9, 7, 8]` | [SLTU](#p4-sltu) [R9](#r9), [R7](#r7), [R8](#r8) |
| 575 | `[3, 9, 1, 595]` | [BR](#p4-br) [R9](#r9), 1, 595 |
| 576 | `[0, 8, 0, 1054]` | [ADDI](#p4-addi) [R8](#r8), [R0](#r0), 1054 |
| 577 | `[0, 4, 0, -1]` | [ADDI](#p4-addi) [R4](#r4), [R0](#r0), -1 |
| 578 | `[17, 9, 8, 7]` | [SLTU](#p4-sltu) [R9](#r9), [R8](#r8), [R7](#r7) |
| 579 | `[3, 9, 1, 595]` | [BR](#p4-br) [R9](#r9), 1, 595 |
| 580 | `[0, 4, 0, 1048576]` | [ADDI](#p4-addi) [R4](#r4), [R0](#r0), 1048576 |
| 581 | `[0, 8, 4, -1]` | [ADDI](#p4-addi) [R8](#r8), [R4](#r4), -1 |
| 582 | `[9, 5, 5, 8]` | [AND](#p4-and) [R5](#r5), [R5](#r5), [R8](#r8) |
| 583 | `[19, 4, 6, 0]` | [SNEZ](#p4-snez) [R4](#r4), [R6](#r6), 0 |
| 584 | `[20, 5, 5, 4]` | [ADD](#p4-add) [R5](#r5), [R5](#r5), [R4](#r4) |
| 585 | `[0, 4, 6, -1]` | [ADDI](#p4-addi) [R4](#r4), [R6](#r6), -1 |
| 586 | `[0, 4, 4, 1]` | [ADDI](#p4-addi) [R4](#r4), [R4](#r4), 1 |
| 587 | `[18, 6, 4, 0]` | [SEQZ](#p4-seqz) [R6](#r6), [R4](#r4), 0 |
| 588 | `[20, 8, 6, 8]` | [ADD](#p4-add) [R8](#r8), [R6](#r6), [R8](#r8) |
| 589 | `[0, 6, 0, 1043]` | [ADDI](#p4-addi) [R6](#r6), [R0](#r0), 1043 |
| 590 | `[8, 6, 6, 7]` | [SUB](#p4-sub) [R6](#r6), [R6](#r6), [R7](#r7) |
| 591 | `[20, 5, 5, 8]` | [ADD](#p4-add) [R5](#r5), [R5](#r5), [R8](#r8) |
| 592 | `[2, 9, 6, 31]` | [SRLI](#p4-srli) [R9](#r9), [R6](#r6), 31 |
| 593 | `[3, 9, 1, 596]` | [BR](#p4-br) [R9](#r9), 1, 596 |
| 594 | `[15, 4, 5, 6]` | [SRL](#p4-srl) [R4](#r4), [R5](#r5), [R6](#r6) |
| 595 | `[5, 1]` | [JREG](#p4-jreg) [R1](#r1) |
| 596 | `[0, 6, 0, 1075]` | [ADDI](#p4-addi) [R6](#r6), [R0](#r0), 1075 |
| 597 | `[8, 6, 6, 7]` | [SUB](#p4-sub) [R6](#r6), [R6](#r6), [R7](#r7) |
| 598 | `[12, 7, 6, -1]` | [XORI](#p4-xori) [R7](#r7), [R6](#r6), -1 |
| 599 | `[16, 5, 5, 1]` | [SLLI](#p4-slli) [R5](#r5), [R5](#r5), 1 |
| 600 | `[14, 5, 5, 7]` | [SLL](#p4-sll) [R5](#r5), [R5](#r5), [R7](#r7) |
| 601 | `[15, 4, 4, 6]` | [SRL](#p4-srl) [R4](#r4), [R4](#r4), [R6](#r6) |
| 602 | `[10, 4, 4, 5]` | [OR](#p4-or) [R4](#r4), [R4](#r4), [R5](#r5) |
| 603 | `[5, 1]` | [JREG](#p4-jreg) [R1](#r1) |

</details>
