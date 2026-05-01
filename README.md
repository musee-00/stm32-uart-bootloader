# STM32 UART Bootloader

A bare-metal UART bootloader for the STM32F411RE, written in C without HAL.
Allows firmware updates over UART without an ST-Link programmer.

## Flash Layout

- 0x08000000 — Bootloader (sector 0, 16KB)
- 0x08004000 — Application (sectors 1-7, 496KB)

## Features

- Bare-metal C, no HAL, no middleware
- UART-triggered firmware update over ST-Link virtual COM port
- Automatic board reset via ST-Link CLI
- Word-by-word flash write with ACK handshake
- Auto-jump to application on timeout
- Single command Python upload script

## Hardware

- STM32 Nucleo-F411RE
- USB cable only, no extra hardware needed

## Usage

Flash the bootloader once via ST-Link, then use upload.py for all future updates:

    python3 upload.py

## Upload Protocol

1. Host sends 0xAA repeatedly — MCU responds 0x79 ACK
2. Host sends binary size as 4 bytes little-endian
3. MCU erases sectors 1-7 — responds 0x79 ACK when done
4. Host sends binary word by word — MCU ACKs each word
5. MCU jumps to new application

## UART Configuration

- Peripheral: USART2
- TX: PA2, RX: PA3 (ST-Link virtual COM port)
- Baud: 115200, Clock: 16MHz HSI
- Direct register access, no HAL

## Boot Sequence

On reset the bootloader waits for a trigger byte over UART.
If 0xAA is received it enters flash mode.
If nothing is received within the timeout it jumps to the existing app.

## Author

Mussie Mengsteab
BSc Computer Science, Embedded Systems — Jonkoping University
https://github.com/musee-00
