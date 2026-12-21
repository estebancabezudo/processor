# Instruction reference

Operand order follows the encoded fields. A register operand names a register by number. An immediate is a literal value in the instruction. Arithmetic results wrap to 32 bits unless otherwise specified.

| Instruction and operands | Effect |
|---|---|
| <a id="op-add"></a>`ADD dst, left, right` | Add both source registers and store the low 32 bits in dst. |
| <a id="op-addi"></a>`ADDI dst, src, constant` | Add the constant to src and store the low 32 bits in dst. |
| <a id="op-addm"></a>`ADDM src, base, offset` | Add src to the aligned RAM word at base + offset and write the low 32 bits back there. |
| <a id="op-and"></a>`AND dst, left, right` | Set each result bit when both corresponding input bits are 1. |
| <a id="op-andi"></a>`ANDI dst, src, mask` | Keep the bits of src whose mask bits are 1. Store the result in dst. |
| <a id="op-br"></a>`BR src, test, target` | Jump to the absolute instruction address target when src is zero (test 0) or nonzero (test 1). Otherwise continue to the next instruction. |
| <a id="op-divu"></a>`DIVU dst, left, right` | Store the whole-number quotient of unsigned left divided by unsigned right. A zero divisor produces 0xFFFFFFFF. |
| <a id="op-in"></a>`IN dst, portReg` | Read the device port numbered by portReg into dst. Ports 0 and 1 supply the two inputs. |
| <a id="op-jreg"></a>`JREG src` | Jump to the address in src. Returning to the initial return address 0xFFFFFFFF ends the simulation. |
| <a id="op-link"></a>`LINK dst, target` | Save the address of the next instruction in dst, then jump to target. Using R0 discards the saved address. |
| <a id="op-lw"></a>`LW dst, base, offset` | Read one 32-bit word at byte address base + offset into dst. The address must be divisible by four. |
| <a id="op-madd"></a>`MADD slot, src` | Add src to the bound word modulo 2^32. |
| <a id="op-mbind"></a>`MBIND slot, src` | Bind slot M0–M7 to the aligned RAM address in src, writing back any retained value before rebinding. |
| <a id="op-mflush"></a>`MFLUSH slot` | Write the retained value for the bound address back to RAM if necessary. |
| <a id="op-mget"></a>`MGET slot, dst` | Read the bound word into dst. |
| <a id="op-mput"></a>`MPUT slot, src` | Replace the bound word with src. |
| <a id="op-mul"></a>`MUL dst, left, right` | Multiply both source registers and store the low 32 bits of their product. |
| <a id="op-mulh"></a>`MULH dst, left, right` | Interpret both registers as signed 32-bit integers, multiply them and store bits 32–63 of the product. |
| <a id="op-or"></a>`OR dst, left, right` | Set each result bit when either or both corresponding input bits are 1. |
| <a id="op-ori"></a>`ORI dst, src, mask` | Set the bits selected by the constant mask and keep the other bits of src. |
| <a id="op-out"></a>`OUT src, portReg` | Send src to the device port numbered by portReg. Port 2 accepts the result. |
| <a id="op-remu"></a>`REMU dst, left, right` | Store the remainder of unsigned left divided by unsigned right. A zero divisor returns left. |
| <a id="op-seqz"></a>`SEQZ dst, src, 0` | Store 1 if src is zero, or 0 otherwise. The trailing field is unused. |
| <a id="op-sll"></a>`SLL dst, src, countReg` | Shift src left, dropping bits above bit 31 and filling with zeros. The low five bits of countReg give the shift count. |
| <a id="op-slli"></a>`SLLI dst, src, count` | Shift src left by the stored count, filling with zeros and keeping the low 32 bits. |
| <a id="op-sltu"></a>`SLTU dst, left, right` | Store 1 if left is smaller than right when both are read as unsigned integers. Otherwise store 0. |
| <a id="op-snez"></a>`SNEZ dst, src, 0` | Store 1 if src is nonzero, or 0 otherwise. The trailing field is unused. |
| <a id="op-srl"></a>`SRL dst, src, countReg` | Shift src right, filling with zeros. The low five bits of countReg give the shift count. |
| <a id="op-srli"></a>`SRLI dst, src, count` | Shift src right by the stored count, filling from the left with zeros. |
| <a id="op-sub"></a>`SUB dst, left, right` | Subtract right from left and store the low 32 bits in dst. |
| <a id="op-sw"></a>`SW src, base, offset` | Write src as one 32-bit word at byte address base + offset. The address must be divisible by four. |
| <a id="op-xor"></a>`XOR dst, left, right` | Set each result bit when the corresponding input bits differ. |
| <a id="op-xori"></a>`XORI dst, src, mask` | Flip the bits of src selected by the constant mask. |
