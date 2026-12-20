# Ten of the best simulated processors

Of 168 machines, 68 passed all three tasks in the [Boolean suite](../../suite.json). Sixteen tied for first place with eight executed instruction words across the three programs. The table shows ten of those joint winners. To make the selection reproducible, ties are displayed by increasing word width, register count, then numeric operation signature. These display keys carry no performance weight.

Here *word bits* is the width of a data value. A *writable register* holds one such value. The instruction set (ISA) lists the available operations in order of their numeric codes (opcodes). The three task columns count executed instructions, including the final STOP. [Guide to reading processor reports](numeric-qualifiers.md#how-to-read-this-report)

| Processor ID | Word bits | Writable registers | ISA in opcode order (0, 1, 2) | Intersection | Union | Exclusive difference | Total |
|---|---:|---|---|---:|---:|---:|---:|
| `w8-r1-6.8` | 8 | R0 | STOP, XOR, AND | 2 | 4 | 2 | 8 |
| `w8-r1-6.14` | 8 | R0 | STOP, XOR, OR | 4 | 2 | 2 | 8 |
| `w8-r2-6.8` | 8 | R0, R1 | STOP, XOR, AND | 2 | 4 | 2 | 8 |
| `w8-r2-6.14` | 8 | R0, R1 | STOP, XOR, OR | 4 | 2 | 2 | 8 |
| `w16-r1-6.8` | 16 | R0 | STOP, XOR, AND | 2 | 4 | 2 | 8 |
| `w16-r1-6.14` | 16 | R0 | STOP, XOR, OR | 4 | 2 | 2 | 8 |
| `w16-r2-6.8` | 16 | R0, R1 | STOP, XOR, AND | 2 | 4 | 2 | 8 |
| `w16-r2-6.14` | 16 | R0, R1 | STOP, XOR, OR | 4 | 2 | 2 | 8 |
| `w32-r1-6.8` | 32 | R0 | STOP, XOR, AND | 2 | 4 | 2 | 8 |
| `w32-r1-6.14` | 32 | R0 | STOP, XOR, OR | 4 | 2 | 2 | 8 |

Both 32-bit variants with two registers and all four 64-bit variants earned the same score. Each task processes one pair of words at the candidate's native width. Equal instruction counts across widths therefore describe the program length for a native-word task. Comparing throughput would require a fixed application workload and a timing model.

## How to read the machines

Every register holds one word of the listed width and starts at zero. The two input words A and B are read-only ports. Each data instruction reads two sources and writes one chosen register. Sources can be either input, any register, a zero word or an all-ones word. Programs execute in order. There is no accumulator, data memory, conditional branch, peripheral interface or interrupt mechanism in this model.

| Opcode | Operation | Effect | Example with A = 0xA5 and B = 0x3C |
|---:|---|---|---|
| 0 | STOP | End the program and return the selected left source. The destination and right source are unused. | STOP with A selected returns 0xA5. |
| 1 | OP_06 (XOR) | Set each result bit when exactly one of the corresponding source bits is one. | 0x99 |
| 2 | OP_08 (AND), in IDs ending in 6.8 | Set each result bit when both source bits are one. | 0x24 |
| 2 | OP_14 (OR), in IDs ending in 6.14 | Set each result bit when either or both source bits are one. | 0xBD |

## Why two different instruction sets tied

The XOR + AND machines perform intersection and exclusive difference directly. Each takes one data instruction and one STOP. For union the synthesizer found this four-instruction program for the one-register, 8-bit machine. The register values use the example inputs above.

| Step | Instruction | Result |
|---:|---|---|
| 1 | R0 ← A XOR B | 0x99 |
| 2 | R0 ← A AND R0 | 0x81 (bits present only in A) |
| 3 | R0 ← B XOR R0 | 0xBD (all bits present in A or B) |
| 4 | STOP R0 | Return 0xBD. |

The XOR + OR machines reverse the tradeoff. Union takes two words including STOP, while intersection takes four. A second register gave neither family a shorter program on this suite. More frequent unions or intersections in an application could favor one family.

## One program on each machine: detect newly active inputs

Suppose a peripheral reports one on/off signal per bit. A is its previous reading and B is its current reading. Return a mask containing only signals that changed from 0 to 1. For A = 0xA5 and B = 0x3C, the result is 0x18: bits 3 and 4 became active (bit 0 is the least significant bit). Each output bit depends only on the matching input bits. Integer addition would also need a carry from a neighboring bit, which these machines cannot express.

Read each row from left to right. Every cell is one instruction. The mnemonic and register names describe the emulator's instruction tuples.

| Processor | First instruction | Second instruction | Return |
|---|---|---|---|
| `w8-r1-6.8` | `R0 ← A XOR B` | `R0 ← R0 AND B` | `STOP R0` |
| `w8-r1-6.14` | `R0 ← A OR B` | `R0 ← R0 XOR A` | `STOP R0` |
| `w8-r2-6.8` | `R0 ← A XOR B` | `R0 ← R0 AND B` | `STOP R0` |
| `w8-r2-6.14` | `R0 ← A OR B` | `R0 ← R0 XOR A` | `STOP R0` |
| `w16-r1-6.8` | `R0 ← A XOR B` | `R0 ← R0 AND B` | `STOP R0` |
| `w16-r1-6.14` | `R0 ← A OR B` | `R0 ← R0 XOR A` | `STOP R0` |
| `w16-r2-6.8` | `R0 ← A XOR B` | `R0 ← R0 AND B` | `STOP R0` |
| `w16-r2-6.14` | `R0 ← A OR B` | `R0 ← R0 XOR A` | `STOP R0` |
| `w32-r1-6.8` | `R0 ← A XOR B` | `R0 ← R0 AND B` | `STOP R0` |
| `w32-r1-6.14` | `R0 ← A OR B` | `R0 ← R0 XOR A` | `STOP R0` |

On the AND machines, XOR finds all changed bits (0x99) and AND with B keeps the ones currently active (0x18). On the OR machines, OR collects everything active in either reading (0xBD) and XOR with A removes everything previously active (0x18). Both implementations use one register and execute three words including STOP.

The exact emulator programs, in the same order as the instructions above, are:

```text
XOR + AND machines   [[1,0,0,1], [2,0,4,1], [0,0,4,0]]
XOR + OR machines    [[2,0,0,1], [1,0,4,0], [0,0,4,0]]
```

Verification covered all 65,536 pairs of byte-valued readings on each of the ten models, plus the worked example and 100 seeded native-width input pairs per model. Every return value matched the reference expression `B & ~A`.

## Scope and reproduction

The screening rule first maximizes tasks solved, then minimizes total executed words, counting STOP once per program. The suite gives equal weight to intersection, union and exclusive difference and permits five data instructions per task. Follow the [three-stage run](../../README.md#three-stages) with the [parameter grid](../../parameters.json) to reproduce the results at model revision `caa004e`. The counts describe simulated programs. General-purpose capability, transistor cost, energy and elapsed hardware time remain untested.

## Running a C program with a peripheral

The ten Boolean candidates cannot implement general word multiplication. For example, computing the square of 2 or 3 requires different output at bit 2 (4 versus 9), even though bit 2 of both inputs is zero. Every available data operation processes each bit position independently. These machines also lack branches and I/O transactions.

Control32 is a separate, hand-designed experimental candidate. Its [C program](../../examples/power.c) reads a base and exponent from a simulated peripheral and writes back their power modulo 2^32. The loop visits the exponent from low bit to high bit. The conditional multiplies the result by the current base when that bit is set, then the loop squares the base for the next bit. For 3 raised to 5 (binary 101), it selects 3 and 81 and writes 243.

### Compilation and execution

Run either command from the project root with Python 3.11+ and clang-19 on PATH. Each compiles the C source and prints the entire candidate program, instruction count and I/O trace.

```sh
python3 control32.py 3 5 --io mmio --listing
python3 control32.py 3 5 --io ports --listing
```

Clang generates freestanding RV32IM assembly as an intermediate step. The [translator and emulator](../../control32.py) use Clang's register allocation and lower the supported assembly to Control32 logical instructions. Unknown operations fail compilation. The implementation covers this workload and compatible compiler output. It has no binary encoding, C standard library, interrupt controller or claim of full C target support.

Both variants have eight writable 32-bit registers, a zero register, a separate program counter, a 256-byte stack RAM and separate program storage. ADDI adds an immediate, ANDI masks bits, SRLI shifts right and MUL returns the low 32 product bits. BR tests a register for zero or nonzero, LINK jumps and optionally saves the return address, and JREG jumps to the address held in a register. LW and SW transfer an aligned word. The port variant adds IN and OUT, which transfer a word using a port number held in a register.

In both compilations, these actual instructions select the factor and perform the multiplication. Register 4 holds the running result, 5 the exponent, 6 the current base and 7 the selected factor. BR's middle operand selects zero (0) or nonzero (1).

```text
 8  ANDI 8 5 1    # r8 = exponent & 1
 9  ADDI 7 6 0    # factor = base
10  BR   8 1 4    # if the bit is set, jump to the multiplication at 4
11  ADDI 7 0 1    # otherwise factor = 1
12  LINK 0 4      # jump to 4, discarding the link
```

At address 4, MUL multiplies the result by that factor. SRLI halves the exponent, another MUL squares the base, and BR exits when the exponent reaches zero. Execution otherwise reaches address 8 again.

### Comparing I/O

| Interface | Base, exponent, result | Device transfers | Program words | Executed instructions for 3 raised to 5 |
|---|---|---:|---:|---:|
| Memory-mapped registers | Byte addresses 0x1000, 0x1004, 0x1008 | LW, LW, SW | 28 | 40 |
| Dedicated ports | Port numbers 0, 1, 2 | IN, IN, OUT | 34 | 46 |

Both traces contain exactly two reads (3, 5) and one write (243). The six extra instructions in the port version come from the generated wrapper, including port numbers and argument moves. The arithmetic body is identical. The stack traffic is separate from device traffic. Counts are for Clang 19.1.7 and this calling convention. The device accepts every transfer immediately. These results measure logical instruction counts only.

**Next I/O comparison.** Keep the addressing choice independent of the readiness protocol. For both interfaces, compare polling a ready bit, a blocking transfer with request/acknowledge, and interrupt-driven completion. Use the same device latency trace, payload, CPU background task and arrival schedule, including bursts. Verify every accepted transfer completes exactly once and in order. Record useful background work, service latency, sustained throughput, waiting cycles, buffer occupancy and required controller state. Explore queued transfers for burst workloads. Electrical timing, energy and transistor costs require a physical model.

Run `python3 -m unittest -v test_control32` to compile both variants and check their ordered transactions and output against an independent modular-power oracle on 1,005 input pairs each.
