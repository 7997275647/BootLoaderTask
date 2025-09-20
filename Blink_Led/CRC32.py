import sys
import binascii
"""
   Calculate CRC32 of a binary file and append it to the end.
   Usage: python CRC32.py input.bin output_with_crc.bin
"""
def main():
    if len(sys.argv) != 3:
        print("Incorrect Usage: python CRC32.py input.bin output_with_crc.bin")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    with open(input_file, "rb") as f:
        data = f.read()

    # Calculate CRC32 (software, same as Python binascii)
    crc = binascii.crc32(data) & 0xFFFFFFFF
    print(f"Software CRC32: 0x{crc:08X}")

    # Append CRC to end of binary (little-endian)
    with open(output_file, "wb") as f:
        f.write(data)
        f.write(crc.to_bytes(4, 'little'))

    print(f"CRC appended to {output_file}")

if __name__ == "__main__":
    main()









