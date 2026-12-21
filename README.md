# Processor

[Open the current processor ranking, instruction sets and compiled C programs](docs/RESULTS.md).

The generator combines the [instruction families](c-search.json), [compact instruction families](c-search-power.json), register budgets, device interfaces, RAM sizes and operand strategies in the [matrix](matrix.json). It compiles every registered C program for each distinct machine and checks every runnable input against its expected peripheral transactions. A candidate qualifies only when every case passes. The [Boolean suite](suite.json) also runs on the independent [word-logic grid](parameters.json).

## Run the experiment

From the repository root, with Python 3.11+ and clang-19 installed:

```sh
python3 -B matrix.py
```

Add each architecture idea to the generator and its parameters. Register new C sources and input/output cases in the matrix or a listed grid. The command replaces [the report](docs/RESULTS.md) and the detailed local snapshot at `files/matrix/latest.jsonl.gz`. Use `python3 -B matrix.py --watch` for automatic execution on saved input changes. The workstation uses the [user service](processor-matrix.service). Run the automated checks with `python3 -B -m unittest -q`.

## Reading the results

- A processor name gives word width in bits, writable register count, instruction count and a name. Read the RAM size, operand strategy and device columns alongside it. One byte is eight bits.
- A register stores a processor word. R0 reads as zero. R1 holds the return address. R2 starts at the end of RAM and tracks the stack. R3 and available R22–R31 preserve values across calls. R4–R8 and R12–R14 hold arguments and temporary values, R4–R5 can hold return values. R9–R11 are compiler scratch registers. R15–R21 hold caller-saved temporary values. R32, when present, is writable and has no compiler assignment. Each processor implements R0 through the writable count shown. PC is a separate program counter holding the next instruction address.
- Register operands use local storage. Direct arithmetic can update an aligned memory word. Address and retained strategies add eight slots M0–M7 holding preloaded addresses. Retained slots can also hold a modified word until writeback. All [instructions and operand meanings](docs/instructions.md) are indexed by mnemonic. Each processor assigns its own numeric opcodes.
- MMIO reads two words at byte addresses 4096 and 4100 and writes the result at 4104. Explicit ports use port numbers 0, 1 and 2. An input case specifies the two values and expected output.
- Entry PC is the address where execution begins. Stored words count logical instruction records in a program. Executed instructions count all visits across its input cases, including repeated loop iterations. Modeled cycles estimate clock ticks from the listed instruction and device costs. Equal cycle counts share a rank. Physical delay, energy and transistor counts require separate implementation measurements.
