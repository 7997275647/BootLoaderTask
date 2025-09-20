## LED Blink @ 1 Hz Project

This project demonstrates a simple LED blink at 1 Hz frequency using STM32 microcontroller.

### Build Process
- The main firmware is built to produce an ELF file (`Blink_Led.elf`).
- The binary file (`Blink_Led.bin`) is generated from the ELF file using the following command:

	```sh
	arm-none-eabi-objcopy -O binary Debug/Blink_Led.elf Debug/Blink_Led.bin
	```
- The size of the binary before adding CRC can be calculated using the `app_size.py` script. This information is needed when verifying the CRC in the open bootloader.
- A CRC is calculated and appended to the binary using the `CRC32.py` script, resulting in a CRC-protected binary (`Blink_LED_CRC.bin`).

### Files
- `Blink_Led.elf`: Compiled firmware in ELF format.
- `Blink_Led.bin`: Raw binary extracted from ELF.
- `Blink_LED_CRC.bin`: Binary with CRC32 appended (created using `CRC32.py`).
- `CRC32.py`: Script to append CRC32 to the binary file.
- `app_size.py`: Script to calculate the size of the binary before adding CRC.

