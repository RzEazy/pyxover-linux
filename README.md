# pyxover-linux

A lightweight software audio crossover for Linux. Splits audio frequencies between any two output devices — low frequencies to one, high frequencies to the other — using PipeWire/PulseAudio Butterworth LADSPA filters.

## Requirements

- Linux with PipeWire or PulseAudio
- Python 3.x
- `swh-plugins` (LADSPA plugins)
```
sudo apt install swh-plugins
```

- Python dependencies (inside a venv):
```
python3 -m venv venv
source venv/bin/activate
pip install pyaudio numpy scipy
```

## Setup

### 1. Find your sink names
```
pactl list sinks short
```

You'll see output like:
```
52    alsa_output.pci-0000_00_1b.0.analog-stereo    PipeWire    ...
1224  bluez_output.74_58_F3_73_D1_39.1              PipeWire    ...
```

### 2. Edit `audiofilter.py`

Open `audiofilter.py` and set your sink names and preferences:
```python
# Your low frequency speaker (e.g. subwoofer, Bluetooth speaker)
ALEXA_SINK = "bluez_output.XX_XX_XX_XX_XX_XX.1"

# Your high frequency speaker (e.g. aux speakers)
AUX_SINK = "alsa_output.pci-XXXX_XX_XX_X.analog-stereo"

# Frequency split point in Hz — everything below goes to LOW_SINK, above to HIGH_SINK
CROSSOVER_HZ = 500

# Filter sharpness — keep between 0.1 and 1.0
RESONANCE = 0.7

# Bluetooth latency compensation in ms — increase if bass is lagging, decrease if ahead
# Set to 0 if both speakers are wired
LATENCY_MS = 200
```

### 3. Run
```
python3 audiofilter.py
```

Press `Ctrl+C` to stop and restore your default audio output.

## How It Works
```
Audio → alexa_lowpass sink (low-pass filter)  → bass  → your low frequency speaker
                          ↓
                     loopback mirror
                          ↓
        aux_highpass sink (high-pass filter)  → highs → your high frequency speaker
```

The loopback includes a configurable delay (`LATENCY_MS`) to compensate for Bluetooth latency and keep both speakers in sync. Set it to `0` if both speakers are wired.

## Tuning Tips

- If bass and treble feel out of sync → adjust `LATENCY_MS`
- If the sound is distorted or clipping → lower `RESONANCE`
- If too much bass bleeding into highs or vice versa → adjust `CROSSOVER_HZ`
- Typical crossover frequencies: `200Hz` (heavy bass) `500Hz` (balanced) `800Hz` (more bass to mains)

## License
MIT
```

---

**requirements.txt:**
```
pyaudio
numpy
scipy
```

---

**.gitignore:**
```
__pycache__/
*.pyc
venv/
.env
deprecatedScripts/