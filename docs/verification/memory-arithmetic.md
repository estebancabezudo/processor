# Where should a running sum live?

The [C workload](../../examples/accumulate.c) sums a repeatable sequence of unsigned 32-bit values. Only one machine can update RAM directly. Both can keep the sum in a register. This separates two questions: whether a memory instruction saves work when the value must live in RAM, and whether it improves on keeping a reusable value in a register.

**Machines.** Both use 32 writable registers, the same stack RAM and the same [memory-mapped peripheral](numeric-qualifiers.md#io). Both passed the [three mandatory C programs](numeric-qualifiers.md#suite) and both accumulator placements. The [candidate IDs](numeric-qualifiers.md#candidate-id) are local to this two-machine grid.
- **32b-32r-25i-Ana** uses the [25-instruction opcode map, register layout and original three compiled listings](numeric-qualifiers.md#mmio-with-mul).
- **32b-32r-26i-Virginia-Zoe-Ana** uses the same instructions and registers plus opcode 25, <a id="addm"></a>**ADDM source, base, offset**. It reads the aligned RAM word at base + offset, adds the source register modulo 2³², and writes the result back to the same address. The source register is preserved. Peripheral addresses are illegal for ADDM. The [hardwired decoder](../../hardwired.py) holds the program counter during the read, latches the sum, then writes and advances. The decoder assumes a ready bus; wait states in the timing scenarios are modeled separately.

**Method.** Clang compiles the same loop with two storage policies. In the free version the compiler can retain the counter in a register. In the pinned version a volatile stack counter requires every update to be observable in RAM. Only the placement qualifier changes. Each machine runs the exact same source variant for each comparison. The compiler fuses a stack load, addition and store only when it can safely discard the temporary register value. The memory instruction still incurs both data transfers.

| Arithmetic used for the counter | [Stored words](numeric-qualifiers.md#size) | [Executed instructions](numeric-qualifiers.md#executed) | RAM reads | RAM writes | [Estimated cycles](numeric-qualifiers.md#cycles), 2 per transfer | Estimated cycles, 4 per transfer |
|---|---:|---:|---:|---:|---:|---:|
| Register accumulator (both machines) | 21 | 935 | 10 | 10 | 1,000 | 1,070 |
| Pinned RAM, load + ADD + store | 25 | 1,287 | 186 | 186 | 1,704 | 2,478 |
| Pinned RAM, direct ADDM | 23 | 945 | 186 | 186 | 1,533 | 2,307 |

The totals cover five runs and 171 additions. RAM counts include the stack used for calls; each variant also performs ten peripheral reads and five peripheral writes. Instruction fetches are excluded from data traffic. Each single-word load/store costs two or four cycles in the two scenarios (including mapped-device loads/stores); peripheral transfers also incur two wait cycles. ADDM costs four or eight cycles respectively. Other integer ALU operations used in the loop take one cycle. Physical clock periods, energy, area and transistor counts were not measured.

**Interpretation.** When updates must reach RAM, direct ADDM saves one modeled cycle per addition over load + ADD + store, with the same RAM traffic. If ADDM takes five cycles instead of four in the first scenario, the two pinned versions tie. When the value can stay in a register, both machines choose register addition. This experiment covers a running sum; it does not establish the best location for every arithmetic operation.

| Seed read | Count read | Expected word written |
|---:|---:|---:|
| 0 | 0 | 0 |
| 7 | 1 | 7 |
| 7 | 10 | 5664 |
| 4294967295 | 32 | 3009636032 |
| 2882400001 | 128 | 4189494016 |

For seed 7 and count 1 the only term is 7. For count 10 each following term is obtained by XORing the previous term with itself shifted left by one bit. Arithmetic wraps at 32 bits. The independent reference calculation checks every final result plus the order and values of all peripheral transactions.

Across all five compiled workloads (the original three plus both accumulator placements), the register-only arithmetic ISA totals 43,215 modeled cycles and the extended ISA totals 43,044 under the primary model. That weighting exercises each placement once.

## Compiled accumulator programs

Entries below show each [program address](numeric-qualifiers.md#start), the encoded instruction word and its [assembly](numeric-qualifiers.md#opcode). Each listing starts execution at address 0. The register-counter image is identical on both machines. The original three images also match the linked catalogue word for word.

### Register counter, either ISA

| [Address](numeric-qualifiers.md#start) | [Encoded word](numeric-qualifiers.md#opcode) | [Assembly](numeric-qualifiers.md#opcode) |
|---:|---|---|
| 0 | `[0, 2, 2, -16]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), -16 |
| 1 | `[7, 1, 2, 12]` | [SW](numeric-qualifiers.md#p1-sw) [R1](numeric-qualifiers.md#r1), [R2](numeric-qualifiers.md#r2), 12 |
| 2 | `[7, 3, 2, 8]` | [SW](numeric-qualifiers.md#p1-sw) [R3](numeric-qualifiers.md#r3), [R2](numeric-qualifiers.md#r2), 8 |
| 3 | `[0, 3, 4, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R3](numeric-qualifiers.md#r3), [R4](numeric-qualifiers.md#r4), 0 |
| 4 | `[6, 4, 4, 0]` | [LW](numeric-qualifiers.md#p1-lw) [R4](numeric-qualifiers.md#r4), [R4](numeric-qualifiers.md#r4), 0 |
| 5 | `[6, 5, 3, 4]` | [LW](numeric-qualifiers.md#p1-lw) [R5](numeric-qualifiers.md#r5), [R3](numeric-qualifiers.md#r3), 4 |
| 6 | `[4, 1, 12]` | [LINK](numeric-qualifiers.md#p1-link) [R1](numeric-qualifiers.md#r1), 12 |
| 7 | `[7, 4, 3, 8]` | [SW](numeric-qualifiers.md#p1-sw) [R4](numeric-qualifiers.md#r4), [R3](numeric-qualifiers.md#r3), 8 |
| 8 | `[6, 1, 2, 12]` | [LW](numeric-qualifiers.md#p1-lw) [R1](numeric-qualifiers.md#r1), [R2](numeric-qualifiers.md#r2), 12 |
| 9 | `[6, 3, 2, 8]` | [LW](numeric-qualifiers.md#p1-lw) [R3](numeric-qualifiers.md#r3), [R2](numeric-qualifiers.md#r2), 8 |
| 10 | `[0, 2, 2, 16]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), 16 |
| 11 | `[5, 1]` | [JREG](numeric-qualifiers.md#p1-jreg) [R1](numeric-qualifiers.md#r1) |
| 12 | `[0, 6, 0, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R0](numeric-qualifiers.md#r0), 0 |
| 13 | `[3, 5, 0, 19]` | [BR](numeric-qualifiers.md#p1-br) [R5](numeric-qualifiers.md#r5), 0, 19 |
| 14 | `[0, 5, 5, -1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R5](numeric-qualifiers.md#r5), [R5](numeric-qualifiers.md#r5), -1 |
| 15 | `[20, 6, 6, 4]` | [ADD](numeric-qualifiers.md#p1-add) [R6](numeric-qualifiers.md#r6), [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4) |
| 16 | `[16, 7, 4, 1]` | [SLLI](numeric-qualifiers.md#p1-slli) [R7](numeric-qualifiers.md#r7), [R4](numeric-qualifiers.md#r4), 1 |
| 17 | `[11, 4, 7, 4]` | [XOR](numeric-qualifiers.md#p1-xor) [R4](numeric-qualifiers.md#r4), [R7](numeric-qualifiers.md#r7), [R4](numeric-qualifiers.md#r4) |
| 18 | `[3, 5, 1, 14]` | [BR](numeric-qualifiers.md#p1-br) [R5](numeric-qualifiers.md#r5), 1, 14 |
| 19 | `[0, 4, 6, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R4](numeric-qualifiers.md#r4), [R6](numeric-qualifiers.md#r6), 0 |
| 20 | `[5, 1]` | [JREG](numeric-qualifiers.md#p1-jreg) [R1](numeric-qualifiers.md#r1) |

### RAM counter, register arithmetic

| [Address](numeric-qualifiers.md#start) | [Encoded word](numeric-qualifiers.md#opcode) | [Assembly](numeric-qualifiers.md#opcode) |
|---:|---|---|
| 0 | `[0, 2, 2, -16]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), -16 |
| 1 | `[7, 1, 2, 12]` | [SW](numeric-qualifiers.md#p1-sw) [R1](numeric-qualifiers.md#r1), [R2](numeric-qualifiers.md#r2), 12 |
| 2 | `[7, 3, 2, 8]` | [SW](numeric-qualifiers.md#p1-sw) [R3](numeric-qualifiers.md#r3), [R2](numeric-qualifiers.md#r2), 8 |
| 3 | `[0, 3, 4, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R3](numeric-qualifiers.md#r3), [R4](numeric-qualifiers.md#r4), 0 |
| 4 | `[6, 4, 4, 0]` | [LW](numeric-qualifiers.md#p1-lw) [R4](numeric-qualifiers.md#r4), [R4](numeric-qualifiers.md#r4), 0 |
| 5 | `[6, 5, 3, 4]` | [LW](numeric-qualifiers.md#p1-lw) [R5](numeric-qualifiers.md#r5), [R3](numeric-qualifiers.md#r3), 4 |
| 6 | `[4, 1, 12]` | [LINK](numeric-qualifiers.md#p1-link) [R1](numeric-qualifiers.md#r1), 12 |
| 7 | `[7, 4, 3, 8]` | [SW](numeric-qualifiers.md#p1-sw) [R4](numeric-qualifiers.md#r4), [R3](numeric-qualifiers.md#r3), 8 |
| 8 | `[6, 1, 2, 12]` | [LW](numeric-qualifiers.md#p1-lw) [R1](numeric-qualifiers.md#r1), [R2](numeric-qualifiers.md#r2), 12 |
| 9 | `[6, 3, 2, 8]` | [LW](numeric-qualifiers.md#p1-lw) [R3](numeric-qualifiers.md#r3), [R2](numeric-qualifiers.md#r2), 8 |
| 10 | `[0, 2, 2, 16]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), 16 |
| 11 | `[5, 1]` | [JREG](numeric-qualifiers.md#p1-jreg) [R1](numeric-qualifiers.md#r1) |
| 12 | `[0, 2, 2, -16]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), -16 |
| 13 | `[7, 0, 2, 12]` | [SW](numeric-qualifiers.md#p1-sw) [R0](numeric-qualifiers.md#r0), [R2](numeric-qualifiers.md#r2), 12 |
| 14 | `[3, 5, 0, 22]` | [BR](numeric-qualifiers.md#p1-br) [R5](numeric-qualifiers.md#r5), 0, 22 |
| 15 | `[6, 6, 2, 12]` | [LW](numeric-qualifiers.md#p1-lw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 12 |
| 16 | `[0, 5, 5, -1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R5](numeric-qualifiers.md#r5), [R5](numeric-qualifiers.md#r5), -1 |
| 17 | `[20, 6, 6, 4]` | [ADD](numeric-qualifiers.md#p1-add) [R6](numeric-qualifiers.md#r6), [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4) |
| 18 | `[7, 6, 2, 12]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 12 |
| 19 | `[16, 6, 4, 1]` | [SLLI](numeric-qualifiers.md#p1-slli) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 1 |
| 20 | `[11, 4, 6, 4]` | [XOR](numeric-qualifiers.md#p1-xor) [R4](numeric-qualifiers.md#r4), [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4) |
| 21 | `[3, 5, 1, 15]` | [BR](numeric-qualifiers.md#p1-br) [R5](numeric-qualifiers.md#r5), 1, 15 |
| 22 | `[6, 4, 2, 12]` | [LW](numeric-qualifiers.md#p1-lw) [R4](numeric-qualifiers.md#r4), [R2](numeric-qualifiers.md#r2), 12 |
| 23 | `[0, 2, 2, 16]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), 16 |
| 24 | `[5, 1]` | [JREG](numeric-qualifiers.md#p1-jreg) [R1](numeric-qualifiers.md#r1) |

### RAM counter, direct memory arithmetic

| [Address](numeric-qualifiers.md#start) | [Encoded word](numeric-qualifiers.md#opcode) | [Assembly](numeric-qualifiers.md#opcode) |
|---:|---|---|
| 0 | `[0, 2, 2, -16]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), -16 |
| 1 | `[7, 1, 2, 12]` | [SW](numeric-qualifiers.md#p1-sw) [R1](numeric-qualifiers.md#r1), [R2](numeric-qualifiers.md#r2), 12 |
| 2 | `[7, 3, 2, 8]` | [SW](numeric-qualifiers.md#p1-sw) [R3](numeric-qualifiers.md#r3), [R2](numeric-qualifiers.md#r2), 8 |
| 3 | `[0, 3, 4, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R3](numeric-qualifiers.md#r3), [R4](numeric-qualifiers.md#r4), 0 |
| 4 | `[6, 4, 4, 0]` | [LW](numeric-qualifiers.md#p1-lw) [R4](numeric-qualifiers.md#r4), [R4](numeric-qualifiers.md#r4), 0 |
| 5 | `[6, 5, 3, 4]` | [LW](numeric-qualifiers.md#p1-lw) [R5](numeric-qualifiers.md#r5), [R3](numeric-qualifiers.md#r3), 4 |
| 6 | `[4, 1, 12]` | [LINK](numeric-qualifiers.md#p1-link) [R1](numeric-qualifiers.md#r1), 12 |
| 7 | `[7, 4, 3, 8]` | [SW](numeric-qualifiers.md#p1-sw) [R4](numeric-qualifiers.md#r4), [R3](numeric-qualifiers.md#r3), 8 |
| 8 | `[6, 1, 2, 12]` | [LW](numeric-qualifiers.md#p1-lw) [R1](numeric-qualifiers.md#r1), [R2](numeric-qualifiers.md#r2), 12 |
| 9 | `[6, 3, 2, 8]` | [LW](numeric-qualifiers.md#p1-lw) [R3](numeric-qualifiers.md#r3), [R2](numeric-qualifiers.md#r2), 8 |
| 10 | `[0, 2, 2, 16]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), 16 |
| 11 | `[5, 1]` | [JREG](numeric-qualifiers.md#p1-jreg) [R1](numeric-qualifiers.md#r1) |
| 12 | `[0, 2, 2, -16]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), -16 |
| 13 | `[7, 0, 2, 12]` | [SW](numeric-qualifiers.md#p1-sw) [R0](numeric-qualifiers.md#r0), [R2](numeric-qualifiers.md#r2), 12 |
| 14 | `[3, 5, 0, 20]` | [BR](numeric-qualifiers.md#p1-br) [R5](numeric-qualifiers.md#r5), 0, 20 |
| 15 | `[0, 5, 5, -1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R5](numeric-qualifiers.md#r5), [R5](numeric-qualifiers.md#r5), -1 |
| 16 | `[25, 4, 2, 12]` | [ADDM](#addm) [R4](numeric-qualifiers.md#r4), [R2](numeric-qualifiers.md#r2), 12 |
| 17 | `[16, 6, 4, 1]` | [SLLI](numeric-qualifiers.md#p1-slli) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 1 |
| 18 | `[11, 4, 6, 4]` | [XOR](numeric-qualifiers.md#p1-xor) [R4](numeric-qualifiers.md#r4), [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4) |
| 19 | `[3, 5, 1, 15]` | [BR](numeric-qualifiers.md#p1-br) [R5](numeric-qualifiers.md#r5), 1, 15 |
| 20 | `[6, 4, 2, 12]` | [LW](numeric-qualifiers.md#p1-lw) [R4](numeric-qualifiers.md#r4), [R2](numeric-qualifiers.md#r2), 12 |
| 21 | `[0, 2, 2, 16]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), 16 |
| 22 | `[5, 1]` | [JREG](numeric-qualifiers.md#p1-jreg) [R1](numeric-qualifiers.md#r1) |

## Reproduce

From the project root, run `python3 c_search.py --compare-memory c-search.json`. The JSON includes every candidate, placement, encoded program, opcode execution count, RAM transaction count and cycle estimate.
