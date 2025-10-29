#!/usr/bin/env python3
"""
Utility script to generate simple placeholder sound effects for the soundkeys
package. Since external sound effect downloads are out of scope, this script
produces rudimentary .wav files that approximate the requested profiles (gun,
cat, dog). These files are short (0.3s or less) and each profile includes
several variations so that pressing different keys yields different sounds.

The generator uses only the Python standard library so it can run anywhere.
It relies on the wave module to write PCM data and the math/random modules
to synthesize basic waveforms and noise bursts. The sampling rate is 44.1kHz
with 16‑bit signed samples (little endian, mono).

Profiles:
  - gun: short bursts of white noise with a decaying envelope to mimic gunshots.
  - cat: rising and falling sine waves reminiscent of a meow. Each variation
    tweaks the pitch slightly.
  - dog: low‑frequency pulses that approximate barking. Variations modify
    frequency and number of pulses.

Usage: run this script from the root of the repository. It will create
  ./build/sounds/<profile> directories and populate them with .wav files.

The directories created mirror the intended installation location under
  /usr/share/soundkeys/sounds/<profile>.

Note: These sounds are simplistic and meant only as placeholders. Users are
welcome to replace them with real sound effects once the program is installed.
"""

import os
import wave
import struct
import math
import random
from pathlib import Path


def write_wave(path: Path, samples, sample_rate=44100):
    """Write a list/iterable of float samples in the range [-1, 1] to a WAV file."""
    with wave.open(str(path), "w") as wf:
        wf.setnchannels(1)  # mono
        wf.setsampwidth(2)  # 16 bit samples
        wf.setframerate(sample_rate)
        # Convert floats to 16‑bit signed ints and pack
        frames = bytearray()
        for sample in samples:
            # clip to [-1, 1]
            sample = max(-1.0, min(1.0, sample))
            int_sample = int(sample * 32767.0)
            frames.extend(struct.pack('<h', int_sample))
        wf.writeframes(frames)


def envelope(length, attack=0.05, release=0.2):
    """Return an envelope function of the given length in seconds with attack and release fractions."""
    def env(t):
        if t < attack * length:
            return t / (attack * length)
        elif t > (1 - release) * length:
            return max(0.0, (length - t) / (release * length))
        return 1.0
    return env


def generate_gunshot(duration=0.25, variation=0):
    """Generate samples for a faux gunshot: white noise burst with decaying envelope."""
    sample_rate = 44100
    total_samples = int(duration * sample_rate)
    env_func = envelope(duration, attack=0.01, release=0.7)
    # Slightly adjust noise intensity based on variation index
    intensity = 1.0 - 0.1 * variation
    samples = []
    # Use random noise; apply envelope
    for i in range(total_samples):
        t = i / sample_rate
        noise = (random.random() * 2 - 1)  # uniform noise [-1, 1]
        samples.append(noise * env_func(t) * intensity)
    return samples


def generate_meow(duration=0.3, variation=0):
    """Generate samples for a simple meow: modulated sine wave."""
    sample_rate = 44100
    total_samples = int(duration * sample_rate)
    # Base frequency; variations shift pitch
    base_freq = 440 + variation * 40  # A4 = 440 Hz; variation adds 40Hz per variant
    env_func = envelope(duration, attack=0.2, release=0.4)
    samples = []
    for i in range(total_samples):
        t = i / sample_rate
        # Frequency sweep up then down to mimic meow
        # Sweep from base_freq to base_freq*1.5 over first half; down in second half
        if t < duration / 2:
            freq = base_freq + (base_freq * 0.5) * (t / (duration / 2))
        else:
            freq = base_freq * 1.5 - (base_freq * 0.5) * ((t - duration / 2) / (duration / 2))
        sample = math.sin(2 * math.pi * freq * t)
        samples.append(sample * env_func(t))
    return samples


def generate_bark(duration=0.35, variation=0):
    """Generate samples for a simple dog bark: low‑frequency pulses."""
    sample_rate = 44100
    total_samples = int(duration * sample_rate)
    # Base bark frequency; variations adjust pitch
    base_freq = 200 + variation * 30
    # Number of pulses (barks)
    pulses = 2 + variation % 2  # 2 or 3 pulses
    pulse_length = duration / (pulses * 2)
    samples = [0.0] * total_samples
    for p in range(pulses):
        start_t = p * 2 * pulse_length
        end_t = start_t + pulse_length
        start_i = int(start_t * sample_rate)
        end_i = int(end_t * sample_rate)
        for i in range(start_i, min(end_i, total_samples)):
            t = (i - start_i) / sample_rate
            samples[i] = math.sin(2 * math.pi * base_freq * t) * (1 - (t / pulse_length))  # decay envelope
    return samples


def main():
    base_dir = Path('build/sounds')
    profiles = {
        'gun': (generate_gunshot, 5),
        'cat': (generate_meow, 5),
        'dog': (generate_bark, 5),
    }
    for profile, (generator, count) in profiles.items():
        out_dir = base_dir / profile
        out_dir.mkdir(parents=True, exist_ok=True)
        for i in range(count):
            samples = generator(variation=i)
            file_path = out_dir / f'{profile}{i+1}.wav'
            write_wave(file_path, samples)
            print(f'Generated {file_path}')
    print('Sound generation complete.')


if __name__ == '__main__':
    main()