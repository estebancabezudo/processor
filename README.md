# Processor

## Full qualification matrix

Run `python3 -B matrix.py` from this directory with Python 3.11+ and Clang 19. The [matrix configuration](matrix.json) combines the listed instruction grids, register budgets, memory capacities and operand strategies. Every distinct supported processor is checked against every registered C workload and every compiled program runs every input case, including cases after an earlier failure. A new C source under `examples/` requires expected outputs in a listed grid or the matrix configuration. The [Boolean suite](suite.json) also runs on the C processors and on its original [primitive machines](parameters.json).

For automatic local execution run `python3 -B matrix.py --watch`. On the project workstation, `systemctl --user enable --now "$PWD/processor-matrix.service"` starts the monitor for the user session. The monitor groups nearby saves and reruns the entire matrix when Python, JSON, C, header or SystemVerilog inputs change. It skips generated evidence under `files/`. A configuration error preserves the previous complete result. The historical search commands below also launch full qualification before producing their focused output.

The latest local evidence is `files/matrix/latest.jsonl.gz`. Read it with `gzip -dc`. It contains the tested inputs and expected outputs, exact processor definitions, compiled images, individual outcomes and eligible rankings for each [clock model](#clock-cycle-scoring). A program record is shared by all outcomes citing its content identifier. The candidate key includes the grid, RAM capacity and operand strategy. For the verified run, see the [coverage and results](docs/verification/full-matrix.md).

[Eight preloaded memory operands: comparison with registers and direct RAM addition](docs/verification/bound-words.md)

[Direct memory arithmetic versus register arithmetic: matched C programs, RAM traffic and cycles](docs/verification/memory-arithmetic.md)

[Historical three-workload ranking and compiled listings for its four qualifying processors](docs/verification/numeric-qualifiers.md)

[Instruction descriptions and register roles](docs/verification/numeric-qualifiers.md#instruction-and-register-reference) · [Report checklist](DOCUMENTATION.md)

[How to read the results: terms, units and a worked example](docs/verification/numeric-qualifiers.md#how-to-read-this-report)

[Historical 16-processor power catalogue: ISA, compiled C listings and instruction counts](docs/verification/generated-c-processors.md)

The primary search compares **generated processors executing compiled C**. A candidate qualifies only after the compiler emits a program using its declared ISA and register budget and its emulator produces the required results and peripheral transactions for every configured workload. Record rejected models for diagnosis and exclude them from the ranking.

## Reproduce the historical C search

From the repository root with Python 3.11+ and Clang 19:

```sh
mkdir -p files/c-search
python3 c_search.py c-search.json > files/c-search/results.json
```

The [grid](c-search.json) defines the optional instruction catalogue, writable register counts, I/O interfaces and C workloads with expected results. The current device contract reads two unsigned words and writes one. Use paths relative to the grid for additional C sources following the entry points and I/O contract in [power.c](examples/power.c). The C compiler uses a shared Clang front end and a separate lowering step for each generated ISA. Inspect each result's ISA array (index = opcode), entry address and numeric instruction listing. The emulator decodes each word through that candidate's table. Multiplication can lower to a target-side shift-and-add loop when ADD and three scratch registers are available. An unsupported lowering, failed execution or wrong I/O trace disqualifies the candidate. Missing tools are experiment setup errors.

### Historical three-workload search and qualification

The historical grid generates 384 machines (6 register budgets × 32 optional ISA subsets × 2 I/O interfaces). Budgets range over 8, 11, 16, 21, 24 and 32 writable registers. Five independently optional operations are ADD, MUL, MULH (signed high product), DIVU and REMU. Twelve common bitwise, compare, shift and subtract extensions supplement the original eight base operations. Edit the fixed and optional sets to explore different families. The ABI and application precision in this experiment remain 32 bits. Front-end output is reused only for the same source and interface. The grid limit is 400. Screening stops each candidate at its first failure.

| Mandatory workload in order | Cases per candidate | Candidates passing this stage and all earlier stages |
|---|---:|---:|
| [Power and peripheral I/O](examples/power.c) | 6 | 272 |
| [C11 expression operators](examples/operators.c) | 13 | 24 |
| [Signed wide integers and floating point](examples/numeric.c) | 13 | 4 |

**Four candidates qualified.** All use the 32-register budget. Both I/O interfaces qualified with and without native low-word MUL. Each qualifier provides MULH. Of the 24 machines entering the numeric stage, 16 exceeded their compiler register budget and four lacked a lowering for MULH. These failures describe this compiler and grid. The search did not test budgets between 24 and 32.

Clang now compiles the [integer-only numerical runtime](numeric_runtime.c) into the target program when it emits a call to one of the six supported helpers. The linker uses the RV32 ILP32 soft-float register convention. The runtime implements signed multiword division, unsigned integer to binary32 conversion, binary32 division, binary32 to binary64 extension, binary64 addition and binary64 to unsigned integer conversion. Every expanded instruction, call, return and stack access is executed and charged on the candidate. Floating-point rounding is nearest, ties to even. Floating-point exception flags and alternate rounding modes are outside the runtime contract. The [three-workload catalogue](docs/verification/numeric-qualifiers.md) records exact instruction listings, per-workload costs and the MUL latency crossover for the complete suite.

The operator probe covers the C11 expression operator families, including all compound assignments, prefix/postfix increments and decrements, address and indirection, subscripts, calls, member access, cast, comma, conditional, and short-circuit logic. It also uses a compound literal, generic selection, sizeof and alignment. Inputs vary at runtime. Some source operations are resolved or combined during compilation. The separate numeric probe exercises signed 64-bit and float/double expressions with bounded, defined inputs. The pinned outputs were cross-checked using host GCC. This is an executable freestanding benchmark contract. Exhaustive type combinations, library services, concurrency and all possible C programs are outside its evidence. [WG14 expression specification, section 6.5](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf)

### Clock-cycle scoring

Eligibility always comes first. Among eligible candidates each clock model ranks ascending total **modeled cycles** across the same required cases, then stored program words. The technical design key breaks exact ties reproducibly. Each completed workload records its dynamic opcode histogram, peripheral transfers and cycle estimates. For a model, sum each opcode execution count times its latency, then add the peripheral wait cycles per transfer. The model assumes serial execution without pipeline overlap or cache effects. Unspecified opcodes take one cycle. The primary `sequential` scenario assigns 32 cycles to native multiply, high multiply, divide and remainder, two cycles to each load/store and two extra cycles per peripheral transaction. The alternate `single_cycle` scenario charges one cycle per instruction with immediate I/O. These are editable hypotheses. Cycle counts times the candidate's clock period give execution time. Clock period, transistor cost and energy still need independent physical evidence.

The following sensitivity check uses the six power cases alone. Both machines have 21 writable registers and memory-mapped I/O; their instruction sets differ only in native MUL. All costs except MUL use the sequential profile.

| Implementation | Executed instructions | Stored words | Cycles if MUL takes 32 clocks | Cycles if MUL takes 33 clocks |
|---|---:|---:|---:|---:|
| Native MUL | 244 | 28 | 1,438 | 1,474 |
| Shift-and-add in the program | 1,374 | 46 | 1,452 | 1,452 |

The native program executes MUL 36 times. Its cycle cost is 286 + 36 times the MUL latency. The crossover is between 32 and 33 clocks at the same clock frequency. These measurements describe the power workload alone. The full-suite crossover for the qualifying 32-register MMIO pair occurs between 51 and 52 clocks per MUL.

### Hardware control contract

Only hardwired control is admitted. `python3 hardwired.py c-search.json CANDIDATE_ID` emits that machine's combinational SystemVerilog decoder and result logic. Copy the [friendly candidate ID](docs/verification/numeric-qualifiers.md#candidate-id) from a result row, for example `32b-32r-25i-Virginia`. The decoder also accepts the historical identifier in the JSON field `design_key`. Friendly IDs are scoped to a grid; use the technical key across experiments with different fixed instruction sets. The block maps an opcode directly to register writeback, next PC and bus controls. It has no microinstruction store or microprogram counter. Register values, decoded operand fields, program fetch, register storage and bus responses are supplied externally. A visible software multiplication loop is charged instruction by instruction. The emitter provides a combinational realization, while the alternative multicycle cost assumptions model possible hardwired schedules. The latter have not been implemented or timed in RTL.

The [original grid](c-search-power.json) reproduces the historical six-case power experiment. Its default one-cycle profile retains the original instruction-count ordering. The older Boolean experiment below supplies operation-level evidence.

## Boolean experiment: three stages

From this directory, use new output paths on each run:

```sh
mkdir -p files/demo
python3 processor.py combine parameters.json files/demo/configs.jsonl
python3 processor.py build files/demo/configs.jsonl files/demo/processors.jsonl
python3 processor.py test files/demo/processors.jsonl suite.json files/demo/results.json
```

1. **combine** reads the editable parameter grid and writes one configuration per line. For each combination of word width, register count and total instruction count, it enumerates every unordered subset of eligible operations. It estimates the number of candidates and enforces the configured limit before enumeration.
2. **build** accepts those lines or a single hand-written configuration such as `{"word_bits":8,"registers":1,"operations":[6,8]}`. Each resulting machine is a self-contained JSON record giving its width, registers, model version and opcode mapping. You can retain and test it independently.
3. **test** loads the machines and a separate workload specification. It synthesizes a program for each named target, emulates it and ranks machines within each parameter combination. Filter the ranking on `eligible` before promotion. Programs and ISA descriptions are included for all tied best candidates. Rows that solve only part of the suite remain visible. Replace the suite without regenerating the machines.

## The first model

Each supported data operation applies a four-row Boolean truth table independently to each bit of two words. A truth signature is a number from 0 to 15. Its bit at index `a + 2*b` specifies the result on the single-bit inputs a and b. This permits unnamed operations. The initial catalogue has six signatures; the example targets intersection (8), union (14) and XOR (6).

`STOP` counts as an instruction and returns a selected word. Thus an ISA of size three exposes two data operations plus STOP. The emulator starts at the first instruction with zeroed registers. Sources 0–3 are input A, input B, constant zero and the all-ones word. Sources 4 and above are general registers. There is no implicit accumulator. Each program word is a logical tuple `[opcode, destination_register, left_source, right_source]`; STOP uses only left_source. The program advances sequentially. The external input ports, constants, register selection and stopping mechanism will need physical cost accounting later.

For this model, breadth-first synthesis evaluates all four possible bit-input rows simultaneously. The state is the ordered contents of every register as a truth signature. With sufficient budget this finds shortest programs under the configured instruction-depth bound. A visited-state limit prevents unbounded memory growth; the report marks affected candidates. `max_operations` excludes STOP; executed word counts include it. Concrete word executions are checked against a separate scalar oracle. Logical words are not encoded bytes, clocks or transistors.

## Reading an experiment

The included grid generates 168 machines in 16 parameter combinations. For eight bits, one register and three instructions, four of the 15 ISA choices solve all three targets. The best two tie at eight executed program words in total: STOP plus signatures (6,8) or (6,14). A tie preserves both candidates. With eight bits, one register and two instructions, none qualify for this suite and budget. Different workloads can give different answers.

Results rank solved tasks first, then total executed words for the solved tasks. This is a transparent screening rule for the first Boolean suite. Across widths, future comparisons must hold application precision and work fixed. This first emulator demonstrates combinational word computation. General-purpose execution, memory, control flow, peripherals, interrupts and a high-level compiler are future model extensions.

## Physical stage

Keep each selected logical model and its tests as the contract for multiple competing physical realizations. Explore direct transistor networks, pass-transistor logic and other circuit families alongside gate-based designs. Require logical equivalence and electrical validation (including signal levels, loading and restoration) before pricing a realization. Later comparisons must account for delay, energy, performance per transistor and per currency unit, component costs and variety, solder joints, board area, routing, assembly, diagnosis, modularity and repairability. Unknown costs stay unknown; a gate count is not a physical measurement.

Run `python3 -m unittest -v` for focused checks. Generated results stay under the ignored files directory.

## Compiling C and comparing peripheral interfaces

A separate experimental Control32 model compiles a freestanding C example with Clang 19 and executes it with a simulated peripheral. Run `python3 control32.py 3 5 --io mmio --listing` or select `--io ports`. The [worked comparison](docs/verification/top-ten.md#running-a-c-program-with-a-peripheral) includes the ISA, generated instructions, measured program lengths and planned readiness-protocol experiments. The Boolean screening tool still requires only Python. Running the Control32 tests also requires clang-19 on PATH.
