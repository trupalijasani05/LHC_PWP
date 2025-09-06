import numpy as np
from signal_ICT_Trupalijasani_92510133011 import unitary_signals, trigonometric_signals, operations

n = np.arange(-10, 10)
step = unitary_signals.unit_step(n)
imp = unitary_signals.unit_impulse(n)

t = np.linspace(0, 1, 500)
sine = trigonometric_signals.sine_wave(2, 5, 0, t)
shifted = operations.time_shift(sine, 5)

ramp = unitary_signals.ramp_signal(n)
added = operations.signal_addition(step, ramp)

cosine = trigonometric_signals.cosine_wave(2, 5, 0, t)
mult = operations.signal_multiplication(sine[:len(cosine)], cosine)
