# Full qualification coverage

Task 10.17. The [matrix](../../matrix.json) tested 4,352 distinct C machines on ten workloads with 73 [input cases](numeric-qualifiers.md#how-to-read-this-report) per machine. Of 317,696 planned executions, 151,776 ran and 165,920 lacked a compiled program. Exactly 48 machines passed every workload. The 168 [Boolean-only machines](../../README.md#reading-an-experiment) were also screened and have no C backend or device interface.

Each row accounts for all 4,352 C machines. A pass requires the correct output and both input reads followed by the expected output write. A compile rejection prevents execution of that workload. An execution rejection means at least one case failed after compilation.

| Workload | Input cases per machine | Passed | Compile rejection | Execution rejection |
|---|---:|---:|---:|---:|
| [examples/power.c](../../examples/power.c) | 6 | 3,120 | 1,232 | 0 |
| [examples/operators.c](../../examples/operators.c) | 13 | 320 | 4,032 | 0 |
| [examples/numeric.c](../../examples/numeric.c) | 13 | 384 | 3,968 | 0 |
| [accumulator-register](../../examples/accumulate.c) | 5 | 2,048 | 2,304 | 0 |
| [accumulator-ram](../../examples/accumulate.c) | 5 | 2,560 | 1,792 | 0 |
| [stream-and-reuse](../../examples/bound_words.c) | 6 | 768 | 2,816 | 768 |
| [eight-operands](../../examples/bound_words.c) | 4 | 1,408 | 2,944 | 0 |
| [boolean/intersection](../../suite.json) | 7 | 4,096 | 256 | 0 |
| [boolean/union](../../suite.json) | 7 | 4,096 | 256 | 0 |
| [boolean/difference_bits](../../suite.json) | 7 | 4,096 | 256 | 0 |

The [stream workload](../../examples/bound_words.c) illustrates the difference. It ran on 1,536 machines. Half failed when a stack write crossed the configured 256-byte memory boundary. Later workloads still ran.

## Modeled timing

Lowest total [clock cycles](../../README.md#clock-cycle-scoring) across all 73 inputs on qualifying machines. Equal totals share first place. The complete ordering, [register and instruction identities](numeric-qualifiers.md#instruction-and-register-reference), compiled images and case records are available in the [local matrix output](../../README.md#full-qualification-matrix).

| Clock model | Lowest total | Number tied |
|---|---:|---:|
| single_cycle | 48,406 | 3 |
| sequential | 66,439 | 3 |
| slow_ram | 71,154 | 3 |

The [bound-operand comparison](bound-words.md), [memory-arithmetic comparison](memory-arithmetic.md) and [three-workload catalogue with annotated code and register roles](numeric-qualifiers.md) document individual mechanisms. Their rankings apply to their own inputs.

Input fingerprint: `e03408fe57ebe8b7701cb0de37c14d8b466ac1ac3ea5668b635b556114e81a70`. Reproduce with `python3 -B matrix.py`.
