"""Gera tests/batidas.wav: 40 s de batidas de caixa (ruído curto) a cada colcheia em 80 bpm (0,375 s),
para o teste da escuta com o microfone falso do Chromium (python tests/smoke_test.py --mic)."""
import os, wave
import numpy as np

SR = 48000
dur, step = 40.0, 60 / 80 / 2
t = np.arange(int(SR * dur)) / SR
x = np.random.default_rng(1).normal(0, 0.002, t.size)  # chiado de fundo
burst = np.random.default_rng(2).normal(0, 1, int(SR * 0.08)) * np.exp(-np.arange(int(SR * 0.08)) / (SR * 0.015))
for k in range(int(dur / step)):
    i = int(k * step * SR)
    x[i:i + burst.size] += 0.6 * burst[:max(0, min(burst.size, x.size - i))]
x = np.clip(x, -1, 1)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'batidas.wav')
with wave.open(out, 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((x * 32767).astype(np.int16).tobytes())
print('ok:', out)
