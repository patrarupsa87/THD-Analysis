# signal_generator.py

import numpy as np

def generate_signal(Fs=5000, T=1):

    t = np.arange(0, T, 1/Fs)

    I1 = 10
    I3 = 2
    I5 = 1

    fundamental = I1 * np.sin(2 * np.pi * 50 * t)
    harmonic3 = I3 * np.sin(2 * np.pi * 150 * t)
    harmonic5 = I5 * np.sin(2 * np.pi * 250 * t)
    ripple = 0.5 * np.sin(2 * np.pi * 2000 * t)
    noise = 0.3 * np.random.randn(len(t))

    current_signal = fundamental + harmonic3 + harmonic5 + ripple + noise

    return t, current_signal
