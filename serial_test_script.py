import time
import serial

arduino = serial.Serial(port='/dev/cu.usbmodem1101', baudrate=115200, timeout=.1)


def write_read(x):
    arduino.write(bytes(x, 'utf-8'))
    time.sleep(0.05)
    data = arduino.readline()
    return data


write_read('1')


