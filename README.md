# Pista Neurale (Neural Track)

A brain-computer interface prototype that drives an Arduino-controlled track from EEG. A focus index is computed from a Muse headset signal and turned into a serial command.

## How it works

1. **Streaming** (`connect.py`). The Muse headset is streamed over Lab Streaming Layer (LSL) with `muselsl`.
2. **Acquisition** (`acquisition.py`). Four EEG channels are collected into a sliding window of about 4 seconds at 256 Hz.
3. **Preprocessing** (`processing.py`). 1–30 Hz FIR band-pass with MNE.
4. **Features.** Band power with NeuroKit2, averaged across channels and then over the last 50 estimates.
5. **Focus index.** The Beta/Theta power ratio.
6. **Control** (`connectivity.py`). The command `2` is sent over serial if the index is above the threshold (0.5), otherwise `1`.

## Repository contents

| File | Description |
| --- | --- |
| `main.py` | Starts the control loop |
| `acquisition.py` | LSL acquisition and feature extraction |
| `processing.py` | EEG filtering |
| `connectivity.py` | Focus index and serial communication with the Arduino |
| `connect.py` | Starts the Muse stream |
| `view_eeg.py` | Shows the live EEG signal |
| `view_serial_port.py` | Lists the available serial ports |
| `serial_test_script.py` | Sends a test command to the Arduino |

## Requirements

- Muse headset
- Arduino connected over USB, running a sketch that reads `1` and `2` at 115200 baud (**the sketch is not included**)
- Python 3 with:

```bash
pip install -r requirements.txt
```

## Usage

Set the serial port of your Arduino in `connectivity.py` and `serial_test_script.py` (default `/dev/cu.usbmodem1101`). To find it:

```bash
python view_serial_port.py
```

Start the headset stream and leave it running:

```bash
python connect.py
```

In a second terminal, start the control loop:

```bash
python main.py
```

## Notes

- This is a research prototype, not a medical device.
- The threshold is fixed in `main.py`. A calibration routine is available in `acquisition.py` but is commented out.

## Author

Tommaso Colafiglio
