
import mne
# import numpy as np
# from fastdtw import fastdtw
# from scipy.spatial.distance import euclidean

def preprocessing(data, low, high):
    data = data * 1e-6
    ch_names = ['AF3', 'TP9', 'TP10', 'AF4']
    ch_types = ['eeg', 'eeg', 'eeg', 'eeg']
    sfreq = 256.0
    info = mne.create_info(ch_names=ch_names, sfreq=sfreq, ch_types=ch_types)
    raw = mne.io.RawArray(data, info)
    raw.set_montage('standard_1020')
    raw.filter(low, high, fir_design='firwin', verbose=False, filter_length='auto')

    return raw


def reference(raw):
    raw.set_eeg_reference(ref_channels='average')

    return raw


# def control_quality_check(epochs):
#     # control signal quality
#     reference = np.load('X_train.npy')
#     reference = np.reshape(reference, ((reference.shape[0] * reference.shape[1]), reference.shape[2]))
#     reference = np.expand_dims(reference.mean(axis=0), axis=0)
#     reference = reference[0:,0:1056]
#     distance, path = fastdtw(epochs, reference, dist=euclidean)
#
#     return distance
