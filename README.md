# Processor

[Alba and Valeria on the same C suite](docs/RESULTS.md#alba-and-valeria-on-the-same-c-suite) · [Stream and Control32 transistor counts](docs/RESULTS.md#minimum-transistor-search) · [Fabrication candidates for the C stream workload](docs/RESULTS.md#fabrication-candidate-ranking) · [Processors qualified on the Control32 C suite](docs/RESULTS.md#ranking).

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

For the 5-bit core, 256-byte RAM, native memory and dedicated pointer, display every executed instruction with `python3 -B native_probe.py 5 256 native dedicated`. The latest [matrix](matrix.json) stores symbolic instruction images. This probe assumes hardwired field selection, one cycle per listed instruction, zero memory or peripheral wait states and separate program storage. The unrolled image length in instructions equals the dynamic instruction count on each input. The [runtime-loop comparison](#runtime-count-stream-loops) defines a shared image encoding. Instruction-fetch bandwidth, achievable clock frequency, energy and transistor count remain unmeasured. These timings apply only to the stated model.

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

The [runtime-count experiment](#runtime-count-stream-loops) measures the cost of keeping the loops. A hardware implementation of the memory interface would allow evaluation of field selection, instruction fetch and program storage.

## Runtime-count stream loops

In the [loop program](benchmarks/stream_loop.c) the peripheral sends an unsigned length from 0 through 255, followed by exactly that many bytes. A zero length produces one output of zero. Both passes use the same volatile byte array. The [loop compiler](stream_loop.py) lowers counted loops from Clang's typed C syntax tree. Its supported subset covers byte induction variables, a byte bound, sequential loads and stores, a 16-bit accumulator and the two peripheral functions. The fixed-size comparison uses the [existing unrolled compiler](native_probe.py). Compiler strategy contributes to the reported differences.

The loop image is compiled once per configuration and executed unchanged for every length. The core increments a native-register counter and compares its limbs with the received length. Since the loop starts at zero and advances by one, reaching equality ends it. For RAM words whose width does not divide a byte, field locations repeat every memory-word-width / gcd(memory-word-width, 8) samples. The compiler emits one body per alignment and branches back to the first. For example, loading 100 bytes from 5-bit RAM visits five alignment phases twenty times. Repeating these bodies trades program storage for constant field positions. Both loops run on the [same simulated datapath](#native-stream-probe) as the fixed probe, with these additional control effects.

| Operation | Operands and effect |
|---|---|
| INC | Increment a native register and set carry on wraparound. |
| INCC | Add the carry bit to one register, updating carry for the next limb. |
| BNE | Compare two native registers. If they differ, jump to the instruction index in the third operand. Otherwise continue at the next instruction. |
| JMP | Set the program counter to the target instruction index. |

Register order starts with any multiword pointer limbs, followed by the index, sample, zero register, length and accumulator in the provided program. The zero register is initialized by software. The program counter starts at instruction zero. For a concrete listing of every instruction, operand and encoded byte of a 5-bit core with 256 application bytes, run:

```sh
python3 -B native_probe.py 5 256 byte dedicated --loop --encoded
```

Omit `--loop` for the unrolled comparison. The first column is the instruction index. The [encoding table](native_probe.py) assigns opcode bytes in order from zero; operands are unsigned little-endian base-128 integers with a continuation bit. Branches target instruction indices. Encoded bytes count the serialized instruction payload. Fetch, the mapping from instruction indices to byte offsets, decoder circuitry and electrical delay are outside the one-cycle instruction model. Each loop image is encoded, decoded and executed from the decoded instructions.

The [comparison](docs/RESULTS.md#runtime-count-stream-loops) gives program sizes and the cycles for the common mixed 100-sample case. Test lengths cover empty input, counter boundaries, adjacent lengths around 100 and the maximum byte count. Every case checks all peripheral events and the complete RAM image. These native probes qualify the two stream programs; the general-purpose [Control32 rankings](docs/RESULTS.md) use their own suite.

For example, with a 16-bit core, 256 bytes of eight-bit RAM and a dedicated pointer, the loop program occupies 31 instructions (83 encoded bytes). It executes 1,415 instructions for the mixed 100-sample case and returns 1,527. The fixed image for the same sample data occupies 1,102 instructions (2,906 bytes) and executes each instruction once. The different instruction and byte totals reflect variable-length encoding as well as loop reuse.

## Byte-addressed instruction fetch

The [runtime-count stream program](benchmarks/stream_loop.c) also runs from a separate, byte-wide program memory. The [linker and executor](native_probe.py) use the same opcode and unsigned base-128 operand format as the [instruction-index comparison](#runtime-count-stream-loops). For the executable ROM, the linker substitutes absolute **byte addresses** for instruction-index branch labels, starting at zero. It repeats layout until addresses and operand lengths stabilize. This handles jumps that grow when the destination crosses a 128-byte encoding boundary. No run-time address table is required.

One clock tick fetches and consumes one program byte. The first byte selects the opcode and operand count. Each following tick incorporates seven operand bits and uses the high bit to determine whether to continue. One additional tick executes the instruction, including any data transfer, peripheral transaction, branch or stop. Sequential fetch increments the byte program counter; a taken branch loads the decoded destination on its execution tick. A program read counts each byte fetched, including repeated loop visits. Data reads and writes count full physical RAM words. The two memories have independent ports, zero additional wait states and no cache or prefetch. Every input is also executed by the instruction-index reference model. Retirement counts, opcode counts, final RAM, ordered I/O and returned sum must agree.

Display the exact byte addresses, linked bytes and decoded operations of one machine with `python3 -B native_probe.py 16 256 byte dedicated --loop --rom`. The [results](docs/RESULTS.md#byte-addressed-instruction-fetch) compare the nine input lengths on all configured native stream machines and tabulate the common 100-sample case. The columns for linked bytes and program reads measure different things: a reusable loop body can occupy few bytes and be fetched many times.

The [hardwired core](stream_cpu.sv) implements the native opcode family with a fetch, operand and execute state machine. Register and address widths follow the candidate. The byte program counter has enough bits for its linked image, so growing a program beyond that address space requires resizing the implementation. The core includes this counter, decoder, operand assembly registers, datapath, carry, I/O latches and memory interface. The [testbench](stream_fetch_tb.sv) supplies the live ROM and RAM ports and checks the exact cycle and transaction totals, every peripheral result, final RAM and padding on all nine lengths. The [selection and synthesis driver](hardware.py) runs Icarus Verilog and the same flattened Yosys generic-cell recipe used for Control32. The synthesized interface accepts external instruction bytes; the logic optimizer does not receive the benchmark ROM as constants. Cell counts and combinational depths describe the core. Physical ROM and RAM chips, frequency, transistor count and power require a technology-specific implementation.

For the 16-bit core, 256 application bytes, eight-bit data RAM and a dedicated pointer, bytes `12 00 03 14` at byte address 34 compare registers 0 and 3. If they differ, the program counter takes the value 20 (hexadecimal 14); otherwise the next opcode is at byte address 38. Either path uses four program reads and one execution tick. For 100 samples the whole program uses 3,841 program reads and 1,415 execution ticks, including 100 data reads and 100 data writes. A 16-bit data memory ties on total ticks for the same program and input, with 200 data reads and 100 writes.

## Discrete technology comparison

Set `discrete.technologies` in the [matrix input](matrix.json) to `["mosfet", "bipolar"]`, or enable either individually. Each choice applies to every native core width, RAM capacity, RAM word and pointer mode. Functional evidence comes from the same verified byte-ROM executions. Changing the physical technology reuses those traces within a run. Each selected family has a separate circuit simulation. Install ngspice on PATH or under `files/tools/usr/bin` along with the existing RTL tools. The reference run used ngspice 44.2.

The [fixture generator](discrete.py) compares a resistor-loaded NMOS inverter with a resistor-loaded NPN inverter. Both use a 5 V supply, 2.2 kΩ pull-up, 20 pF of external capacitance per output, a one-nanosecond input transition and 25 °C. These are configurable supply, pull-up and load assumptions with fixed edge and temperature. The NMOS uses a generic level-1 model with explicit gate capacitances. The bipolar model includes base drive through 47 kΩ, junction capacitances and charge storage. The device constants in the generator are illustrative. They are not characterized production parts. Each stage drives the next transistor's input and the common external load; the final stage drives just the external load. ngspice measures input-to-output delay at half supply in both directions. The two settled output levels must pass 30% and 70% of supply.

For each synthesized representative, a second fixture chains as many inverters as the reported generic logic depth. The comparison uses the slower of its two simulated transitions. The illustrative **tick budget** adds that delay to the slower configured memory access (150 ns ROM, 55 ns RAM). The **scenario duration** multiplies this budget by the workload ticks without extra waits. All variants use the same memory model. The numbers answer how the chosen circuits behave under one load and one serial timing assumption. A processor path includes other gates, storage, board wiring, clock distribution and pin timing. An inverter-chain proxy cannot determine the build's operating frequency, construction cost or energy. Rows without synthesized depth have no tick estimate.

The [current report](docs/RESULTS.md#discrete-transistor-technologies) shows both edge delays and the estimates alongside the RAM choice. The local snapshot also records each family for each candidate and all nine input lengths. The [example program memory](https://www.digikey.com/en/products/detail/microchip-technology/AT28C64B-15PU/1008529), [8-bit RAM](https://www.digikey.com/en/products/detail/alliance-memory-inc/AS6C62256-55PCN/4234592) and [16-bit RAM](https://www.digikey.com/en/products/detail/alliance-memory-inc/AS6C1016-55ZIN/4234580) motivate the shared memory access assumptions.

## Compact processor search

[Alba](compact.sv) implements a hardwired eight-bit accumulator (A) and index register (X). A stores arithmetic results and tests branch conditions. X selects an array byte. The carry bit connects successive additions, and an eight-bit latch retains the low half of a peripheral output. The program counter (PC) holds a physical instruction-memory address. Its width is the minimum that fits the linked image. A larger program can require a larger PC and a new synthesis.

The [compiler](compact.py) reads the typed Clang representation of the [buffered stream program](benchmarks/stream_loop.c). It allocates the input length and two sum bytes in external scratch RAM, emits two counted loops and patches their jumps. The CPU receives the length and samples from a ready peripheral. It writes the samples to a volatile array, reads them back in order, computes the sum and writes a single sixteen-bit result. This compiler supports the stream program's C subset. The broader [Control32 suite](docs/RESULTS.md#ranking) has a separate qualification gate.

| Opcode | Instruction | Effect |
|---:|---|---|
| 0 | STOP | Halt execution. |
| 1 | IN | Read one byte from the peripheral into A. |
| 2 | SAVE_LOW | Copy A into the output latch. |
| 3 | OUT | Write one sixteen-bit peripheral value with A as the high byte and the latch as the low byte. |
| 4 | LDI value | Load an immediate byte into A. |
| 5 | LOAD slot | Read a scratch byte into A. |
| 6 | STORE slot | Write A to a scratch byte. |
| 7 | LOAD_X | Read array byte X into A. |
| 8 | STORE_X | Write A to array byte X. |
| 9 | SET_X | Copy A into X. |
| 10 | GET_X | Copy X into A. |
| 11 | CLC | Clear carry. |
| 12 | ADC slot | Add a scratch byte and carry to A, retain the low byte and update carry. |
| 13 | ADCI value | Add an immediate byte and carry to A, retain the low byte and update carry. |
| 14 | XOR slot | Replace A with its bitwise exclusive OR with a scratch byte. |
| 15 | JZ target | Jump to target if A is zero. |
| 16 | JNZ target | Jump to target if A is nonzero. |
| 17 | INC_X (optional) | Increment X modulo 256. |

The indexed page spans addresses 0–255. The volatile array occupies 0–254. Direct scratch occupies 256–511, with three bytes allocated by this program. External RAM and instruction memory have zero wait states. The eight-bit instruction bus fetches the opcode and optional operand in separate ticks. The sixteen-bit bus fetches both fields together and charges two physical program bytes per word. Jump operands are addresses in the selected bus's words. Only addition processes configurable one-, two-, four- or eight-bit slices.

The [matrix](matrix.json) tests both instruction buses, both choices for index increment and two logic mappings for each adder width. Each [hardware test](compact.sv) runs the emitted program before and after synthesis. The optional NOR mapping uses the ABC executable distributed with Yosys (yosys-abc). The [component model](discrete.py) estimates transistors from synthesized logic including storage and control. It excludes external memories, peripherals and board-level circuitry. The 500-, 1,000- and 2,000-transistor thresholds count qualified designs and do not terminate the search. [Ranked results and executable listings](docs/RESULTS.md#minimum-transistor-search).

For the lowest-cost compact implementation, the [mapped circuit](docs/RESULTS.md#minimum-transistor-search) has 417 NOR gates, 188 inverters and 33 one-bit storage cells with reset and enable. The model charges two transistors per NOR gate, one per inverter and 29 per storage cell, giving 834 + 188 + 957 = 1,979 core transistors. The 36-word program occupies 72 bytes on the sixteen-bit instruction bus. In a separate gate-level check, all 256 legal lengths passed with sample byte at position i equal to 255 − ((197i + floor(i/9)) mod 256). For 255 samples the processor returned 32,798 in 4,354 ticks. This second input pattern exercises values across the unsigned byte range.

## Alba full suite

The [suite configuration](matrix.json) enables an eight-bit accumulator variant with an atomic 32-bit peripheral interface. The [compiler](alba_suite.py) reuses the same Clang frontend, C options and numerical runtime as [Control32](control32.py). It translates each intermediate instruction at compile time to ordinary Alba words. Calls, returns, shifts, signed high multiplication, unsigned division and multi-byte operations include their software sequences in external instruction memory. No intermediate instruction executes on the processor. Each hardware instruction has [hardwired control](alba_suite.sv).

The programmer-visible arithmetic register is the eight-bit accumulator A. Carry holds one additional bit from addition, subtraction or rotation. The sixteen-bit program counter selects an external instruction word. A sixteen-bit data address latch selects an application word or peripheral register, and an eight-bit jump latch supplies the low part of an indirect target. A shared 24-bit transfer latch and A assemble a full peripheral word. Halt and fault are internal state. The 28 writable registers of the reference design are represented by external scratch locations when their intermediate values are used. The Alba core implements one generic register convention for up to 32 such values.

The matrix simulates the register-transfer design with Icarus Verilog and replays both Yosys netlists with Verilator 5 and a C++ build toolchain. The two cores have 1,024 bytes of application RAM. Alba additionally exposes 256 external scratch bytes for compiler values and arithmetic temporaries. Application words use four little-endian bytes. For a device read, the first lane captures a single external result; subsequent lanes read the transfer latch. On a device write, the first three lanes fill that latch; writing the final lane emits one 32-bit value. The [hardware testbench](alba_suite.sv) checks read/read/write order, addresses, output, every application store and final return. Scratch transfers also consume clock ticks. External memory and device response take zero wait states. All code for a given workload is loaded unchanged across that workload's inputs.

| Opcode | Mnemonic | Effect in one clock tick |
|---:|---|---|
| 0 | STOP | Set the halt state. |
| 1 | LDI | Load the low byte of the operand into A. |
| 2 | LD | Read the selected external scratch byte into A. |
| 3 | ST | Write A to the selected external scratch byte. |
| 4 | ADD | Add scratch and carry to A; store the low byte in A and the overflow in carry. |
| 5 | SUB | Subtract scratch and the incoming borrow from A. Set carry when there is no borrow. |
| 6 | AND | Replace A with its bitwise AND with scratch. |
| 7 | OR | Replace A with its bitwise OR with scratch. |
| 8 | XOR | Replace A with its bitwise exclusive OR with scratch. |
| 9 | CLC | Clear carry. |
| 10 | SEC | Set carry. |
| 11 | ROL | Shift A left through carry. The old high bit becomes carry. |
| 12 | ROR | Shift A right through carry. The old low bit becomes carry. |
| 13 | JMP | Jump to the absolute instruction-word address in the operand. |
| 14 | JZ | Jump to that address if A is zero. |
| 15 | JNZ | Jump to that address if A is nonzero. |
| 16 | JC | Jump to that address if carry is set. |
| 17 | ADDRL | Copy A into the low byte of the data address latch. |
| 18 | ADDRH | Copy A into its high byte. |
| 19 | GET | Read the selected lane (0–3) at the latched aligned address into A. |
| 20 | PUT | Write A to the selected lane at the latched aligned address. |
| 21 | JLOW | Copy A into the low-byte jump latch. |
| 22 | IJMP | Form a 16-bit logical return index from A and the jump latch. Index 65535 halts. Otherwise jump to ROM word index + 1 in the emitted jump table. |
| 23 | FAULT | Stop with a fault. Invalid bus addresses or unassigned opcodes also fault. |

The instruction ROM supplies a five-bit opcode and a sixteen-bit operand every clock. Listings charge three bytes per stored instruction, including padding. Address zero jumps to executable startup code. Jump-table entries consume ordinary ROM words and clock ticks on return. The compiler rejects images outside the 16-bit program address space. The [comparison and full native listings](docs/RESULTS.md#alba-and-valeria-on-the-same-c-suite) give the storage and executed instruction counts for each program.

Use the generic mapping for the direct transistor comparison with Valeria. The separate NOR mapping applies an additional logic optimization to Alba. Both estimates charge internal storage, the device transfer latch, control and arithmetic. External RAM, ROM, the peripheral, wiring, clock drivers and board components remain outside the core count. Clock ticks quantify simulated work; wall-clock speed, energy and complete board cost require separate measurements.

The largest Alba image in the current suite is the numeric workload: 11,461 instruction words or 34,383 ROM bytes with three-byte storage. Its 13 input cases consume 3,083,566 cycles, including the compiled numerical runtime. For example, the power workload receives 4,294,967,295 and 3, and emits 4,294,967,295 in one transaction. That case takes 7,499 instructions and clock ticks, including entry and return. The next comparison should include the program memory and scratch transfers in the cost of a complete board.

## Fabrication ranking

The [ranking and candidate listings](docs/RESULTS.md#fabrication-candidate-ranking) compare the same 100-sample execution after verifying nine input lengths. Independent competition ranks minimize linked bytes, total fetch-and-execute ticks and physical data RAM transfers. Rank one includes all ties. Every globally non-dominated configuration advances to RTL verification, synthesis and both configured discrete timing scenarios, including duplicates with different RAM capacities. The existing per-memory objective representatives remain as engineering controls. A control dominated on the workload can still have a smaller circuit. Native stream candidates have qualified only for this workload. Admission to the [Control32 ranking](docs/RESULTS.md#ranking) requires its full C suite and peripheral contract.

The estimated logic parts count expands the [synthesized generic cells](hardware.py) into one possible resistor-loaded inverter and two-input NOR implementation. An inverter has one transistor and a pull-up; a NOR has two parallel transistors and one pull-up. Bipolar inputs additionally have one base resistor per transistor. Entries in the [mapping](discrete.py) give the inverter and NOR counts in that order. AND inverts both inputs to a NOR; OR inverts the NOR output. A multiplexer uses three NOR gates and a selector inverter. Four NOR gates form an XNOR, followed by an inverter for XOR. A positive-edge flip-flop uses two gated SR latches (eight NOR gates total), two data inversions and one clock inversion. An enabled bit adds a feedback multiplexer. For synchronous clear, account for the reset polarity and whether clear or enable has priority; the estimate includes the data gating and feedback selection. Each cell is counted independently, without sharing clock inversions or minimizing tied constants. Fan-out buffers, clock distribution, wiring, PCB, sockets, decoupling, external memories, assembly and test are outside the logic subtotal. This structural estimate does not establish that a physical board meets timing or electrical margins.

The illustrative [unit-price inputs](matrix.json) are USD 0.18404 per MOSFET, USD 0.08190 per bipolar transistor and USD 0.01293 per resistor. These fixed comparison rates use indexed 500-piece transistor and 5,000-piece resistor catalog tiers, applying one resistor rate to both resistance values. They are price references and may change. The timing fixtures use generic transistor models independent of the pricing references. [MOSFET reference](https://www.digikey.com/en/products/detail/onsemi/2N7000BU/976604) · [Bipolar reference](https://www.digikey.com/en/products/detail/onsemi/2N3904BU/1413) · [Resistor reference](https://www.digikey.com/en/products/detail/yageo/CFR-25JB-52-2K2/666).

In the current 100-sample run, the MOSFET 16-bit core with native 16-bit RAM has the shortest circuit timing scenario (6.082 ms). The MOSFET 4-bit core with byte RAM has the fewest modeled logic parts (22,240) and takes 10.647 ms. Its bipolar counterpart has the lowest modeled logic parts subtotal (USD 1,428.10) and takes 80.849 ms. All three use a dedicated pointer and 256 application bytes. These comparisons cover five synthesized cores and both technology scenarios. See the [complete candidate table and listings](docs/RESULTS.md#fabrication-candidate-ranking) for all positions, ties and the logical frontier.
