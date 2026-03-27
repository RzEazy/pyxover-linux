import subprocess
import time

ALEXA_SINK = "bluez_output.74_58_F3_73_D1_39.1"
AUX_SINK = "alsa_output.pci-0000_00_1b.0.analog-stereo"
LATENCY_MS = 200

loaded_modules = []

def load_module(args):
    result = subprocess.run(['pactl', 'load-module'] + args, capture_output=True, text=True)
    module_id = result.stdout.strip()
    loaded_modules.append(module_id)
    print(f"Loaded module {module_id}: {args[0]}")
    return module_id

def unload_all():
    for mod_id in loaded_modules:
        subprocess.run(['pactl', 'unload-module', mod_id])
        print(f"Unloaded module {mod_id}")

def setup():
    subprocess.run(['pactl', 'set-default-sink', 'alexa_lowpass'])
    print("Default sink set to alexa_lowpass")

    load_module([
        'module-loopback',
        f'source={ALEXA_SINK}.monitor',
        f'sink=aux_highpass',
        f'latency_msec={LATENCY_MS}'
    ])

    print("Setup done. Audio playing on both speakers.")
    print("Press Ctrl+C to stop and clean up.")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nCleaning up...")
        unload_all()
        subprocess.run(['pactl', 'set-default-sink', AUX_SINK])
        print("Done.")

setup()