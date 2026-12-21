# Eight preloaded memory operands

M0 through M7 each identify one aligned 32-bit RAM word. Binding M0 to an address copies the address: the source register can then change. Later instructions select M0 with a three-bit field. The experiment compares ordinary registers (Virginia), direct memory addition (Elena), address bindings (Lucia) and bindings that also retain a modified value (Clara). Every machine uses the same 1 KiB RAM, external input words, output, arithmetic precision and [timing assumptions](../../README.md#clock-cycle-scoring).

## Results

Seed 7, 32 writable registers per machine. Each cell gives **RAM reads / RAM writes / estimated clock ticks** for one full program invocation. The counts include initialization, stack traffic, checking every updated word and writing the final checksum to the device; device accesses are timed separately from RAM. The same 100 arithmetic updates are applied in the first two columns. The third column has 800 updates.

| Machine | One address, 100 updates | 100 addresses, one update each | Eight simultaneous addresses, 100 rounds |
|---|---:|---:|---:|
| 32b-32r-25i-Virginia | 4 / 4 / 891 | 202 / 202 / 5,640 | 18 / 18 / 1,600 |
| 32b-32r-26i-Elena | 103 / 103 / 1,187 | 202 / 202 / 5,540 | 810 / 810 / 3,976 |
| 32b-32r-30i-Lucia | 103 / 103 / 1,188 | 202 / 202 / 5,640 | 810 / 810 / 3,983 |
| 32b-32r-30i-Clara | 4 / 4 / 891 | 202 / 202 / 5,640 | 18 / 18 / 1,607 |

Clara and Virginia both need 18 reads and 18 writes for eight frequently reused balances. Clara binds eight addresses, performs 800 bound additions, then flushes eight values. Lucia also binds eight addresses but must read and write on every update. In the streaming case the binding is used once before moving to another word: Elena's direct addressing yields the fewest modeled cycles. No crossover in favor of binding over both controls was observed in these trials.

## Instructions and visibility

All designs inherit the [25 baseline operations, their operands, and the register conventions](numeric-qualifiers.md#mmio-with-mul). Elena adds [ADDM](memory-arithmetic.md#addm) at opcode 25. Lucia and Clara instead expose the following additional operations. M0–M7 are distinct from R0–R32. A slot is initially unbound.

| Opcode | Instruction | Effect |
|---:|---|---|
| 25 | MBIND M, R | Copy the aligned RAM address in R into slot M. If that slot owns a modified old value, write it back first. Unaligned, out-of-RAM and peripheral addresses are rejected. |
| 26 | MGET M, R | Read the bound word into general register R. A retained modified value is visible immediately. |
| 27 | MPUT M, R | Assign the value of R to the bound word. Lucia writes RAM; Clara retains the new value. |
| 28 | MADD M, R | Add R modulo 2³² to the bound word. Lucia reads and writes RAM. Clara reads only when necessary and retains the sum. |
| 29 | MFLUSH M | Write the latest modified value for this address to RAM. A clean binding needs no transfer. |

Two slots may name the same address. They observe the latest write: only one slot owns the modified value at a time. An ordinary load can read that value and an ordinary store supersedes it. The C benchmark explicitly flushes retained results before reading the RAM checksum. A return with unflushed values fails verification. The specified coherence covers this simulated CPU; the peripheral is outside the binding address space.

## Method and storage comparison

The [C kernels](../../examples/bound_words.c) make placement explicit for this controlled comparison. Clang allocates actual general registers. Experimental operand markers are compiled to target instructions. Selection of bindings from arbitrary unannotated C is outside this experiment. Kernel one initializes each cell to its index, adds a changing 32-bit term, and returns a position-weighted sum. Kernel two preloads eight independent addresses simultaneously and uses all eight before flushing. For seed 7 the expected checksums in the three result columns are 1,316,920,600; 1,133,562,978; and 164,501,764. All machines perform two peripheral reads followed by one write of the checksum.

The [three mandatory C workloads](numeric-qualifiers.md#suite) retain their 32 reference cases. The two new kernels add ten cases per qualified machine. The second comparison limits operand storage and extra control state to 1,024 bits, the storage in 32 writable 32-bit registers. Each slot needs an 8-bit word address and one bound bit. A retained slot adds 32 data bits and a dirty bit. A two-phase direct memory addition needs a 32-bit pending sum and a phase bit. Common PC, RAM, external bus, register file addressing, comparators, routing and combinational gates are outside this bit count. Thus equal bit ceilings do not imply equal transistor counts.

The table reports totals only for machines that passed all five workloads. Rank by the estimated ticks within the same storage constraint. Cases on a rejected machine remain diagnostic. See the [reading guide](numeric-qualifiers.md#how-to-read-this-report) for the distinction between stored words, executed instructions and estimated ticks.

| Candidate | Counted state bits | Stored words | Executed instructions | Estimated ticks | Slower bus ticks | Qualification |
|---|---:|---:|---:|---:|---:|---|
| 32b-32r-25i-Virginia | 1,024 | 817 | 45,890 | 63,168 | 66,964 | Passed |
| 32b-32r-26i-Elena | 1,057 | 807 | 45,252 | 66,588 | 75,348 | Passed |
| 32b-32r-30i-Lucia | 1,129 | 815 | 45,583 | 66,919 | 75,679 | Passed |
| 32b-32r-30i-Clara | 1,360 | 824 | 45,918 | 63,196 | 66,992 | Passed |
| 32b-30r-26i-Elena | 993 | 807 | 45,252 | 66,588 | 75,348 | Passed |
| 32b-28r-30i-Lucia | 1,001 | 815 | 45,583 | 66,919 | 75,679 | Passed |
| 32b-21r-30i-Clara | 1,008 | — | — | — | — | Rejected: numeric C translation requires R22 but the budget ends at R21. |

Time is modeled at equal clock frequency. A ready register-only operation takes one tick. Each bound instruction costs at least one tick and pays for every RAM transfer (two ticks per transfer, four in the slow scenario). ADDM takes four or eight; peripheral waits add two. These are serial bus service assumptions. The [hardwired operand bank](../../bound_control.sv) uses no microcode. RTL tests exercise aliasing, writes, rebinding, flushes and invalid addresses. No clock frequency, energy or transistor count has been measured. Three physical selector bits suffice for eight slots; the experiment stores logical instruction tuples and does not claim an encoded-byte saving.

## Reproduce and inspect

From the project root run:

```sh
mkdir -p files/bindings
python3 bound_words.py c-search.json > files/bindings/results.json
python3 hardwired.py files/bindings/results.json 32b-32r-30i-Clara
```

Each JSON candidate contains the exact ISA, RAM and register budgets, eligibility, failures, entry PC, **all compiled instruction words**, and per-input results with executed opcode counts, RAM reads/writes and both cycle estimates. All original workload images use the baseline opcode meanings. The microbenchmark listings below cover the four strategies with 32 general registers; the lower-budget variants use the same compiled benchmark images when they compile.


### 32b-32r-25i-Virginia

<details>
<summary>One address versus streaming — 52 words, entry PC 0</summary>

| [PC](numeric-qualifiers.md#start) | [Encoded word](numeric-qualifiers.md#opcode) | [Assembly](numeric-qualifiers.md#opcode) |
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
| 12 | `[0, 6, 0, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R0](numeric-qualifiers.md#r0), 1 |
| 13 | `[3, 5, 0, 15]` | [BR](numeric-qualifiers.md#p1-br) [R5](numeric-qualifiers.md#r5), 0, 15 |
| 14 | `[0, 6, 0, 100]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R0](numeric-qualifiers.md#r0), 100 |
| 15 | `[0, 2, 2, -400]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), -400 |
| 16 | `[0, 7, 0, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R7](numeric-qualifiers.md#r7), [R0](numeric-qualifiers.md#r0), 0 |
| 17 | `[0, 8, 2, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R8](numeric-qualifiers.md#r8), [R2](numeric-qualifiers.md#r2), 0 |
| 18 | `[0, 12, 0, 99]` | [ADDI](numeric-qualifiers.md#p1-addi) [R12](numeric-qualifiers.md#r12), [R0](numeric-qualifiers.md#r0), 99 |
| 19 | `[4, 0, 24]` | [LINK](numeric-qualifiers.md#p1-link) [R0](numeric-qualifiers.md#r0), 24 |
| 20 | `[0, 7, 7, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R7](numeric-qualifiers.md#r7), [R7](numeric-qualifiers.md#r7), 1 |
| 21 | `[7, 14, 13, 0]` | [SW](numeric-qualifiers.md#p1-sw) [R14](numeric-qualifiers.md#r14), [R13](numeric-qualifiers.md#r13), 0 |
| 22 | `[11, 9, 7, 6]` | [XOR](numeric-qualifiers.md#p1-xor) [R9](numeric-qualifiers.md#r9), [R7](numeric-qualifiers.md#r7), [R6](numeric-qualifiers.md#r6) |
| 23 | `[3, 9, 0, 38]` | [BR](numeric-qualifiers.md#p1-br) [R9](numeric-qualifiers.md#r9), 0, 38 |
| 24 | `[16, 13, 7, 2]` | [SLLI](numeric-qualifiers.md#p1-slli) [R13](numeric-qualifiers.md#r13), [R7](numeric-qualifiers.md#r7), 2 |
| 25 | `[20, 13, 8, 13]` | [ADD](numeric-qualifiers.md#p1-add) [R13](numeric-qualifiers.md#r13), [R8](numeric-qualifiers.md#r8), [R13](numeric-qualifiers.md#r13) |
| 26 | `[7, 7, 13, 0]` | [SW](numeric-qualifiers.md#p1-sw) [R7](numeric-qualifiers.md#r7), [R13](numeric-qualifiers.md#r13), 0 |
| 27 | `[6, 14, 13, 0]` | [LW](numeric-qualifiers.md#p1-lw) [R14](numeric-qualifiers.md#r14), [R13](numeric-qualifiers.md#r13), 0 |
| 28 | `[0, 15, 0, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R15](numeric-qualifiers.md#r15), [R0](numeric-qualifiers.md#r0), 0 |
| 29 | `[0, 16, 15, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R16](numeric-qualifiers.md#r16), [R15](numeric-qualifiers.md#r15), 0 |
| 30 | `[20, 14, 14, 4]` | [ADD](numeric-qualifiers.md#p1-add) [R14](numeric-qualifiers.md#r14), [R14](numeric-qualifiers.md#r14), [R4](numeric-qualifiers.md#r4) |
| 31 | `[16, 15, 4, 1]` | [SLLI](numeric-qualifiers.md#p1-slli) [R15](numeric-qualifiers.md#r15), [R4](numeric-qualifiers.md#r4), 1 |
| 32 | `[11, 4, 15, 4]` | [XOR](numeric-qualifiers.md#p1-xor) [R4](numeric-qualifiers.md#r4), [R15](numeric-qualifiers.md#r15), [R4](numeric-qualifiers.md#r4) |
| 33 | `[3, 5, 1, 20]` | [BR](numeric-qualifiers.md#p1-br) [R5](numeric-qualifiers.md#r5), 1, 20 |
| 34 | `[0, 15, 16, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R15](numeric-qualifiers.md#r15), [R16](numeric-qualifiers.md#r16), 1 |
| 35 | `[17, 9, 16, 12]` | [SLTU](numeric-qualifiers.md#p1-sltu) [R9](numeric-qualifiers.md#r9), [R16](numeric-qualifiers.md#r16), [R12](numeric-qualifiers.md#r12) |
| 36 | `[3, 9, 1, 29]` | [BR](numeric-qualifiers.md#p1-br) [R9](numeric-qualifiers.md#r9), 1, 29 |
| 37 | `[4, 0, 20]` | [LINK](numeric-qualifiers.md#p1-link) [R0](numeric-qualifiers.md#r0), 20 |
| 38 | `[0, 4, 0, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R4](numeric-qualifiers.md#r4), [R0](numeric-qualifiers.md#r0), 0 |
| 39 | `[16, 6, 6, 2]` | [SLLI](numeric-qualifiers.md#p1-slli) [R6](numeric-qualifiers.md#r6), [R6](numeric-qualifiers.md#r6), 2 |
| 40 | `[0, 5, 2, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R5](numeric-qualifiers.md#r5), [R2](numeric-qualifiers.md#r2), 0 |
| 41 | `[20, 6, 5, 6]` | [ADD](numeric-qualifiers.md#p1-add) [R6](numeric-qualifiers.md#r6), [R5](numeric-qualifiers.md#r5), [R6](numeric-qualifiers.md#r6) |
| 42 | `[0, 7, 0, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R7](numeric-qualifiers.md#r7), [R0](numeric-qualifiers.md#r0), 1 |
| 43 | `[6, 8, 5, 0]` | [LW](numeric-qualifiers.md#p1-lw) [R8](numeric-qualifiers.md#r8), [R5](numeric-qualifiers.md#r5), 0 |
| 44 | `[21, 8, 8, 7]` | [MUL](numeric-qualifiers.md#p1-mul) [R8](numeric-qualifiers.md#r8), [R8](numeric-qualifiers.md#r8), [R7](numeric-qualifiers.md#r7) |
| 45 | `[20, 4, 8, 4]` | [ADD](numeric-qualifiers.md#p1-add) [R4](numeric-qualifiers.md#r4), [R8](numeric-qualifiers.md#r8), [R4](numeric-qualifiers.md#r4) |
| 46 | `[0, 5, 5, 4]` | [ADDI](numeric-qualifiers.md#p1-addi) [R5](numeric-qualifiers.md#r5), [R5](numeric-qualifiers.md#r5), 4 |
| 47 | `[0, 7, 7, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R7](numeric-qualifiers.md#r7), [R7](numeric-qualifiers.md#r7), 1 |
| 48 | `[11, 9, 5, 6]` | [XOR](numeric-qualifiers.md#p1-xor) [R9](numeric-qualifiers.md#r9), [R5](numeric-qualifiers.md#r5), [R6](numeric-qualifiers.md#r6) |
| 49 | `[3, 9, 1, 43]` | [BR](numeric-qualifiers.md#p1-br) [R9](numeric-qualifiers.md#r9), 1, 43 |
| 50 | `[0, 2, 2, 400]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), 400 |
| 51 | `[5, 1]` | [JREG](numeric-qualifiers.md#p1-jreg) [R1](numeric-qualifiers.md#r1) |

</details>

<details>
<summary>Eight simultaneous bindings — 70 words, entry PC 0</summary>

| [PC](numeric-qualifiers.md#start) | [Encoded word](numeric-qualifiers.md#opcode) | [Assembly](numeric-qualifiers.md#opcode) |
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
| 12 | `[0, 2, 2, -32]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), -32 |
| 13 | `[7, 4, 2, 0]` | [SW](numeric-qualifiers.md#p1-sw) [R4](numeric-qualifiers.md#r4), [R2](numeric-qualifiers.md#r2), 0 |
| 14 | `[0, 6, 4, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 1 |
| 15 | `[7, 6, 2, 4]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 4 |
| 16 | `[0, 6, 4, 2]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 2 |
| 17 | `[7, 6, 2, 8]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 8 |
| 18 | `[0, 6, 4, 3]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 3 |
| 19 | `[7, 6, 2, 12]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 12 |
| 20 | `[0, 6, 4, 4]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 4 |
| 21 | `[7, 6, 2, 16]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 16 |
| 22 | `[0, 6, 4, 5]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 5 |
| 23 | `[7, 6, 2, 20]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 20 |
| 24 | `[0, 6, 4, 6]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 6 |
| 25 | `[7, 6, 2, 24]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 24 |
| 26 | `[0, 6, 4, 7]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 7 |
| 27 | `[7, 6, 2, 28]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 28 |
| 28 | `[6, 16, 2, 0]` | [LW](numeric-qualifiers.md#p1-lw) [R16](numeric-qualifiers.md#r16), [R2](numeric-qualifiers.md#r2), 0 |
| 29 | `[6, 15, 2, 4]` | [LW](numeric-qualifiers.md#p1-lw) [R15](numeric-qualifiers.md#r15), [R2](numeric-qualifiers.md#r2), 4 |
| 30 | `[6, 14, 2, 8]` | [LW](numeric-qualifiers.md#p1-lw) [R14](numeric-qualifiers.md#r14), [R2](numeric-qualifiers.md#r2), 8 |
| 31 | `[6, 13, 2, 12]` | [LW](numeric-qualifiers.md#p1-lw) [R13](numeric-qualifiers.md#r13), [R2](numeric-qualifiers.md#r2), 12 |
| 32 | `[6, 12, 2, 16]` | [LW](numeric-qualifiers.md#p1-lw) [R12](numeric-qualifiers.md#r12), [R2](numeric-qualifiers.md#r2), 16 |
| 33 | `[6, 8, 2, 20]` | [LW](numeric-qualifiers.md#p1-lw) [R8](numeric-qualifiers.md#r8), [R2](numeric-qualifiers.md#r2), 20 |
| 34 | `[6, 7, 2, 24]` | [LW](numeric-qualifiers.md#p1-lw) [R7](numeric-qualifiers.md#r7), [R2](numeric-qualifiers.md#r2), 24 |
| 35 | `[6, 6, 2, 28]` | [LW](numeric-qualifiers.md#p1-lw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 28 |
| 36 | `[3, 5, 0, 49]` | [BR](numeric-qualifiers.md#p1-br) [R5](numeric-qualifiers.md#r5), 0, 49 |
| 37 | `[20, 16, 16, 4]` | [ADD](numeric-qualifiers.md#p1-add) [R16](numeric-qualifiers.md#r16), [R16](numeric-qualifiers.md#r16), [R4](numeric-qualifiers.md#r4) |
| 38 | `[20, 15, 15, 4]` | [ADD](numeric-qualifiers.md#p1-add) [R15](numeric-qualifiers.md#r15), [R15](numeric-qualifiers.md#r15), [R4](numeric-qualifiers.md#r4) |
| 39 | `[20, 14, 14, 4]` | [ADD](numeric-qualifiers.md#p1-add) [R14](numeric-qualifiers.md#r14), [R14](numeric-qualifiers.md#r14), [R4](numeric-qualifiers.md#r4) |
| 40 | `[20, 13, 13, 4]` | [ADD](numeric-qualifiers.md#p1-add) [R13](numeric-qualifiers.md#r13), [R13](numeric-qualifiers.md#r13), [R4](numeric-qualifiers.md#r4) |
| 41 | `[20, 12, 12, 4]` | [ADD](numeric-qualifiers.md#p1-add) [R12](numeric-qualifiers.md#r12), [R12](numeric-qualifiers.md#r12), [R4](numeric-qualifiers.md#r4) |
| 42 | `[20, 8, 8, 4]` | [ADD](numeric-qualifiers.md#p1-add) [R8](numeric-qualifiers.md#r8), [R8](numeric-qualifiers.md#r8), [R4](numeric-qualifiers.md#r4) |
| 43 | `[20, 7, 7, 4]` | [ADD](numeric-qualifiers.md#p1-add) [R7](numeric-qualifiers.md#r7), [R7](numeric-qualifiers.md#r7), [R4](numeric-qualifiers.md#r4) |
| 44 | `[20, 6, 6, 4]` | [ADD](numeric-qualifiers.md#p1-add) [R6](numeric-qualifiers.md#r6), [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4) |
| 45 | `[16, 17, 4, 1]` | [SLLI](numeric-qualifiers.md#p1-slli) [R17](numeric-qualifiers.md#r17), [R4](numeric-qualifiers.md#r4), 1 |
| 46 | `[0, 5, 5, -1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R5](numeric-qualifiers.md#r5), [R5](numeric-qualifiers.md#r5), -1 |
| 47 | `[11, 4, 17, 4]` | [XOR](numeric-qualifiers.md#p1-xor) [R4](numeric-qualifiers.md#r4), [R17](numeric-qualifiers.md#r17), [R4](numeric-qualifiers.md#r4) |
| 48 | `[3, 5, 1, 37]` | [BR](numeric-qualifiers.md#p1-br) [R5](numeric-qualifiers.md#r5), 1, 37 |
| 49 | `[0, 4, 0, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R4](numeric-qualifiers.md#r4), [R0](numeric-qualifiers.md#r0), 0 |
| 50 | `[7, 16, 2, 0]` | [SW](numeric-qualifiers.md#p1-sw) [R16](numeric-qualifiers.md#r16), [R2](numeric-qualifiers.md#r2), 0 |
| 51 | `[7, 15, 2, 4]` | [SW](numeric-qualifiers.md#p1-sw) [R15](numeric-qualifiers.md#r15), [R2](numeric-qualifiers.md#r2), 4 |
| 52 | `[7, 14, 2, 8]` | [SW](numeric-qualifiers.md#p1-sw) [R14](numeric-qualifiers.md#r14), [R2](numeric-qualifiers.md#r2), 8 |
| 53 | `[7, 13, 2, 12]` | [SW](numeric-qualifiers.md#p1-sw) [R13](numeric-qualifiers.md#r13), [R2](numeric-qualifiers.md#r2), 12 |
| 54 | `[7, 12, 2, 16]` | [SW](numeric-qualifiers.md#p1-sw) [R12](numeric-qualifiers.md#r12), [R2](numeric-qualifiers.md#r2), 16 |
| 55 | `[7, 8, 2, 20]` | [SW](numeric-qualifiers.md#p1-sw) [R8](numeric-qualifiers.md#r8), [R2](numeric-qualifiers.md#r2), 20 |
| 56 | `[7, 7, 2, 24]` | [SW](numeric-qualifiers.md#p1-sw) [R7](numeric-qualifiers.md#r7), [R2](numeric-qualifiers.md#r2), 24 |
| 57 | `[7, 6, 2, 28]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 28 |
| 58 | `[0, 5, 0, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R5](numeric-qualifiers.md#r5), [R0](numeric-qualifiers.md#r0), 1 |
| 59 | `[0, 6, 2, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 0 |
| 60 | `[0, 7, 0, 9]` | [ADDI](numeric-qualifiers.md#p1-addi) [R7](numeric-qualifiers.md#r7), [R0](numeric-qualifiers.md#r0), 9 |
| 61 | `[6, 8, 6, 0]` | [LW](numeric-qualifiers.md#p1-lw) [R8](numeric-qualifiers.md#r8), [R6](numeric-qualifiers.md#r6), 0 |
| 62 | `[21, 8, 8, 5]` | [MUL](numeric-qualifiers.md#p1-mul) [R8](numeric-qualifiers.md#r8), [R8](numeric-qualifiers.md#r8), [R5](numeric-qualifiers.md#r5) |
| 63 | `[20, 4, 8, 4]` | [ADD](numeric-qualifiers.md#p1-add) [R4](numeric-qualifiers.md#r4), [R8](numeric-qualifiers.md#r8), [R4](numeric-qualifiers.md#r4) |
| 64 | `[0, 5, 5, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R5](numeric-qualifiers.md#r5), [R5](numeric-qualifiers.md#r5), 1 |
| 65 | `[0, 6, 6, 4]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R6](numeric-qualifiers.md#r6), 4 |
| 66 | `[11, 9, 5, 7]` | [XOR](numeric-qualifiers.md#p1-xor) [R9](numeric-qualifiers.md#r9), [R5](numeric-qualifiers.md#r5), [R7](numeric-qualifiers.md#r7) |
| 67 | `[3, 9, 1, 61]` | [BR](numeric-qualifiers.md#p1-br) [R9](numeric-qualifiers.md#r9), 1, 61 |
| 68 | `[0, 2, 2, 32]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), 32 |
| 69 | `[5, 1]` | [JREG](numeric-qualifiers.md#p1-jreg) [R1](numeric-qualifiers.md#r1) |

</details>

### 32b-32r-26i-Elena

<details>
<summary>One address versus streaming — 50 words, entry PC 0</summary>

| [PC](numeric-qualifiers.md#start) | [Encoded word](numeric-qualifiers.md#opcode) | [Assembly](numeric-qualifiers.md#opcode) |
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
| 12 | `[0, 6, 0, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R0](numeric-qualifiers.md#r0), 1 |
| 13 | `[3, 5, 0, 15]` | [BR](numeric-qualifiers.md#p1-br) [R5](numeric-qualifiers.md#r5), 0, 15 |
| 14 | `[0, 6, 0, 100]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R0](numeric-qualifiers.md#r0), 100 |
| 15 | `[0, 2, 2, -400]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), -400 |
| 16 | `[0, 7, 0, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R7](numeric-qualifiers.md#r7), [R0](numeric-qualifiers.md#r0), 0 |
| 17 | `[0, 8, 2, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R8](numeric-qualifiers.md#r8), [R2](numeric-qualifiers.md#r2), 0 |
| 18 | `[0, 12, 0, 99]` | [ADDI](numeric-qualifiers.md#p1-addi) [R12](numeric-qualifiers.md#r12), [R0](numeric-qualifiers.md#r0), 99 |
| 19 | `[4, 0, 23]` | [LINK](numeric-qualifiers.md#p1-link) [R0](numeric-qualifiers.md#r0), 23 |
| 20 | `[0, 7, 7, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R7](numeric-qualifiers.md#r7), [R7](numeric-qualifiers.md#r7), 1 |
| 21 | `[11, 9, 7, 6]` | [XOR](numeric-qualifiers.md#p1-xor) [R9](numeric-qualifiers.md#r9), [R7](numeric-qualifiers.md#r7), [R6](numeric-qualifiers.md#r6) |
| 22 | `[3, 9, 0, 36]` | [BR](numeric-qualifiers.md#p1-br) [R9](numeric-qualifiers.md#r9), 0, 36 |
| 23 | `[0, 14, 0, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R14](numeric-qualifiers.md#r14), [R0](numeric-qualifiers.md#r0), 0 |
| 24 | `[16, 13, 7, 2]` | [SLLI](numeric-qualifiers.md#p1-slli) [R13](numeric-qualifiers.md#r13), [R7](numeric-qualifiers.md#r7), 2 |
| 25 | `[20, 13, 8, 13]` | [ADD](numeric-qualifiers.md#p1-add) [R13](numeric-qualifiers.md#r13), [R8](numeric-qualifiers.md#r8), [R13](numeric-qualifiers.md#r13) |
| 26 | `[7, 7, 13, 0]` | [SW](numeric-qualifiers.md#p1-sw) [R7](numeric-qualifiers.md#r7), [R13](numeric-qualifiers.md#r13), 0 |
| 27 | `[25, 4, 13, 0]` | [ADDM](memory-arithmetic.md#addm) [R4](numeric-qualifiers.md#r4), [R13](numeric-qualifiers.md#r13), 0 |
| 28 | `[0, 15, 14, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R15](numeric-qualifiers.md#r15), [R14](numeric-qualifiers.md#r14), 0 |
| 29 | `[16, 14, 4, 1]` | [SLLI](numeric-qualifiers.md#p1-slli) [R14](numeric-qualifiers.md#r14), [R4](numeric-qualifiers.md#r4), 1 |
| 30 | `[11, 4, 14, 4]` | [XOR](numeric-qualifiers.md#p1-xor) [R4](numeric-qualifiers.md#r4), [R14](numeric-qualifiers.md#r14), [R4](numeric-qualifiers.md#r4) |
| 31 | `[3, 5, 1, 20]` | [BR](numeric-qualifiers.md#p1-br) [R5](numeric-qualifiers.md#r5), 1, 20 |
| 32 | `[0, 14, 15, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R14](numeric-qualifiers.md#r14), [R15](numeric-qualifiers.md#r15), 1 |
| 33 | `[17, 9, 15, 12]` | [SLTU](numeric-qualifiers.md#p1-sltu) [R9](numeric-qualifiers.md#r9), [R15](numeric-qualifiers.md#r15), [R12](numeric-qualifiers.md#r12) |
| 34 | `[3, 9, 1, 27]` | [BR](numeric-qualifiers.md#p1-br) [R9](numeric-qualifiers.md#r9), 1, 27 |
| 35 | `[4, 0, 20]` | [LINK](numeric-qualifiers.md#p1-link) [R0](numeric-qualifiers.md#r0), 20 |
| 36 | `[0, 4, 0, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R4](numeric-qualifiers.md#r4), [R0](numeric-qualifiers.md#r0), 0 |
| 37 | `[16, 6, 6, 2]` | [SLLI](numeric-qualifiers.md#p1-slli) [R6](numeric-qualifiers.md#r6), [R6](numeric-qualifiers.md#r6), 2 |
| 38 | `[0, 5, 2, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R5](numeric-qualifiers.md#r5), [R2](numeric-qualifiers.md#r2), 0 |
| 39 | `[20, 6, 5, 6]` | [ADD](numeric-qualifiers.md#p1-add) [R6](numeric-qualifiers.md#r6), [R5](numeric-qualifiers.md#r5), [R6](numeric-qualifiers.md#r6) |
| 40 | `[0, 7, 0, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R7](numeric-qualifiers.md#r7), [R0](numeric-qualifiers.md#r0), 1 |
| 41 | `[6, 8, 5, 0]` | [LW](numeric-qualifiers.md#p1-lw) [R8](numeric-qualifiers.md#r8), [R5](numeric-qualifiers.md#r5), 0 |
| 42 | `[21, 8, 8, 7]` | [MUL](numeric-qualifiers.md#p1-mul) [R8](numeric-qualifiers.md#r8), [R8](numeric-qualifiers.md#r8), [R7](numeric-qualifiers.md#r7) |
| 43 | `[20, 4, 8, 4]` | [ADD](numeric-qualifiers.md#p1-add) [R4](numeric-qualifiers.md#r4), [R8](numeric-qualifiers.md#r8), [R4](numeric-qualifiers.md#r4) |
| 44 | `[0, 5, 5, 4]` | [ADDI](numeric-qualifiers.md#p1-addi) [R5](numeric-qualifiers.md#r5), [R5](numeric-qualifiers.md#r5), 4 |
| 45 | `[0, 7, 7, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R7](numeric-qualifiers.md#r7), [R7](numeric-qualifiers.md#r7), 1 |
| 46 | `[11, 9, 5, 6]` | [XOR](numeric-qualifiers.md#p1-xor) [R9](numeric-qualifiers.md#r9), [R5](numeric-qualifiers.md#r5), [R6](numeric-qualifiers.md#r6) |
| 47 | `[3, 9, 1, 41]` | [BR](numeric-qualifiers.md#p1-br) [R9](numeric-qualifiers.md#r9), 1, 41 |
| 48 | `[0, 2, 2, 400]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), 400 |
| 49 | `[5, 1]` | [JREG](numeric-qualifiers.md#p1-jreg) [R1](numeric-qualifiers.md#r1) |

</details>

<details>
<summary>Eight simultaneous bindings — 62 words, entry PC 0</summary>

| [PC](numeric-qualifiers.md#start) | [Encoded word](numeric-qualifiers.md#opcode) | [Assembly](numeric-qualifiers.md#opcode) |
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
| 12 | `[0, 2, 2, -32]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), -32 |
| 13 | `[7, 4, 2, 0]` | [SW](numeric-qualifiers.md#p1-sw) [R4](numeric-qualifiers.md#r4), [R2](numeric-qualifiers.md#r2), 0 |
| 14 | `[0, 6, 4, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 1 |
| 15 | `[7, 6, 2, 4]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 4 |
| 16 | `[0, 6, 4, 2]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 2 |
| 17 | `[7, 6, 2, 8]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 8 |
| 18 | `[0, 6, 4, 3]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 3 |
| 19 | `[7, 6, 2, 12]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 12 |
| 20 | `[0, 6, 4, 4]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 4 |
| 21 | `[7, 6, 2, 16]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 16 |
| 22 | `[0, 6, 4, 5]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 5 |
| 23 | `[7, 6, 2, 20]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 20 |
| 24 | `[0, 6, 4, 6]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 6 |
| 25 | `[7, 6, 2, 24]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 24 |
| 26 | `[0, 6, 4, 7]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 7 |
| 27 | `[7, 6, 2, 28]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 28 |
| 28 | `[3, 5, 0, 49]` | [BR](numeric-qualifiers.md#p1-br) [R5](numeric-qualifiers.md#r5), 0, 49 |
| 29 | `[0, 6, 2, 4]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 4 |
| 30 | `[0, 7, 2, 8]` | [ADDI](numeric-qualifiers.md#p1-addi) [R7](numeric-qualifiers.md#r7), [R2](numeric-qualifiers.md#r2), 8 |
| 31 | `[0, 8, 2, 12]` | [ADDI](numeric-qualifiers.md#p1-addi) [R8](numeric-qualifiers.md#r8), [R2](numeric-qualifiers.md#r2), 12 |
| 32 | `[0, 12, 2, 16]` | [ADDI](numeric-qualifiers.md#p1-addi) [R12](numeric-qualifiers.md#r12), [R2](numeric-qualifiers.md#r2), 16 |
| 33 | `[0, 13, 2, 20]` | [ADDI](numeric-qualifiers.md#p1-addi) [R13](numeric-qualifiers.md#r13), [R2](numeric-qualifiers.md#r2), 20 |
| 34 | `[0, 14, 2, 24]` | [ADDI](numeric-qualifiers.md#p1-addi) [R14](numeric-qualifiers.md#r14), [R2](numeric-qualifiers.md#r2), 24 |
| 35 | `[0, 15, 2, 28]` | [ADDI](numeric-qualifiers.md#p1-addi) [R15](numeric-qualifiers.md#r15), [R2](numeric-qualifiers.md#r2), 28 |
| 36 | `[0, 16, 2, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R16](numeric-qualifiers.md#r16), [R2](numeric-qualifiers.md#r2), 0 |
| 37 | `[25, 4, 16, 0]` | [ADDM](memory-arithmetic.md#addm) [R4](numeric-qualifiers.md#r4), [R16](numeric-qualifiers.md#r16), 0 |
| 38 | `[25, 4, 6, 0]` | [ADDM](memory-arithmetic.md#addm) [R4](numeric-qualifiers.md#r4), [R6](numeric-qualifiers.md#r6), 0 |
| 39 | `[25, 4, 7, 0]` | [ADDM](memory-arithmetic.md#addm) [R4](numeric-qualifiers.md#r4), [R7](numeric-qualifiers.md#r7), 0 |
| 40 | `[25, 4, 8, 0]` | [ADDM](memory-arithmetic.md#addm) [R4](numeric-qualifiers.md#r4), [R8](numeric-qualifiers.md#r8), 0 |
| 41 | `[25, 4, 12, 0]` | [ADDM](memory-arithmetic.md#addm) [R4](numeric-qualifiers.md#r4), [R12](numeric-qualifiers.md#r12), 0 |
| 42 | `[25, 4, 13, 0]` | [ADDM](memory-arithmetic.md#addm) [R4](numeric-qualifiers.md#r4), [R13](numeric-qualifiers.md#r13), 0 |
| 43 | `[25, 4, 14, 0]` | [ADDM](memory-arithmetic.md#addm) [R4](numeric-qualifiers.md#r4), [R14](numeric-qualifiers.md#r14), 0 |
| 44 | `[25, 4, 15, 0]` | [ADDM](memory-arithmetic.md#addm) [R4](numeric-qualifiers.md#r4), [R15](numeric-qualifiers.md#r15), 0 |
| 45 | `[16, 17, 4, 1]` | [SLLI](numeric-qualifiers.md#p1-slli) [R17](numeric-qualifiers.md#r17), [R4](numeric-qualifiers.md#r4), 1 |
| 46 | `[0, 5, 5, -1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R5](numeric-qualifiers.md#r5), [R5](numeric-qualifiers.md#r5), -1 |
| 47 | `[11, 4, 17, 4]` | [XOR](numeric-qualifiers.md#p1-xor) [R4](numeric-qualifiers.md#r4), [R17](numeric-qualifiers.md#r17), [R4](numeric-qualifiers.md#r4) |
| 48 | `[3, 5, 1, 37]` | [BR](numeric-qualifiers.md#p1-br) [R5](numeric-qualifiers.md#r5), 1, 37 |
| 49 | `[0, 4, 0, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R4](numeric-qualifiers.md#r4), [R0](numeric-qualifiers.md#r0), 0 |
| 50 | `[0, 5, 0, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R5](numeric-qualifiers.md#r5), [R0](numeric-qualifiers.md#r0), 1 |
| 51 | `[0, 6, 2, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 0 |
| 52 | `[0, 7, 0, 9]` | [ADDI](numeric-qualifiers.md#p1-addi) [R7](numeric-qualifiers.md#r7), [R0](numeric-qualifiers.md#r0), 9 |
| 53 | `[6, 8, 6, 0]` | [LW](numeric-qualifiers.md#p1-lw) [R8](numeric-qualifiers.md#r8), [R6](numeric-qualifiers.md#r6), 0 |
| 54 | `[21, 8, 8, 5]` | [MUL](numeric-qualifiers.md#p1-mul) [R8](numeric-qualifiers.md#r8), [R8](numeric-qualifiers.md#r8), [R5](numeric-qualifiers.md#r5) |
| 55 | `[20, 4, 8, 4]` | [ADD](numeric-qualifiers.md#p1-add) [R4](numeric-qualifiers.md#r4), [R8](numeric-qualifiers.md#r8), [R4](numeric-qualifiers.md#r4) |
| 56 | `[0, 5, 5, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R5](numeric-qualifiers.md#r5), [R5](numeric-qualifiers.md#r5), 1 |
| 57 | `[0, 6, 6, 4]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R6](numeric-qualifiers.md#r6), 4 |
| 58 | `[11, 9, 5, 7]` | [XOR](numeric-qualifiers.md#p1-xor) [R9](numeric-qualifiers.md#r9), [R5](numeric-qualifiers.md#r5), [R7](numeric-qualifiers.md#r7) |
| 59 | `[3, 9, 1, 53]` | [BR](numeric-qualifiers.md#p1-br) [R9](numeric-qualifiers.md#r9), 1, 53 |
| 60 | `[0, 2, 2, 32]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), 32 |
| 61 | `[5, 1]` | [JREG](numeric-qualifiers.md#p1-jreg) [R1](numeric-qualifiers.md#r1) |

</details>

### 32b-32r-30i-Lucia

<details>
<summary>One address versus streaming — 51 words, entry PC 0</summary>

| [PC](numeric-qualifiers.md#start) | [Encoded word](numeric-qualifiers.md#opcode) | [Assembly](numeric-qualifiers.md#opcode) |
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
| 12 | `[0, 6, 0, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R0](numeric-qualifiers.md#r0), 1 |
| 13 | `[3, 5, 0, 15]` | [BR](numeric-qualifiers.md#p1-br) [R5](numeric-qualifiers.md#r5), 0, 15 |
| 14 | `[0, 6, 0, 100]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R0](numeric-qualifiers.md#r0), 100 |
| 15 | `[0, 2, 2, -400]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), -400 |
| 16 | `[0, 7, 0, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R7](numeric-qualifiers.md#r7), [R0](numeric-qualifiers.md#r0), 0 |
| 17 | `[0, 8, 2, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R8](numeric-qualifiers.md#r8), [R2](numeric-qualifiers.md#r2), 0 |
| 18 | `[0, 12, 0, 99]` | [ADDI](numeric-qualifiers.md#p1-addi) [R12](numeric-qualifiers.md#r12), [R0](numeric-qualifiers.md#r0), 99 |
| 19 | `[4, 0, 23]` | [LINK](numeric-qualifiers.md#p1-link) [R0](numeric-qualifiers.md#r0), 23 |
| 20 | `[0, 7, 7, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R7](numeric-qualifiers.md#r7), [R7](numeric-qualifiers.md#r7), 1 |
| 21 | `[11, 9, 7, 6]` | [XOR](numeric-qualifiers.md#p1-xor) [R9](numeric-qualifiers.md#r9), [R7](numeric-qualifiers.md#r7), [R6](numeric-qualifiers.md#r6) |
| 22 | `[3, 9, 0, 37]` | [BR](numeric-qualifiers.md#p1-br) [R9](numeric-qualifiers.md#r9), 0, 37 |
| 23 | `[16, 13, 7, 2]` | [SLLI](numeric-qualifiers.md#p1-slli) [R13](numeric-qualifiers.md#r13), [R7](numeric-qualifiers.md#r7), 2 |
| 24 | `[20, 13, 8, 13]` | [ADD](numeric-qualifiers.md#p1-add) [R13](numeric-qualifiers.md#r13), [R8](numeric-qualifiers.md#r8), [R13](numeric-qualifiers.md#r13) |
| 25 | `[7, 7, 13, 0]` | [SW](numeric-qualifiers.md#p1-sw) [R7](numeric-qualifiers.md#r7), [R13](numeric-qualifiers.md#r13), 0 |
| 26 | `[25, 0, 13]` | [MBIND](#instructions-and-visibility) [M0](#instructions-and-visibility), [R13](numeric-qualifiers.md#r13) |
| 27 | `[0, 13, 0, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R13](numeric-qualifiers.md#r13), [R0](numeric-qualifiers.md#r0), 0 |
| 28 | `[28, 0, 4]` | [MADD](#instructions-and-visibility) [M0](#instructions-and-visibility), [R4](numeric-qualifiers.md#r4) |
| 29 | `[0, 14, 13, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R14](numeric-qualifiers.md#r14), [R13](numeric-qualifiers.md#r13), 0 |
| 30 | `[16, 13, 4, 1]` | [SLLI](numeric-qualifiers.md#p1-slli) [R13](numeric-qualifiers.md#r13), [R4](numeric-qualifiers.md#r4), 1 |
| 31 | `[11, 4, 13, 4]` | [XOR](numeric-qualifiers.md#p1-xor) [R4](numeric-qualifiers.md#r4), [R13](numeric-qualifiers.md#r13), [R4](numeric-qualifiers.md#r4) |
| 32 | `[3, 5, 1, 20]` | [BR](numeric-qualifiers.md#p1-br) [R5](numeric-qualifiers.md#r5), 1, 20 |
| 33 | `[0, 13, 14, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R13](numeric-qualifiers.md#r13), [R14](numeric-qualifiers.md#r14), 1 |
| 34 | `[17, 9, 14, 12]` | [SLTU](numeric-qualifiers.md#p1-sltu) [R9](numeric-qualifiers.md#r9), [R14](numeric-qualifiers.md#r14), [R12](numeric-qualifiers.md#r12) |
| 35 | `[3, 9, 1, 28]` | [BR](numeric-qualifiers.md#p1-br) [R9](numeric-qualifiers.md#r9), 1, 28 |
| 36 | `[4, 0, 20]` | [LINK](numeric-qualifiers.md#p1-link) [R0](numeric-qualifiers.md#r0), 20 |
| 37 | `[0, 4, 0, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R4](numeric-qualifiers.md#r4), [R0](numeric-qualifiers.md#r0), 0 |
| 38 | `[16, 6, 6, 2]` | [SLLI](numeric-qualifiers.md#p1-slli) [R6](numeric-qualifiers.md#r6), [R6](numeric-qualifiers.md#r6), 2 |
| 39 | `[0, 5, 2, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R5](numeric-qualifiers.md#r5), [R2](numeric-qualifiers.md#r2), 0 |
| 40 | `[20, 6, 5, 6]` | [ADD](numeric-qualifiers.md#p1-add) [R6](numeric-qualifiers.md#r6), [R5](numeric-qualifiers.md#r5), [R6](numeric-qualifiers.md#r6) |
| 41 | `[0, 7, 0, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R7](numeric-qualifiers.md#r7), [R0](numeric-qualifiers.md#r0), 1 |
| 42 | `[6, 8, 5, 0]` | [LW](numeric-qualifiers.md#p1-lw) [R8](numeric-qualifiers.md#r8), [R5](numeric-qualifiers.md#r5), 0 |
| 43 | `[21, 8, 8, 7]` | [MUL](numeric-qualifiers.md#p1-mul) [R8](numeric-qualifiers.md#r8), [R8](numeric-qualifiers.md#r8), [R7](numeric-qualifiers.md#r7) |
| 44 | `[20, 4, 8, 4]` | [ADD](numeric-qualifiers.md#p1-add) [R4](numeric-qualifiers.md#r4), [R8](numeric-qualifiers.md#r8), [R4](numeric-qualifiers.md#r4) |
| 45 | `[0, 5, 5, 4]` | [ADDI](numeric-qualifiers.md#p1-addi) [R5](numeric-qualifiers.md#r5), [R5](numeric-qualifiers.md#r5), 4 |
| 46 | `[0, 7, 7, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R7](numeric-qualifiers.md#r7), [R7](numeric-qualifiers.md#r7), 1 |
| 47 | `[11, 9, 5, 6]` | [XOR](numeric-qualifiers.md#p1-xor) [R9](numeric-qualifiers.md#r9), [R5](numeric-qualifiers.md#r5), [R6](numeric-qualifiers.md#r6) |
| 48 | `[3, 9, 1, 42]` | [BR](numeric-qualifiers.md#p1-br) [R9](numeric-qualifiers.md#r9), 1, 42 |
| 49 | `[0, 2, 2, 400]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), 400 |
| 50 | `[5, 1]` | [JREG](numeric-qualifiers.md#p1-jreg) [R1](numeric-qualifiers.md#r1) |

</details>

<details>
<summary>Eight simultaneous bindings — 69 words, entry PC 0</summary>

| [PC](numeric-qualifiers.md#start) | [Encoded word](numeric-qualifiers.md#opcode) | [Assembly](numeric-qualifiers.md#opcode) |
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
| 12 | `[0, 2, 2, -32]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), -32 |
| 13 | `[7, 4, 2, 0]` | [SW](numeric-qualifiers.md#p1-sw) [R4](numeric-qualifiers.md#r4), [R2](numeric-qualifiers.md#r2), 0 |
| 14 | `[0, 6, 4, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 1 |
| 15 | `[0, 7, 2, 4]` | [ADDI](numeric-qualifiers.md#p1-addi) [R7](numeric-qualifiers.md#r7), [R2](numeric-qualifiers.md#r2), 4 |
| 16 | `[7, 6, 2, 4]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 4 |
| 17 | `[0, 6, 4, 2]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 2 |
| 18 | `[0, 8, 2, 8]` | [ADDI](numeric-qualifiers.md#p1-addi) [R8](numeric-qualifiers.md#r8), [R2](numeric-qualifiers.md#r2), 8 |
| 19 | `[7, 6, 2, 8]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 8 |
| 20 | `[0, 6, 4, 3]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 3 |
| 21 | `[0, 12, 2, 12]` | [ADDI](numeric-qualifiers.md#p1-addi) [R12](numeric-qualifiers.md#r12), [R2](numeric-qualifiers.md#r2), 12 |
| 22 | `[7, 6, 2, 12]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 12 |
| 23 | `[0, 6, 4, 4]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 4 |
| 24 | `[0, 13, 2, 16]` | [ADDI](numeric-qualifiers.md#p1-addi) [R13](numeric-qualifiers.md#r13), [R2](numeric-qualifiers.md#r2), 16 |
| 25 | `[7, 6, 2, 16]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 16 |
| 26 | `[0, 6, 4, 5]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 5 |
| 27 | `[0, 14, 2, 20]` | [ADDI](numeric-qualifiers.md#p1-addi) [R14](numeric-qualifiers.md#r14), [R2](numeric-qualifiers.md#r2), 20 |
| 28 | `[7, 6, 2, 20]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 20 |
| 29 | `[0, 6, 4, 6]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 6 |
| 30 | `[0, 15, 2, 24]` | [ADDI](numeric-qualifiers.md#p1-addi) [R15](numeric-qualifiers.md#r15), [R2](numeric-qualifiers.md#r2), 24 |
| 31 | `[7, 6, 2, 24]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 24 |
| 32 | `[0, 6, 4, 7]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 7 |
| 33 | `[0, 16, 2, 28]` | [ADDI](numeric-qualifiers.md#p1-addi) [R16](numeric-qualifiers.md#r16), [R2](numeric-qualifiers.md#r2), 28 |
| 34 | `[7, 6, 2, 28]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 28 |
| 35 | `[0, 6, 2, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 0 |
| 36 | `[25, 0, 6]` | [MBIND](#instructions-and-visibility) [M0](#instructions-and-visibility), [R6](numeric-qualifiers.md#r6) |
| 37 | `[25, 1, 7]` | [MBIND](#instructions-and-visibility) [M1](#instructions-and-visibility), [R7](numeric-qualifiers.md#r7) |
| 38 | `[25, 2, 8]` | [MBIND](#instructions-and-visibility) [M2](#instructions-and-visibility), [R8](numeric-qualifiers.md#r8) |
| 39 | `[25, 3, 12]` | [MBIND](#instructions-and-visibility) [M3](#instructions-and-visibility), [R12](numeric-qualifiers.md#r12) |
| 40 | `[25, 4, 13]` | [MBIND](#instructions-and-visibility) [M4](#instructions-and-visibility), [R13](numeric-qualifiers.md#r13) |
| 41 | `[25, 5, 14]` | [MBIND](#instructions-and-visibility) [M5](#instructions-and-visibility), [R14](numeric-qualifiers.md#r14) |
| 42 | `[25, 6, 15]` | [MBIND](#instructions-and-visibility) [M6](#instructions-and-visibility), [R15](numeric-qualifiers.md#r15) |
| 43 | `[25, 7, 16]` | [MBIND](#instructions-and-visibility) [M7](#instructions-and-visibility), [R16](numeric-qualifiers.md#r16) |
| 44 | `[3, 5, 0, 57]` | [BR](numeric-qualifiers.md#p1-br) [R5](numeric-qualifiers.md#r5), 0, 57 |
| 45 | `[28, 0, 4]` | [MADD](#instructions-and-visibility) [M0](#instructions-and-visibility), [R4](numeric-qualifiers.md#r4) |
| 46 | `[28, 1, 4]` | [MADD](#instructions-and-visibility) [M1](#instructions-and-visibility), [R4](numeric-qualifiers.md#r4) |
| 47 | `[28, 2, 4]` | [MADD](#instructions-and-visibility) [M2](#instructions-and-visibility), [R4](numeric-qualifiers.md#r4) |
| 48 | `[28, 3, 4]` | [MADD](#instructions-and-visibility) [M3](#instructions-and-visibility), [R4](numeric-qualifiers.md#r4) |
| 49 | `[28, 4, 4]` | [MADD](#instructions-and-visibility) [M4](#instructions-and-visibility), [R4](numeric-qualifiers.md#r4) |
| 50 | `[28, 5, 4]` | [MADD](#instructions-and-visibility) [M5](#instructions-and-visibility), [R4](numeric-qualifiers.md#r4) |
| 51 | `[28, 6, 4]` | [MADD](#instructions-and-visibility) [M6](#instructions-and-visibility), [R4](numeric-qualifiers.md#r4) |
| 52 | `[28, 7, 4]` | [MADD](#instructions-and-visibility) [M7](#instructions-and-visibility), [R4](numeric-qualifiers.md#r4) |
| 53 | `[16, 7, 4, 1]` | [SLLI](numeric-qualifiers.md#p1-slli) [R7](numeric-qualifiers.md#r7), [R4](numeric-qualifiers.md#r4), 1 |
| 54 | `[0, 5, 5, -1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R5](numeric-qualifiers.md#r5), [R5](numeric-qualifiers.md#r5), -1 |
| 55 | `[11, 4, 7, 4]` | [XOR](numeric-qualifiers.md#p1-xor) [R4](numeric-qualifiers.md#r4), [R7](numeric-qualifiers.md#r7), [R4](numeric-qualifiers.md#r4) |
| 56 | `[3, 5, 1, 45]` | [BR](numeric-qualifiers.md#p1-br) [R5](numeric-qualifiers.md#r5), 1, 45 |
| 57 | `[0, 4, 0, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R4](numeric-qualifiers.md#r4), [R0](numeric-qualifiers.md#r0), 0 |
| 58 | `[0, 5, 0, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R5](numeric-qualifiers.md#r5), [R0](numeric-qualifiers.md#r0), 1 |
| 59 | `[0, 7, 0, 9]` | [ADDI](numeric-qualifiers.md#p1-addi) [R7](numeric-qualifiers.md#r7), [R0](numeric-qualifiers.md#r0), 9 |
| 60 | `[6, 8, 6, 0]` | [LW](numeric-qualifiers.md#p1-lw) [R8](numeric-qualifiers.md#r8), [R6](numeric-qualifiers.md#r6), 0 |
| 61 | `[21, 8, 8, 5]` | [MUL](numeric-qualifiers.md#p1-mul) [R8](numeric-qualifiers.md#r8), [R8](numeric-qualifiers.md#r8), [R5](numeric-qualifiers.md#r5) |
| 62 | `[20, 4, 8, 4]` | [ADD](numeric-qualifiers.md#p1-add) [R4](numeric-qualifiers.md#r4), [R8](numeric-qualifiers.md#r8), [R4](numeric-qualifiers.md#r4) |
| 63 | `[0, 5, 5, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R5](numeric-qualifiers.md#r5), [R5](numeric-qualifiers.md#r5), 1 |
| 64 | `[0, 6, 6, 4]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R6](numeric-qualifiers.md#r6), 4 |
| 65 | `[11, 9, 5, 7]` | [XOR](numeric-qualifiers.md#p1-xor) [R9](numeric-qualifiers.md#r9), [R5](numeric-qualifiers.md#r5), [R7](numeric-qualifiers.md#r7) |
| 66 | `[3, 9, 1, 60]` | [BR](numeric-qualifiers.md#p1-br) [R9](numeric-qualifiers.md#r9), 1, 60 |
| 67 | `[0, 2, 2, 32]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), 32 |
| 68 | `[5, 1]` | [JREG](numeric-qualifiers.md#p1-jreg) [R1](numeric-qualifiers.md#r1) |

</details>

### 32b-32r-30i-Clara

<details>
<summary>One address versus streaming — 52 words, entry PC 0</summary>

| [PC](numeric-qualifiers.md#start) | [Encoded word](numeric-qualifiers.md#opcode) | [Assembly](numeric-qualifiers.md#opcode) |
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
| 12 | `[0, 6, 0, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R0](numeric-qualifiers.md#r0), 1 |
| 13 | `[3, 5, 0, 15]` | [BR](numeric-qualifiers.md#p1-br) [R5](numeric-qualifiers.md#r5), 0, 15 |
| 14 | `[0, 6, 0, 100]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R0](numeric-qualifiers.md#r0), 100 |
| 15 | `[0, 2, 2, -400]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), -400 |
| 16 | `[0, 7, 0, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R7](numeric-qualifiers.md#r7), [R0](numeric-qualifiers.md#r0), 0 |
| 17 | `[0, 8, 2, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R8](numeric-qualifiers.md#r8), [R2](numeric-qualifiers.md#r2), 0 |
| 18 | `[0, 12, 0, 99]` | [ADDI](numeric-qualifiers.md#p1-addi) [R12](numeric-qualifiers.md#r12), [R0](numeric-qualifiers.md#r0), 99 |
| 19 | `[4, 0, 24]` | [LINK](numeric-qualifiers.md#p1-link) [R0](numeric-qualifiers.md#r0), 24 |
| 20 | `[29, 0]` | [MFLUSH](#instructions-and-visibility) [M0](#instructions-and-visibility) |
| 21 | `[0, 7, 7, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R7](numeric-qualifiers.md#r7), [R7](numeric-qualifiers.md#r7), 1 |
| 22 | `[11, 9, 7, 6]` | [XOR](numeric-qualifiers.md#p1-xor) [R9](numeric-qualifiers.md#r9), [R7](numeric-qualifiers.md#r7), [R6](numeric-qualifiers.md#r6) |
| 23 | `[3, 9, 0, 38]` | [BR](numeric-qualifiers.md#p1-br) [R9](numeric-qualifiers.md#r9), 0, 38 |
| 24 | `[16, 13, 7, 2]` | [SLLI](numeric-qualifiers.md#p1-slli) [R13](numeric-qualifiers.md#r13), [R7](numeric-qualifiers.md#r7), 2 |
| 25 | `[20, 13, 8, 13]` | [ADD](numeric-qualifiers.md#p1-add) [R13](numeric-qualifiers.md#r13), [R8](numeric-qualifiers.md#r8), [R13](numeric-qualifiers.md#r13) |
| 26 | `[7, 7, 13, 0]` | [SW](numeric-qualifiers.md#p1-sw) [R7](numeric-qualifiers.md#r7), [R13](numeric-qualifiers.md#r13), 0 |
| 27 | `[25, 0, 13]` | [MBIND](#instructions-and-visibility) [M0](#instructions-and-visibility), [R13](numeric-qualifiers.md#r13) |
| 28 | `[0, 13, 0, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R13](numeric-qualifiers.md#r13), [R0](numeric-qualifiers.md#r0), 0 |
| 29 | `[28, 0, 4]` | [MADD](#instructions-and-visibility) [M0](#instructions-and-visibility), [R4](numeric-qualifiers.md#r4) |
| 30 | `[0, 14, 13, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R14](numeric-qualifiers.md#r14), [R13](numeric-qualifiers.md#r13), 0 |
| 31 | `[16, 13, 4, 1]` | [SLLI](numeric-qualifiers.md#p1-slli) [R13](numeric-qualifiers.md#r13), [R4](numeric-qualifiers.md#r4), 1 |
| 32 | `[11, 4, 13, 4]` | [XOR](numeric-qualifiers.md#p1-xor) [R4](numeric-qualifiers.md#r4), [R13](numeric-qualifiers.md#r13), [R4](numeric-qualifiers.md#r4) |
| 33 | `[3, 5, 1, 20]` | [BR](numeric-qualifiers.md#p1-br) [R5](numeric-qualifiers.md#r5), 1, 20 |
| 34 | `[0, 13, 14, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R13](numeric-qualifiers.md#r13), [R14](numeric-qualifiers.md#r14), 1 |
| 35 | `[17, 9, 14, 12]` | [SLTU](numeric-qualifiers.md#p1-sltu) [R9](numeric-qualifiers.md#r9), [R14](numeric-qualifiers.md#r14), [R12](numeric-qualifiers.md#r12) |
| 36 | `[3, 9, 1, 29]` | [BR](numeric-qualifiers.md#p1-br) [R9](numeric-qualifiers.md#r9), 1, 29 |
| 37 | `[4, 0, 20]` | [LINK](numeric-qualifiers.md#p1-link) [R0](numeric-qualifiers.md#r0), 20 |
| 38 | `[0, 4, 0, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R4](numeric-qualifiers.md#r4), [R0](numeric-qualifiers.md#r0), 0 |
| 39 | `[16, 6, 6, 2]` | [SLLI](numeric-qualifiers.md#p1-slli) [R6](numeric-qualifiers.md#r6), [R6](numeric-qualifiers.md#r6), 2 |
| 40 | `[0, 5, 2, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R5](numeric-qualifiers.md#r5), [R2](numeric-qualifiers.md#r2), 0 |
| 41 | `[20, 6, 5, 6]` | [ADD](numeric-qualifiers.md#p1-add) [R6](numeric-qualifiers.md#r6), [R5](numeric-qualifiers.md#r5), [R6](numeric-qualifiers.md#r6) |
| 42 | `[0, 7, 0, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R7](numeric-qualifiers.md#r7), [R0](numeric-qualifiers.md#r0), 1 |
| 43 | `[6, 8, 5, 0]` | [LW](numeric-qualifiers.md#p1-lw) [R8](numeric-qualifiers.md#r8), [R5](numeric-qualifiers.md#r5), 0 |
| 44 | `[21, 8, 8, 7]` | [MUL](numeric-qualifiers.md#p1-mul) [R8](numeric-qualifiers.md#r8), [R8](numeric-qualifiers.md#r8), [R7](numeric-qualifiers.md#r7) |
| 45 | `[20, 4, 8, 4]` | [ADD](numeric-qualifiers.md#p1-add) [R4](numeric-qualifiers.md#r4), [R8](numeric-qualifiers.md#r8), [R4](numeric-qualifiers.md#r4) |
| 46 | `[0, 5, 5, 4]` | [ADDI](numeric-qualifiers.md#p1-addi) [R5](numeric-qualifiers.md#r5), [R5](numeric-qualifiers.md#r5), 4 |
| 47 | `[0, 7, 7, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R7](numeric-qualifiers.md#r7), [R7](numeric-qualifiers.md#r7), 1 |
| 48 | `[11, 9, 5, 6]` | [XOR](numeric-qualifiers.md#p1-xor) [R9](numeric-qualifiers.md#r9), [R5](numeric-qualifiers.md#r5), [R6](numeric-qualifiers.md#r6) |
| 49 | `[3, 9, 1, 43]` | [BR](numeric-qualifiers.md#p1-br) [R9](numeric-qualifiers.md#r9), 1, 43 |
| 50 | `[0, 2, 2, 400]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), 400 |
| 51 | `[5, 1]` | [JREG](numeric-qualifiers.md#p1-jreg) [R1](numeric-qualifiers.md#r1) |

</details>

<details>
<summary>Eight simultaneous bindings — 77 words, entry PC 0</summary>

| [PC](numeric-qualifiers.md#start) | [Encoded word](numeric-qualifiers.md#opcode) | [Assembly](numeric-qualifiers.md#opcode) |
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
| 12 | `[0, 2, 2, -32]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), -32 |
| 13 | `[7, 4, 2, 0]` | [SW](numeric-qualifiers.md#p1-sw) [R4](numeric-qualifiers.md#r4), [R2](numeric-qualifiers.md#r2), 0 |
| 14 | `[0, 6, 4, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 1 |
| 15 | `[0, 7, 2, 4]` | [ADDI](numeric-qualifiers.md#p1-addi) [R7](numeric-qualifiers.md#r7), [R2](numeric-qualifiers.md#r2), 4 |
| 16 | `[7, 6, 2, 4]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 4 |
| 17 | `[0, 6, 4, 2]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 2 |
| 18 | `[0, 8, 2, 8]` | [ADDI](numeric-qualifiers.md#p1-addi) [R8](numeric-qualifiers.md#r8), [R2](numeric-qualifiers.md#r2), 8 |
| 19 | `[7, 6, 2, 8]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 8 |
| 20 | `[0, 6, 4, 3]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 3 |
| 21 | `[0, 12, 2, 12]` | [ADDI](numeric-qualifiers.md#p1-addi) [R12](numeric-qualifiers.md#r12), [R2](numeric-qualifiers.md#r2), 12 |
| 22 | `[7, 6, 2, 12]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 12 |
| 23 | `[0, 6, 4, 4]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 4 |
| 24 | `[0, 13, 2, 16]` | [ADDI](numeric-qualifiers.md#p1-addi) [R13](numeric-qualifiers.md#r13), [R2](numeric-qualifiers.md#r2), 16 |
| 25 | `[7, 6, 2, 16]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 16 |
| 26 | `[0, 6, 4, 5]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 5 |
| 27 | `[0, 14, 2, 20]` | [ADDI](numeric-qualifiers.md#p1-addi) [R14](numeric-qualifiers.md#r14), [R2](numeric-qualifiers.md#r2), 20 |
| 28 | `[7, 6, 2, 20]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 20 |
| 29 | `[0, 6, 4, 6]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 6 |
| 30 | `[0, 15, 2, 24]` | [ADDI](numeric-qualifiers.md#p1-addi) [R15](numeric-qualifiers.md#r15), [R2](numeric-qualifiers.md#r2), 24 |
| 31 | `[7, 6, 2, 24]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 24 |
| 32 | `[0, 6, 4, 7]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R4](numeric-qualifiers.md#r4), 7 |
| 33 | `[0, 16, 2, 28]` | [ADDI](numeric-qualifiers.md#p1-addi) [R16](numeric-qualifiers.md#r16), [R2](numeric-qualifiers.md#r2), 28 |
| 34 | `[7, 6, 2, 28]` | [SW](numeric-qualifiers.md#p1-sw) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 28 |
| 35 | `[0, 6, 2, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R2](numeric-qualifiers.md#r2), 0 |
| 36 | `[25, 0, 6]` | [MBIND](#instructions-and-visibility) [M0](#instructions-and-visibility), [R6](numeric-qualifiers.md#r6) |
| 37 | `[25, 1, 7]` | [MBIND](#instructions-and-visibility) [M1](#instructions-and-visibility), [R7](numeric-qualifiers.md#r7) |
| 38 | `[25, 2, 8]` | [MBIND](#instructions-and-visibility) [M2](#instructions-and-visibility), [R8](numeric-qualifiers.md#r8) |
| 39 | `[25, 3, 12]` | [MBIND](#instructions-and-visibility) [M3](#instructions-and-visibility), [R12](numeric-qualifiers.md#r12) |
| 40 | `[25, 4, 13]` | [MBIND](#instructions-and-visibility) [M4](#instructions-and-visibility), [R13](numeric-qualifiers.md#r13) |
| 41 | `[25, 5, 14]` | [MBIND](#instructions-and-visibility) [M5](#instructions-and-visibility), [R14](numeric-qualifiers.md#r14) |
| 42 | `[25, 6, 15]` | [MBIND](#instructions-and-visibility) [M6](#instructions-and-visibility), [R15](numeric-qualifiers.md#r15) |
| 43 | `[25, 7, 16]` | [MBIND](#instructions-and-visibility) [M7](#instructions-and-visibility), [R16](numeric-qualifiers.md#r16) |
| 44 | `[3, 5, 0, 57]` | [BR](numeric-qualifiers.md#p1-br) [R5](numeric-qualifiers.md#r5), 0, 57 |
| 45 | `[28, 0, 4]` | [MADD](#instructions-and-visibility) [M0](#instructions-and-visibility), [R4](numeric-qualifiers.md#r4) |
| 46 | `[28, 1, 4]` | [MADD](#instructions-and-visibility) [M1](#instructions-and-visibility), [R4](numeric-qualifiers.md#r4) |
| 47 | `[28, 2, 4]` | [MADD](#instructions-and-visibility) [M2](#instructions-and-visibility), [R4](numeric-qualifiers.md#r4) |
| 48 | `[28, 3, 4]` | [MADD](#instructions-and-visibility) [M3](#instructions-and-visibility), [R4](numeric-qualifiers.md#r4) |
| 49 | `[28, 4, 4]` | [MADD](#instructions-and-visibility) [M4](#instructions-and-visibility), [R4](numeric-qualifiers.md#r4) |
| 50 | `[28, 5, 4]` | [MADD](#instructions-and-visibility) [M5](#instructions-and-visibility), [R4](numeric-qualifiers.md#r4) |
| 51 | `[28, 6, 4]` | [MADD](#instructions-and-visibility) [M6](#instructions-and-visibility), [R4](numeric-qualifiers.md#r4) |
| 52 | `[28, 7, 4]` | [MADD](#instructions-and-visibility) [M7](#instructions-and-visibility), [R4](numeric-qualifiers.md#r4) |
| 53 | `[16, 7, 4, 1]` | [SLLI](numeric-qualifiers.md#p1-slli) [R7](numeric-qualifiers.md#r7), [R4](numeric-qualifiers.md#r4), 1 |
| 54 | `[0, 5, 5, -1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R5](numeric-qualifiers.md#r5), [R5](numeric-qualifiers.md#r5), -1 |
| 55 | `[11, 4, 7, 4]` | [XOR](numeric-qualifiers.md#p1-xor) [R4](numeric-qualifiers.md#r4), [R7](numeric-qualifiers.md#r7), [R4](numeric-qualifiers.md#r4) |
| 56 | `[3, 5, 1, 45]` | [BR](numeric-qualifiers.md#p1-br) [R5](numeric-qualifiers.md#r5), 1, 45 |
| 57 | `[29, 0]` | [MFLUSH](#instructions-and-visibility) [M0](#instructions-and-visibility) |
| 58 | `[29, 1]` | [MFLUSH](#instructions-and-visibility) [M1](#instructions-and-visibility) |
| 59 | `[29, 2]` | [MFLUSH](#instructions-and-visibility) [M2](#instructions-and-visibility) |
| 60 | `[29, 3]` | [MFLUSH](#instructions-and-visibility) [M3](#instructions-and-visibility) |
| 61 | `[29, 4]` | [MFLUSH](#instructions-and-visibility) [M4](#instructions-and-visibility) |
| 62 | `[29, 5]` | [MFLUSH](#instructions-and-visibility) [M5](#instructions-and-visibility) |
| 63 | `[29, 6]` | [MFLUSH](#instructions-and-visibility) [M6](#instructions-and-visibility) |
| 64 | `[29, 7]` | [MFLUSH](#instructions-and-visibility) [M7](#instructions-and-visibility) |
| 65 | `[0, 4, 0, 0]` | [ADDI](numeric-qualifiers.md#p1-addi) [R4](numeric-qualifiers.md#r4), [R0](numeric-qualifiers.md#r0), 0 |
| 66 | `[0, 5, 0, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R5](numeric-qualifiers.md#r5), [R0](numeric-qualifiers.md#r0), 1 |
| 67 | `[0, 7, 0, 9]` | [ADDI](numeric-qualifiers.md#p1-addi) [R7](numeric-qualifiers.md#r7), [R0](numeric-qualifiers.md#r0), 9 |
| 68 | `[6, 8, 6, 0]` | [LW](numeric-qualifiers.md#p1-lw) [R8](numeric-qualifiers.md#r8), [R6](numeric-qualifiers.md#r6), 0 |
| 69 | `[21, 8, 8, 5]` | [MUL](numeric-qualifiers.md#p1-mul) [R8](numeric-qualifiers.md#r8), [R8](numeric-qualifiers.md#r8), [R5](numeric-qualifiers.md#r5) |
| 70 | `[20, 4, 8, 4]` | [ADD](numeric-qualifiers.md#p1-add) [R4](numeric-qualifiers.md#r4), [R8](numeric-qualifiers.md#r8), [R4](numeric-qualifiers.md#r4) |
| 71 | `[0, 5, 5, 1]` | [ADDI](numeric-qualifiers.md#p1-addi) [R5](numeric-qualifiers.md#r5), [R5](numeric-qualifiers.md#r5), 1 |
| 72 | `[0, 6, 6, 4]` | [ADDI](numeric-qualifiers.md#p1-addi) [R6](numeric-qualifiers.md#r6), [R6](numeric-qualifiers.md#r6), 4 |
| 73 | `[11, 9, 5, 7]` | [XOR](numeric-qualifiers.md#p1-xor) [R9](numeric-qualifiers.md#r9), [R5](numeric-qualifiers.md#r5), [R7](numeric-qualifiers.md#r7) |
| 74 | `[3, 9, 1, 68]` | [BR](numeric-qualifiers.md#p1-br) [R9](numeric-qualifiers.md#r9), 1, 68 |
| 75 | `[0, 2, 2, 32]` | [ADDI](numeric-qualifiers.md#p1-addi) [R2](numeric-qualifiers.md#r2), [R2](numeric-qualifiers.md#r2), 32 |
| 76 | `[5, 1]` | [JREG](numeric-qualifiers.md#p1-jreg) [R1](numeric-qualifiers.md#r1) |

</details>
