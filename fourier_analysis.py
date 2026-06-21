import numpy as np
import matplotlib.pyplot as plt

# 題目參數
Id = 100          # 直流電流 (A)
T = 0.02          # 週期 (s)
f = 1 / T         # 基波頻率 (Hz)
w = 2 * np.pi * f # 基波角頻率 (rad/s)

# 顯示前15次諧波係數
N = 15

print("Fourier Series Harmonic Analysis")
print(f"Fundamental Frequency = {f} Hz")
print(f"Angular Frequency = {w:.2f} rad/s\n")

print("n\tFrequency(Hz)\tbn(A)")

for n in range(1, N + 1):
    if n % 2 == 1:
        bn = 4 * Id / (n * np.pi)
    else:
        bn = 0

    print(f"{n}\t{n*f:.0f}\t\t{bn:.2f}")

# 建立時間軸
t = np.linspace(0, T, 2000)

# 原始方波
square_wave = np.where(t < T/2, Id, -Id)

# 傅立葉重建
fourier = np.zeros_like(t)

for n in range(1, N + 1):
    if n % 2 == 1:
        bn = 4 * Id / (n * np.pi)
        fourier += bn * np.sin(n * w * t)

# 繪圖
plt.figure(figsize=(10, 5))

plt.plot(t, square_wave, label="Original Square Wave")
plt.plot(t, fourier, '--',
         label=f"Fourier Approximation ({N} Harmonics)")

plt.xlabel("Time (s)")
plt.ylabel("Current (A)")
plt.title("Single-Phase Full-Controlled Bridge Rectifier Harmonic Analysis")
plt.grid(True)
plt.legend()

plt.show()
