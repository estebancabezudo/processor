- [PROCESSOR-001] Read README.md for the current objective, model, executable stages and next research stage.

- [PROCESSOR-002] Use Spanish for operator reports and English for technical artifacts. Keep logical screening independent of any physical implementation.

- [PROCESSOR-003] Preserve a small, headless project. Store generated experiments under ignored files/ and report simulated, estimated and measured costs separately.

- [PROCESSOR-004] Qualify generated processors by compiling each required C workload to their declared ISA and executing it with their register, memory and peripheral contract. Exclude failed candidates from rankings.

- [PROCESSOR-005] Require hardwired instruction control. Rank eligible candidates by explicit clock-cycle models and identify measured versus assumed timing. Retain instruction counts, program size and physical costs as separate metrics.

- [PROCESSOR-006] In operator reports, define metrics, units, acronyms and processor terms at first use or beside the table. State what each total covers and illustrate unfamiliar counts with a verified example.

- [PROCESSOR-007] Before creating, regenerating or editing processor documentation, read [DOCUMENTATION.md](DOCUMENTATION.md) and check the finished report against it before publication.

- [PROCESSOR-008] Run the complete [qualification matrix](matrix.json) after every change to experiment tests or parameters. Attempt every workload for every configured machine and every runnable case, including after failures. Preserve the latest complete evidence and report coverage.

- [PROCESSOR-009] Integrate each experiment idea into the common processor generator and regenerate the current documentation from the full run. Replace superseded reports and use one current results entry point.
