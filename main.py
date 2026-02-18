import numpy as np
import matplotlib.pyplot as plt
from signal_generator import generate_signal
from DSP_core import process_frame, compute_thd,sliding_thd

Fs = 5000

# Generate signal
t, current_signal = generate_signal(Fs=Fs)

# Process frame
freq, magnitude = process_frame(current_signal, Fs, window_type="hann")

# Plot only positive frequencies
half = len(freq) // 2


plt.figure()
plt.plot(freq[:half], magnitude[:half])
plt.title("FFT Magnitude Spectrum")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude")
plt.xlim(0, 500)  # zoom into harmonic region
plt.show()


windows = ["rect", "hann", "hamming"]

for w in windows:
    freq, magnitude = process_frame(current_signal, Fs, window_type=w)
    thd = compute_thd(freq, magnitude)
    print(f"Window: {w} | THD = {thd*100:.2f}%")


plt.figure()

for w in windows:
    freq, magnitude = process_frame(current_signal, Fs, window_type=w)
    plt.plot(freq, magnitude, label=w)

plt.xlim(0, 400)
plt.title("Window Comparison - Harmonic Spectrum")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude")
plt.legend()
plt.show()

sampling_rates = [5000, 1000, 400]

for Fs in sampling_rates:
    t, current_signal = generate_signal(Fs=Fs, T=0.5)

    freq, magnitude = process_frame(current_signal, Fs, window_type="hann")
    thd = compute_thd(freq, magnitude)

    print(f"Sampling Frequency: {Fs} Hz | THD = {thd*100:.2f}%")
plt.figure()

for Fs in sampling_rates:
    t, current_signal = generate_signal(Fs=Fs, T=0.5)
    freq, magnitude = process_frame(current_signal, Fs, window_type="hann")
    plt.plot(freq, magnitude, label=f"{Fs} Hz")

plt.xlim(0, 400)
plt.title("Effect of Sampling Frequency on Spectrum")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude")
plt.legend()
plt.show()

Fs = 5000
t, current_signal = generate_signal(Fs=Fs, T=1.0)
time_axis, thd_values = sliding_thd(current_signal, Fs)

plt.figure()
plt.plot(time_axis, np.array(thd_values) * 100)
plt.title("THD vs Time")
plt.xlabel("Time (seconds)")
plt.ylabel("THD (%)")
plt.show()






