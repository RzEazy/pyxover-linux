import pyaudio

p = pyaudio.PyAudio()

for i in range(p.get_device_count()):
    dev = p.get_device_info_by_index(i)
    print(f"ID {i}: {dev['name']} | inputs: {dev['maxInputChannels']} | outputs: {dev['maxOutputChannels']}")

p.terminate()