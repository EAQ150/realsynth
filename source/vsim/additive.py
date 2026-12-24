import wave
import numpy
import os

#so, quick rant... WHY CAN'T MY BRAIN RECOGNIZE THAT ARANGE IS NOT "ARRANGE" AND INSTEAD MEANS "ARRAY RANGE"?????

def synthesize_wave(f1, f2, f3, f4, f5, note, sinamt, sqamt, triamt, sample_rate = 44100, base_amp=1, base_pitch=1, base_phase=1):
    #f0 is the fundamental frequency, always equal to 130.0 or a multiple
    #f1 and f2 carry the sound
    #f3 is the voice
    #f4 and f5 are the vocal nuances and stuff.
    f0 = numpy.array([130, 260, 390, 520, 650, 780, 910, 1040, 1170, 1300, 1430, 1560, 1690, 1820, 1950, 2080, 2210, 2340, 2470, 2600, 2730, 2860, 2990, 3120, 3250, 3380, 3510, 3640, 3770, 3900, 4030, 4160, 4290, 4420, 4550, 4680, 4810, 4940, 5070, 5200])
    target_hz = 440.0 * (2.0 ** ((note - 69.0) / 12.0))

    scaled_f0 = f0 * (target_hz / 130.0)

    #get the thingy
    freqs = scaled_f0 * base_pitch
    formants = numpy.array([f1, f2, f3, f4, f5])
    bandwidth = 100.0
    weights = numpy.sum(
        numpy.exp(-0.5 * ((freqs[None, :] - formants[:, None]) / bandwidth) ** 2),
        axis=0
    )

    samples = numpy.arange(200) / sample_rate
    #make the base wave
    phase = 2 * numpy.pi * freqs[:, None] * samples[None, :] + base_phase
    sine_wave = numpy.sin(phase) * (sinamt / 100)
    square_wave = numpy.sign(numpy.sin(phase)) * (sqamt / 100)
    tri_wave = (2 / numpy.pi) * numpy.arcsin(numpy.sin(phase)) * (triamt / 100)
    base_wave = sine_wave + square_wave + tri_wave
    #multiply the formants
    final_wave = numpy.sum(base_wave * weights[:, None], axis=0) * base_amp / 6

    return final_wave

