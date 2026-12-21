"""Architecture and design
Compare address formation and physical word transfers at fixed useful capacity.
The driver decomposes byte accesses into aligned physical words. The experiment
isolates the address registers and memory interface from the C processor timing.
"""
from collections import Counter
from itertools import product


class Address:
    def __init__(self, native_bits, locations, mode):
        self.bits = native_bits
        self.mask = (1 << native_bits) - 1
        self.address_bits = max(1, (locations - 1).bit_length())
        self.parts = (self.address_bits + native_bits - 1) // native_bits
        self.dedicated = mode == "dedicated"
        self.registers = [0] * (1 if self.dedicated else self.parts)
        self.commands = 0
        self.initialized = False

    def value(self):
        if self.dedicated:
            return self.registers[0]
        return sum(value << (index*self.bits) for index,value in enumerate(self.registers))

    def select(self, target):
        previous = self.value()
        if self.initialized and target == previous:
            return previous
        if self.initialized and target == previous + 1:
            if self.dedicated:
                self.registers[0] += 1
                self.commands += 1
            else:
                for index,part in enumerate(self.registers):
                    self.commands += 1
                    self.registers[index] = (part + 1) & self.mask
                    if self.registers[index]:
                        break
        else:
            # Both interfaces accept native-width chunks to preload an address.
            self.commands += self.parts
            for index in range(self.parts):
                chunk = (target >> (index*self.bits)) & self.mask
                if self.dedicated:
                    shift = index*self.bits
                    self.registers[0] = (self.registers[0] & ~(self.mask << shift)) | (chunk << shift)
                else:
                    self.registers[index] = chunk
        self.initialized = True
        actual = self.value()
        if actual != target:
            raise AssertionError("Address formation mismatch")
        return actual


def exercise(width, memory_bits, capacity, mode, pattern, element_bits=8):
    physical_words = (capacity*8 + memory_bits-1)//memory_bits
    address = Address(width,physical_words,mode)
    mask = (1 << memory_bits) - 1
    oracle = bytearray((i*37 + (i>>3)) & 255 for i in range(capacity))
    packed = int.from_bytes(oracle,"little")
    memory = [(packed >> (index*memory_bits)) & mask for index in range(physical_words)]
    counts = Counter(reads=0,writes=0)
    if pattern == "scan":
        offsets = range(capacity*8//element_bits)
    else:
        # Visit both sides of power-of-two boundaries and both ends of RAM.
        offsets = sorted({0,capacity-1} | {i for k in range(capacity.bit_length())
                         for i in ((1<<k)-1,1<<k) if i < capacity}, reverse=True)
    for offset in offsets:
        stored = oracle[offset] ^ 0xa5 if pattern == "scatter" else 0
        byte = 0
        consumed = 0
        while consumed < element_bits:
            index, start = divmod(element_bits*offset + consumed,memory_bits)
            index = address.select(index)
            length = min(element_bits-consumed,memory_bits-start)
            field = (1 << length) - 1
            if pattern == "scan":
                byte |= ((memory[index] >> start) & field) << consumed
                counts["reads"] += 1
            else:
                prior = 0
                if length != memory_bits:
                    prior = memory[index]
                    counts["reads"] += 1
                memory[index] = (prior & ~(field << start)) | (((stored >> consumed) & field) << start)
                counts["writes"] += 1
            consumed += length
        if pattern == "scan" and byte != (packed >> (element_bits*offset)) & ((1 << element_bits) - 1):
            raise AssertionError("Read data mismatch")
        if pattern == "scatter":
            oracle[offset] = stored
    if sum(value << (i*memory_bits) for i,value in enumerate(memory)) != int.from_bytes(oracle,"little"):
        raise AssertionError("Memory contents or padding mismatch")
    return dict(accesses=len(offsets),address_commands=address.commands,**counts)


def experiments(widths, capacities, config):
    sample_bits = config.get("packed_sample_bits",5)
    if type(sample_bits) is not int or not 1 <= sample_bits <= 64:
        raise ValueError("packed_sample_bits must be an integer in 1..64")
    modes = config["address_formation"]
    memories = config["memory_word"]
    for values,allowed in [(modes,{"dedicated","multiword"}),(memories,{"byte","native"})]:
        if not values or len(values)!=len(set(values)) or set(values)-allowed:
            raise ValueError(f"Select distinct options from {sorted(allowed)}")
    for width,capacity,mode,memory in product(widths,capacities,modes,memories):
        memory_bits = 8 if memory == "byte" else width
        locations = (capacity*8+memory_bits-1)//memory_bits
        addr = Address(width,locations,mode)
        yield dict(type="address_experiment",native_bits=width,memory_word=memory,memory_bits=memory_bits,
                   ram_bytes=capacity,physical_words=locations,padding_bits=locations*memory_bits-capacity*8,
                   formation=mode,dedicated_bits=addr.address_bits if addr.dedicated else 0,
                   general_registers=0 if addr.dedicated else addr.parts,
                   scan=exercise(width,memory_bits,capacity,mode,"scan"),
                   scatter=exercise(width,memory_bits,capacity,mode,"scatter"),
                   sample_bits=sample_bits,packed_scan=exercise(width,memory_bits,capacity,mode,"scan",sample_bits))
