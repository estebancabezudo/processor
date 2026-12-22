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

## Hardware generation and comparison

The [hardware generator](hardware.py) specializes a synthesizable SystemVerilog core for every qualifying ISA and every pair of hardware parameters in the [matrix](matrix.json). The core includes the register bank, program counter, instruction decoder, operand bank where applicable, arithmetic and sequencing. Compiled instruction tuples arrive on a fixed external instruction bus. Program storage, data RAM and peripherals are external and ready immediately. Reset supplies the compiler entry address.

The data adder handles ADD and ADDI. A shared implementation also computes load/store effective addresses on that adder. A dedicated implementation uses a separate full-width address adder. A narrow data adder processes one slice per clock and keeps its partial result, phase and carry. Memory-word updates, subtraction and PC increment retain their own arithmetic. Synthesis may merge equivalent circuitry. Yosys maps the complete core to its generic logic and flip-flop library. The longest combinational path is counted in logic levels.

The matrix requires Icarus Verilog (iverilog and vvp) and Yosys on PATH or under files/tools/usr/bin. The published comparison uses Icarus Verilog 12.0 and Yosys 0.52 with the same flattened, generic-cell synthesis recipe for every core. Each logic gate, multiplexer or flip-flop counts as one cell regardless of physical size. All variants use the same 32-bit operands and external memory timing. The [testbench](hardware_tb.sv) runs identical numeric images across hardware variants. It checks every external RAM write, the ordered device transfers, return and retired instruction count against the software model. Runtime includes instruction replay and adder slicing. [Current hardware results](docs/RESULTS.md#hardware-comparison).

To export the exact RTL of a ranked implementation, run this from the repository root. The example selects the first qualifying processor in the sequential timing model. Change the key, slice width and shared-address choice to inspect another row.

```python
import gzip
import json
from pathlib import Path
from hardware import core

with gzip.open("files/matrix/latest.jsonl.gz", "rt") as source:
    records = [json.loads(line) for line in source]
summary = next(row for row in records if row["type"] == "summary")
key = summary["rankings"]["sequential"][0][1]
cpu = next(row["cpu"] for row in records if row["type"] == "candidate" and row["cpu"]["key"] == key)
Path("files/matrix/core.sv").write_text(core(cpu, width=8, shared=True, divider="iterative32"))
```

## Divider implementations

The [matrix](matrix.json) crosses the adder choices with two unsigned divider implementations for every eligible machine exposing [DIVU](docs/instructions.md#op-divu) or [REMU](docs/instructions.md#op-remu). Both execute the same compiled program. The combinational unit completes either instruction in one clock. The iterative32 unit computes one quotient bit per clock, reusing a subtractor and storing the partial quotient and remainder. The register file and instruction address stay fixed until the 32nd clock. A zero divisor produces an all-ones quotient or the original dividend as the remainder. The generic cell counts include the iteration counter, temporary registers, selection logic and routing gates. [Compare all complete cores](docs/RESULTS.md#hardware-comparison).

Read a matched comparison by holding processor, RAM, data-adder width and address adder fixed. If the program executes the two division instructions a combined N times, the iterative implementation should take exactly 31 × N additional clock cycles. Compare the complete core's cell count and cycles × logic depth to determine whether the longer instruction pays off at the application level.

## Native word widths

The inclusive [word-width interval](parameters.json) selects every integer from 4 through 64 for the common matrix. The Boolean machines have native registers of the selected width and exercise their most significant bit. Each C grid also queries the backend for each requested width. Control32 currently accepts 32-bit native words. Other widths are recorded as backend rejections before compilation. [Coverage by width](docs/RESULTS.md#native-word-widths) shows which designs ran.

For comparisons of narrow cores targeting commodity byte memory, hold usable RAM capacity and the external 8-bit data bus fixed. Count transfers for the same input, result and representation on every design. A 5-bit sample in an 8-bit RAM location uses one byte on either a 5-bit or an 8-bit core; eight tightly packed samples use five bytes on either. Account for packing, control and peripheral traffic when comparing energy per completed task. The current Control32 model addresses bytes but transfers 32-bit words and does not measure electrical energy.

The native Boolean tests check the low W bits of each input at width W. These tests establish native bitwise behavior. An application-level efficiency comparison additionally requires the same data precision, output, external transactions and service rate at every width, including multiword work when a value spans registers.

## Address and memory organizations

The [matrix input](matrix.json) selects dedicated address storage or pointers split into native general registers, independently of a physical RAM word/bus of eight bits or the same width as the core. The [interface simulator](addressing.py) runs all choices at each native width and usable RAM capacity. Native 8-bit RAM and the byte option coincide at width eight and serve as a control. Physical capacity rounds up to complete words and padding is reported separately.

All interfaces scan identical byte arrays, update identical sparse byte offsets, and read a second stream of densely packed fixed-width samples. The default 5-bit stream supplies the same number and values of samples for each memory organization at equal useful capacity. Bytes are packed consecutively, low bits first. Each selected RAM word is read or written as a whole. Partial stores preserve their neighbors through read-modify-write. There is no cache or transfer reuse between bytes. The oracle checks every scanned byte, all final RAM contents and end padding. Multiply transfers by physical word bits for data bits carried on the interface.

For the first selection or a jump, both pointer implementations load the physical word address in native-width chunks. Incrementing a dedicated address register uses one address command. A pointer split over general registers increments the low digit and propagates carries through additional digits. Repeating the same selected address costs no command. The driver supplies the physical word index and bit slice for each byte access. Counts cover pointer updates and external transfers; byte-to-word translation, packing logic, instruction fetch, cycle time, power and component price are unmeasured. These are address-unit experiments, independent of full C qualification. [Results](docs/RESULTS.md#address-and-memory-organizations).

For a sequential stream with perfect reuse, the lower bound is the number of distinct physical words covering the useful bits. For example, 409 five-bit samples occupy 2,045 bits, covering 256 eight-bit words or 409 five-bit words. The measured unbuffered transfer counts can be higher when adjacent samples touch the same word. Compare both the number of transfers and the bits carried; neither quantity alone gives energy.

## Native stream probe

The [sample program](benchmarks/sample_sum.c) reads 100 unsigned samples from a peripheral, saves each in a volatile C byte, then reloads and sums the bytes and sends one unsigned 16-bit result. Clang 19 unrolls both fixed loops. The [native backend](native_probe.py) translates its straight-line intermediate representation into explicit instructions for each core width. All listings begin at instruction zero. This backend supports the operations of this program. General Control32 qualification and synthesized hardware have separate [results](docs/RESULTS.md).

Each general register holds one native word. Multiword pointers occupy the first registers, least significant chunk first. Dedicated pointers use separate storage wide enough to select a physical RAM word. Remaining registers hold temporary values and limbs of C integers. The machine also has one carry bit, a bus-width memory latch, an eight-bit input latch and a 16-bit output latch. Constant byte addresses and field positions are resolved at compile time. Physical RAM words are read and written whole, including read-modify-write when a byte shares a word with other data.

| Instruction | Effect (operands in listing order) |
|---|---|
| LI / MOV | Load an immediate into a register, or copy a source register to a destination. |
| ASET / AINC | Load one native-width chunk of a dedicated pointer, or increment the complete pointer. |
| INC | Increment one general register modulo the native word size. The compiler emits increments for higher pointer chunks at known boundaries. |
| READ / WRITE | Transfer a physical RAM word between the selected address and the memory latch. |
| INSERT / EXTRACT | Copy a bit field between a general register and the memory latch. Operands give register, register bit offset, latch bit offset and length. |
| IN / GET | Read one peripheral byte into the input latch, or copy a selected field from it into a register. |
| ADD / ADC | Add two native register values into a destination and set carry on overflow. ADC also includes the incoming carry. |
| AND | Mask a register with an immediate to preserve the C result width. |
| PUT / OUT | Copy the low bits of a register to a selected field of the output latch, or send the completed latch to the peripheral. |
| STOP | End execution. |

For the 5-bit core, 256-byte RAM, native memory and dedicated pointer, display every executed instruction with `python3 -B native_probe.py 5 256 native dedicated`. The latest [matrix](matrix.json) stores symbolic instruction images. This probe assumes hardwired field selection, one cycle per listed instruction, zero memory or peripheral wait states and separate program storage. The unrolled image length in instructions equals the dynamic instruction count on each input. Binary encoding, instruction-fetch bandwidth, achievable clock frequency, energy and transistor count have not been established for this machine. These timings apply only to the stated model.

For example, with a 5-bit core, 256 bytes of eight-bit RAM and a dedicated pointer, the first sample takes eight instructions. Instruction 0 reads the peripheral. Instructions 1 and 2 split the byte into its five low bits and three high bits in registers 0 and 1. Instructions 3 and 4 initialize the two address chunks to zero. Instructions 5 and 6 copy the register fields to the memory latch. Instruction 7 writes the assembled byte. Subsequent sequential addresses use one pointer increment. Even when every sample is at most 31, the C input contract returns an eight-bit value and the compiler preserves all eight bits.

On a fresh checkout, reproduce a listing directly from the [C source](benchmarks/sample_sum.c) without waiting for the hardware matrix. The following example selects a five-bit core, 256 application bytes, an eight-bit external word and a dedicated address register.

```sh
python3 -B - <<'EXAMPLE'
from pathlib import Path
from native_probe import compile_image, frontend

ir = frontend(Path("benchmarks/sample_sum.c"))
code, registers, pointer_registers = compile_image(ir, 5, 256, 8, "dedicated")
for address, instruction in enumerate(code):
    print(address, *instruction)
EXAMPLE
```

A 16-bit register holds the exact C accumulator type. The backend currently emits a mask after each 16-bit addition on wider registers, even when a value-range proof could eliminate it. A winner under this compiler and one-cycle memory model can change with compiler optimization or RAM latency. Compare the separate read and write counts when interpreting cycle ties.

Next compare a loop-preserving backend and a hardware implementation of the memory interface, including the cost of field selection and program storage.
