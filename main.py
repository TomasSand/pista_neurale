import acquisition
import musicalbeeps
import time

player = musicalbeeps.Player(volume = 0.3,
                            mute_output = False)

inlet, EEG, band_buffer, fs = acquisition.start_lsl()

# response = 'no'
# while response == 'no':
#     threshold = input('Inserisci la soglia di threshold :')
#     acquisition.starting_check_acquisition(inlet=inlet, EEG=EEG, band_buffer=band_buffer, fs=fs)
#     response = input('La soglia è giusta ?: (yes/no)')

player.play_note("A", 0.2)
# print('Start Calibration...')
# threshold = acquisition.starting_check_acquisition(inlet=inlet, EEG=EEG, band_buffer=band_buffer, fs=fs)
# threshold = float(threshold) - 0
# print('threshold :', threshold)
# time.sleep(3)
player.play_note("A", 0.2)
print('Start Acquisition...')
acquisition.starting_acquisition(inlet=inlet, EEG=EEG, band_buffer=band_buffer, fs=fs, threshold_=0.5)
