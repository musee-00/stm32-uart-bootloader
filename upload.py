import serial
import time
import os

PORT     = '/dev/tty.usbmodem1202'
BAUD     = 115200
BIN_PATH = os.path.expanduser('~/Desktop/embedded/app/Debug/app.bin')

def main():
    with open(BIN_PATH, 'rb') as f:
        data = f.read()

    while len(data) % 4 != 0:
        data += b'\xff'

    total = len(data)
    print(f'Binary size: {total} bytes')

    s = serial.Serial(PORT, BAUD, timeout=5)
    time.sleep(0.1)

    print('Sending trigger 0xAA...')
    for i in range(30):
        s.write(bytes([0xAA]))
        time.sleep(0.1)
        if s.in_waiting:
            break

    ack = s.read(1)
    if not ack or ack[0] != 0x79:
        print(f'No ACK after trigger, got: {ack}')
        s.close()
        return

    print('ACK received — bootloader ready')

    s.write(total.to_bytes(4, 'little'))
    print(f'Sent size: {total}')
    print('Waiting for erase to complete...')

    s.timeout = 15
    ack = s.read(1)
    if not ack or ack[0] != 0x79:
        print(f'No ACK after erase, got: {ack}')
        s.close()
        return
    print('Erase complete — writing...')

    s.timeout = 5
    words = total // 4
    for i in range(words):
        word = data[i*4:(i+1)*4]
        s.write(word)
        ack = s.read(1)
        if not ack or ack[0] != 0x79:
            print(f'No ACK at word {i}, got: {ack}')
            s.close()
            return
        if i % 50 == 0:
            print(f'Progress: {i}/{words} words written')

    print('Upload complete — bootloader jumping to app')
    s.close()

if __name__ == '__main__':
    main()
