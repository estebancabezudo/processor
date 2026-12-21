# Processor report requirements

Use [the full matrix](matrix.json) to replace [the current report](docs/RESULTS.md) after every change to a generator, parameter, workload or test. Keep one set of results. Integrate new ideas into the common generator and register their tests in the matrix.

- Provide coverage, expected outputs and peripheral transactions, compilation and execution failures, qualification criteria, ranked results and ties.
- Show the friendly processor identifier, word width, register count and roles, memory capacity and operand strategy, peripheral interface and hardwired control.
- Provide each candidate’s local opcodes in order, with links to [operand order and instruction effects](docs/instructions.md).
- Link input C or include generated C. Provide complete encoded and decoded programs, entry addresses and a worked example for each qualifier. Identical listings may be shared.
- Show program size, dynamic instruction count and modeled cycles per workload and in total. Specify model assumptions, units, scope and tie handling. Distinguish simulated counts, estimated costs and physical measurements.
- Link defined terms to the [reading guide](README.md#reading-the-results) and link every instruction reference to its definition wherever Markdown links are supported. Validate links, counts and listings against the completed run before publication.
