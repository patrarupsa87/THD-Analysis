# dsp_core.py

import numpy as np
# dsp_core.py


def process_frame(signal, Fs, N=1024, window_type="hann"):

    # Adjust frame size if signal is shorter than N
    if len(signal) < N:
        N = len(signal)

    frame = signal[0:N]

    # Window selection
    if window_type == "hann":
        window = np.hanning(N)
    elif window_type == "hamming":
        window = np.hamming(N)
    elif window_type == "rect":
        window = np.ones(N)
    else:
        window = np.ones(N)

    windowed_frame = frame * window

    # FFT
    fft_values = np.fft.fft(windowed_frame)

    # Amplitude normalization
    magnitude = np.abs(fft_values) / N
    magnitude = magnitude[:N//2]
    magnitude[1:-1] *= 2

    freq = np.fft.fftfreq(N, d=1/Fs)
    freq = freq[:N//2]

    return freq, magnitude


def compute_thd(freq, magnitude, fundamental_freq=50, max_harmonic=5):
    """
    Computes THD up to given harmonic number.
    """

    # Use only positive frequencies
    half = len(freq) // 2
    freq = freq[:half]
    magnitude = magnitude[:half]

    # Find fundamental index
    fundamental_index = np.argmin(np.abs(freq - fundamental_freq))
    I1 = magnitude[fundamental_index]

    harmonic_sum = 0

    for n in range(2, max_harmonic + 1):
        harmonic_freq = n * fundamental_freq
        idx = np.argmin(np.abs(freq - harmonic_freq))
        harmonic_sum += magnitude[idx] ** 2

    thd = np.sqrt(harmonic_sum) / I1

    return thd

def sliding_thd(signal, Fs, N=1024, overlap=0.5, window_type="hann"):
    print("Signal length:", len(signal))
    print("Initial N:", N)


    if len(signal) < N:
        N = len(signal)

    step = int(N * (1 - overlap))

    if step <= 0:
        step = 1

    thd_values = []
    time_axis = []

    for start in range(0, len(signal) - N + 1, step):

        frame = signal[start:start+N]

        freq, magnitude = process_frame(frame, Fs, N=N, window_type=window_type)

        thd = compute_thd(freq, magnitude)

        thd_values.append(thd)

        time_axis.append((start + N/2) / Fs)

    print("Number of THD values:", len(thd_values))


    return time_axis, thd_values


