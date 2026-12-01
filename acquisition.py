
from pylsl import StreamInlet, resolve_stream
import numpy as np
import neurokit2 as nk
from pythonosc import udp_client
import processing
import time
import connectivity

ip = '127.0.0.1'
port = 7489
client = udp_client.SimpleUDPClient(ip, port)


def start_lsl():
    print("looking for an EEG stream...")
    streams = resolve_stream('type', 'EEG')

    # create a new inlet to read from the stream
    inlet = StreamInlet(streams[0])

    EEG = np.zeros((4, 0))
    band_buffer = []

    fs = 256

    return inlet, EEG, band_buffer, fs


def starting_acquisition(inlet, EEG, band_buffer, fs, threshold_):
    count = 0
    while True:
        if EEG.shape[1] < 1025:
            # # read buffer
            chunk, timestamps = inlet.pull_chunk()
            while bool(chunk):
                chunk, timestamps = inlet.pull_chunk()
            chunk, timestamps = inlet.pull_chunk()

            eeg = []
            start_time = time.time()
            while len(eeg) < 32:  # get 1 sec
                sample, timestamp = inlet.pull_sample()
                eeg.append(sample)
                # print(sample)
            print("--- %s seconds ---" % (time.time() - start_time))
            chunk, timestamps = inlet.pull_chunk()

            data = np.array(eeg)
            data = data[:, 0:4]
            data = data.T
            EEG = np.hstack((EEG, data))
        else:
            raw = processing.preprocessing(EEG, low=1, high=30)
            # raw.plot()

            # up_date_buffer
            by_channel = nk.eeg_power(raw, sampling_rate=fs,
                                      frequency_band=['Gamma', 'Beta', 'Alpha', 'Theta', 'Delta'])
            average = by_channel.mean(numeric_only=True, axis=0)

            band_buffer.append(
                [average['Delta'], average['Theta'], average['Alpha'], average['Beta'], average['Gamma']])

            if len(band_buffer) == 50:
                connectivity.metrics(band_buffer=band_buffer, threshold_=threshold_)
                # resize buffer
                EEG = EEG[:, 32:]
                # resize band_buffer
                del band_buffer[0]

                print('')



def starting_check_acquisition(inlet, EEG, band_buffer, fs):
    print('test_signal...')
    test_ = []
    while len(test_) < 2050:  # get 1 sec
        sample, timestamp = inlet.pull_sample()
        test_.append(sample)


    count = 0
    Focus = []
    for i in range(300):
        if EEG.shape[1] < 1025:
            # # read buffer
            chunk, timestamps = inlet.pull_chunk()
            while bool(chunk):
                chunk, timestamps = inlet.pull_chunk()
            chunk, timestamps = inlet.pull_chunk()

            eeg = []
            start_time = time.time()
            while len(eeg) < 32:  # get 1 sec
                sample, timestamp = inlet.pull_sample()
                eeg.append(sample)
                # print(sample)
            print("--- %s seconds ---" % (time.time() - start_time))
            chunk, timestamps = inlet.pull_chunk()

            data = np.array(eeg)
            data = data[:, 0:4]
            data = data.T
            EEG = np.hstack((EEG, data))
        else:
            raw = processing.preprocessing(EEG, low=1, high=30)
            # raw.plot()

            # up_date_buffer
            by_channel = nk.eeg_power(raw, sampling_rate=fs,
                                      frequency_band=['Gamma', 'Beta', 'Alpha', 'Theta', 'Delta'])
            average = by_channel.mean(numeric_only=True, axis=0)

            band_buffer.append(
                [average['Delta'], average['Theta'], average['Alpha'], average['Beta'], average['Gamma']])

            if len(band_buffer) == 50:
                focus = connectivity.metrics_check(band_buffer=band_buffer)
                Focus.append(focus)
                # resize buffer
                EEG = EEG[:, 32:]
                # resize band_buffer
                del band_buffer[0]

                print('')

            focus = np.array(Focus)
            threshold = np.mean(focus, axis=0)
            print('')


    return threshold