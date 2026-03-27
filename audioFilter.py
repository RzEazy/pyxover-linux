import subprocess
import time

ALEXA_SINK = "bluez_output.74_58_F3_73_D1_39.1"
AUX_SINK = "alsa_output.pci-0000_00_1b.0.analog-stereo"
CROSSOVER_HZ = 125
RESONANCE = 0.65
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
    # low-pass for Alexa (bass only)
    load_module([
        'module-ladspa-sink',
        'sink_name=alexa_lowpass',
        f'master={ALEXA_SINK}',
        'plugin=butterworth_1902',
        'label=buttlow_iir',
        f'control={CROSSOVER_HZ},{RESONANCE}'
    ])

    # high-pass for Zeb (highs only)
    load_module([
        'module-ladspa-sink',
        'sink_name=aux_highpass',
        f'master={AUX_SINK}',
        'plugin=butterworth_1902',
        'label=butthigh_iir',
        f'control={CROSSOVER_HZ},{RESONANCE}'
    ])

    # loopback from alexa monitor to aux highpass with latency compensation
    load_module([
        'module-loopback',
        'source=alexa_lowpass.monitor',
        'sink=aux_highpass',
        f'latency_msec={LATENCY_MS}'
    ])

    # set alexa lowpass as default
    subprocess.run(['pactl', 'set-default-sink', 'alexa_lowpass'])

    print(f"Crossover active at {CROSSOVER_HZ}Hz | Latency: {LATENCY_MS}ms")
    print("Alexa = bass | Zeb = highs")
    print("Press Ctrl+C to stop.")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nCleaning up...")
        unload_all()
        subprocess.run(['pactl', 'set-default-sink', AUX_SINK])
        print("Done.")

setup()