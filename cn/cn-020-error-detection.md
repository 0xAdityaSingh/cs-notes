---
course: Computer Networks
module: 3
module_name: "Physical and Data Link Layer"
order: 20
title: "Error Detection"
difficulty: Core
tags: [cn, cn-module-3]
status: todo
---
# Error Detection

<span class="badge core">Core</span> <span class="badge topic">Computer Networks</span> <span class="badge topic">Module 3: Physical and Data Link Layer</span>

> [!abstract] Concept
> Noise can flip bits in transit. **Error detection** adds **redundant bits** so the receiver can tell whether data arrived damaged. Common schemes: **parity** (1 bit), **checksum** (sum of words, used by IP/TCP/UDP), and **CRC** (polynomial division, used by Ethernet and Wi-Fi frames). Detection only spots errors; recovery is done by retransmission or error-correcting codes.

## Key Points

- **Single parity bit:** makes the count of 1s even (or odd); catches any **odd** number of flipped bits, misses even numbers.
- **2D parity:** row and column parity; detects all 1-, 2- and 3-bit errors and can **correct** single-bit errors.
- **Internet checksum:** one's complement sum of 16-bit words, then complemented; cheap in software; weaker than CRC.
- **CRC:** treat data as a polynomial, divide by a generator (mod 2), append the remainder. CRC-32 detects all burst errors of length ≤ 32.
- **Hamming code:** an error-*correcting* code; with r check bits it needs 2^r ≥ m + r + 1 for m data bits.
- Ethernet uses a CRC-32 **FCS**; IPv4 header, TCP and UDP use the 16-bit Internet checksum.

## Example

**Parity:** data `1011001` has four 1s → even parity bit = **0**, odd parity bit = **1**.

**8-bit checksum:** `10110011 + 01101100` = `1 00011111` → wrap the carry: `00011111 + 1` = `00100000` → complement → checksum **`11011111`**.

**CRC:** data `1101011011`, generator `10011` (x⁴ + x + 1). Append 4 zeros and divide mod 2 → remainder **`1110`**. Transmitted frame: **`11010110111110`**. The receiver divides the whole frame by `10011`; remainder `0000` means no error detected.

```python
def crc_remainder(data: str, gen: str) -> str:
    bits = list(map(int, data + '0' * (len(gen) - 1)))
    for i in range(len(data)):
        if bits[i]:
            for j, g in enumerate(gen):
                bits[i + j] ^= int(g)
    return ''.join(map(str, bits[-(len(gen) - 1):]))

print(crc_remainder('1101011011', '10011'))  # 1110
```

## Interview Questions

> [!question]- What errors can a single parity bit detect?
> Any odd number of bit errors. It can't detect an even number of flipped bits, because the parity stays the same.

> [!question]- How does CRC work?
> The sender treats the data as a polynomial, appends r zero bits (r = degree of the generator), divides by the generator using modulo-2 arithmetic, and appends the remainder. The receiver divides the received bits by the same generator; a non-zero remainder signals an error.

> [!question]- Checksum vs CRC?
> A checksum adds up data words, which is simple and fast in software but misses some error patterns (e.g. swapped words). CRC uses polynomial division and detects all single-bit, double-bit, odd-numbered and burst errors up to its length, so it's used for link-layer frames.

---
[[cn-019-mac-address|← Prev]] · [[00-cn-index|Computer Networks]] · [[cn-021-medium-access-and-csma|Next →]]
