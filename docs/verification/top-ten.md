# Ten of the best simulated processors

Of 168 machines, 68 passed all three tasks in the [Boolean suite](../../suite.json). Sixteen tied for first place with eight executed instruction words across the three programs. The table shows ten of those joint winners. To make the selection reproducible, ties are displayed by increasing word width, register count, then numeric operation signature. These display keys carry no performance weight.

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
