# Processor

Build the logical machine first. Compare realizations in transistors only after a candidate passes its computational contract. Python 3.11+ and its standard library suffice.

## Three stages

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
