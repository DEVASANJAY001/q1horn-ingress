import sounddevice as sd
import numpy as np
import tkinter as tk
from tkinter import ttk
from scipy.fft import rfft, rfftfreq
import matplotlib.pyplot as plt
import csv
from datetime import datetime
import os

RATE = 44100
RECORD_SEC = 3
last_frequency = None

FILE = "horn_records.csv"


# create file if not exists
if not os.path.exists(FILE):
    with open(FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Time", "Frequency", "Result"])


def start_recording():
    status_label.config(text="Recording 3 sec...")
    root.after(100, record_audio)


def record_audio():
    global last_frequency

    data = sd.rec(int(RECORD_SEC * RATE), samplerate=RATE, channels=1)
    sd.wait()

    audio = data.flatten()

    fft_vals = np.abs(rfft(audio))
    freqs = rfftfreq(len(audio), 1/RATE)
    peak = freqs[np.argmax(fft_vals)]

    last_frequency = int(peak)

    freq_label.config(text=f"Peak Frequency: {last_frequency} Hz")
    status_label.config(text="Mark result")

    # graph
    plt.figure()
    plt.plot(freqs, fft_vals)
    plt.title("Frequency Preview")
    plt.xlabel("Hz")
    plt.ylabel("Amplitude")
    plt.xlim(0, 2000)
    plt.show()


def save_result(result):
    if last_frequency is None:
        return

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([now, last_frequency, result])

    status_label.config(text=f"Saved: {result}")


# UI
root = tk.Tk()
root.title("Horn Frequency Recorder")
root.geometry("400x300")

title = ttk.Label(root, text="Horn Recorder", font=("Arial", 16))
title.pack(pady=10)

btn = ttk.Button(root, text="START RECORDING", command=start_recording)
btn.pack(pady=10)

status_label = ttk.Label(root, text="Press Start")
status_label.pack(pady=5)

freq_label = ttk.Label(root, text="Peak Frequency: -")
freq_label.pack(pady=10)

correct_btn = ttk.Button(root, text="MARK CORRECT", command=lambda: save_result("CORRECT"))
correct_btn.pack(pady=5)

wrong_btn = ttk.Button(root, text="MARK NOT OK", command=lambda: save_result("NOT OK"))
wrong_btn.pack(pady=5)

root.mainloop()
