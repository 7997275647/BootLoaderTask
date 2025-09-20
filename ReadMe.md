# Extended Open Bootloader with CRC Verification

## Overview
This project extends the standard STM32 Open Bootloader to add a critical security and reliability feature: **CRC32 verification**. Before jumping to the user application, the bootloader computes and checks the CRC32 of the application image. This ensures that only valid, uncorrupted firmware is executed, protecting the device from accidental or malicious code corruption.

**Communication:**
The bootloader communicates with the host system over the UART (USART) interface. All commands, including CMD_GO and CRC verification requests, are sent and received via UART.

## How CRC Verification Works
- At first generated the application binary.
- A CRC32 checksum is calculated for the entire application image (excluding the CRC field itself).
- The checksum is appended to the end of the binary file. (See `Blink_Led/CRC32.py` for the script used.)
- When the bootloader receives a CMD_GO command (request to jump to the application), it:
  1. Locates the application start address.
  2. Calculates the CRC32 over the application region in flash.
  3. Compares the calculated CRC with the appended value.
  4. If the CRC matches, the bootloader jumps to the application.
  5. If the CRC does not match, the jump is aborted and an error is reported (or the bootloader remains active).

## Usage Instructions
1. **Build your application** as usual (e.g., using STM32CubeIDE). If it is .elf, convert it to .bin
2. **Append CRC32**:
   - Use the provided Python script: `python Blink_Led/CRC32.py input.bin output_with_crc.bin`
   - This script reads the binary, calculates CRC32, and appends it in little-endian format.
3. **Flash the CRC-appended binary** to the device.
4. **Bootloader Operation**:
   - On power-up or reset, the bootloader waits for commands.
   - On CMD_GO, CRC is verified before jumping to the application.

## Integration Details
- The CRC verification logic is implemented in the OpenBootloader source (see `OpenBootloader/` directory).
- The Python script for CRC calculation is in `Blink_Led/CRC32.py`.
- Example binaries:
  - `Blink_Led/Debug/Blink_LED_CRC.bin` (with CRC)
  - `Blink_Led/Debug/Blink_Led.bin` (without CRC)
- Log files and test results are provided for both CRC and non-CRC cases.

## Benefits
- **Reliability**: Prevents execution of corrupted or incomplete firmware.
- **Security**: Guards against accidental or malicious tampering.
- **Transparency**: Easy to integrate into existing STM32 workflows.

---
For more details, see the OpenBootloader source files and the provided Python script.
