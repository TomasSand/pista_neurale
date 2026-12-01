import time
import pandas as pd
import numpy as np
import serial

arduino = serial.Serial(port='/dev/cu.usbmodem1101', baudrate=115200, timeout=.1)


def metrics(band_buffer, threshold_):
    band_mean = np.array(band_buffer)
    band_mean = np.mean(band_mean, axis=0)
    band_mean = [{'Delta': band_mean[0], 'Theta': band_mean[1], 'Alpha': band_mean[2], 'Beta': band_mean[3],
                  'Gamma': band_mean[4]}]
    band_mean = pd.DataFrame(band_mean)

    # val = band_mean[['Alpha', 'Delta']].to_numpy()
    focus = band_mean['Beta'] / band_mean['Theta']
    focus = focus.to_numpy()
    print('focus :', focus)

    def write_read(x):
        arduino.write(bytes(x, 'utf-8'))
        time.sleep(0.05)
        data = arduino.readline()
        return data

    if focus > threshold_:
        write_read('2')
    else:
        write_read('1')

def metrics_check(band_buffer):
    band_mean = np.array(band_buffer)
    band_mean = np.mean(band_mean, axis=0)
    band_mean = [{'Delta': band_mean[0], 'Theta': band_mean[1], 'Alpha': band_mean[2], 'Beta': band_mean[3],
                  'Gamma': band_mean[4]}]
    band_mean = pd.DataFrame(band_mean)

    focus = band_mean['Beta'] / band_mean['Theta']
    focus = focus.to_numpy()
    print('focus :', focus)

    return focus