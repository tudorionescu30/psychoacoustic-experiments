#!/usr/bin/env python3
"""
Measurement of level detection threshold for a high frequency
(14, 16 kHz) sinusoidal tone in broad band noise.

Usage: Superoptimal_hortest_hochfreq.py

Copyright (C) 2024       Tudor Ionescu, Lea Gercken, Christin Schinke

Authors : Tudor Ionescu     <tudor.ionescu@student.jade-hs.de>
          Lea Gercken       <lea.gercken@student.jade-hs.de>
          Christin Schinke  <christin.schinke@student.jade-hs.de>

Date   :  3 Ian 2024

This script is based on the example file "tone_in_running_noise.py"
as found in the software package "pypercept", accompanied by the following license:

This file uses pypercept, a collection of functions for designing and
controlling interactive psychoacoustical listening experiments.

This file is free software; you can redistribute it and/or modify
it under the terms of the GNU General Public License as published
by the Free Software Foundation; either version 2 of the License,
or (at your option) any later version.
See the GNU General Public License for more details:
http://www.gnu.org/licenses/gpl
"""

import numpy as np

import pypercept
from pypercept.experiments import AFCExperiment
from pypercept.order import Sequential
from pypercept.utils import fft_rect_filt, gensin, hanwin, rms


class ToneInNoise(AFCExperiment, Sequential):

    def init_experiment(self, exp):

        exp.description = """
        The experiment tests the detectabiliy of a sinuoid test signal
        in a broadband noise masker as a function of sinuoid frequency
        and noise level.
        The noise is always a running noise, i.e. an independent noise
        realisation in all intervals and in all trials.
        """
        C_noise = 121.11
        C_sinus = 114.33

        exp.add_parameter('noise_level', [45-C_noise], 'dB', 'level of broad band noise masker')
        exp.add_parameter('sine_freq', [14000, 16000], 'Hz', 'frequency of sinusoid test signal')
        exp.set_variable('sine_level', -20, 'dB', 'level of sinusoid test signal')
        exp.add_adapt_setting('1up3down', reversed_up_down = False,
                              max_reversals = 10, start_step = 8, min_step = 1)

        exp.num_afc = 2        # The number of AFC alternatives

        exp.sample_rate = 48000

        exp.isi_signal  = 0.3  # Inter-Stimulus-Interval, duration of silence in s
        exp.pre_signal  = 0.3
        exp.post_signal = 0.2

        exp.debug = False
        exp.debug_plot_signal = False


    def init_run(self, run):
        # The durations of sine and noise and window ramp, in seconds:
        run.sine_dur = 0.21
        run.nois_dur = 0.21
        run.ramp_dur = 0.05

        # The same durations in number of samples:
        run.sine_nsamp = int(np.round(run.sine_dur * run.sample_rate))
        run.nois_nsamp = int(np.round(run.nois_dur * run.sample_rate))
        run.ramp_nsamp = int(np.round(run.ramp_dur * run.sample_rate))

        # Pre-generate the sinusoid with RMS = 1
        run.sine1 = gensin(run.sine_freq, np.sqrt(2), run.sine_dur, run.sample_rate)
        run.sine1 = hanwin(run.sine1, run.ramp_nsamp)

        # define the indices of start and end of the sine within the noise
        run.idx1 = int(np.round(0.5 * (run.nois_nsamp - run.sine_nsamp)))
        run.idx2 = run.idx1 + run.sine_nsamp


    def init_trial(self, trial, run):

        # Generate num_afc new, independent realisations of Gaussian noise
        noi = np.random.randn(run.nois_nsamp, self.num_afc)

        # Adjust the RMS level, in all num_afc instances of the noise
        noi = noi/rms(noi,axis=0)*10**(run.noise_level/20)

        # Apply hanning window to all noises
        for k in range(self.num_afc):
            noi[:,k] = fft_rect_filt(noi[:,k], 20, 20000, run.sample_rate)
            noi[:,k] = hanwin(noi[:,k], run.ramp_nsamp)

        ## ----- This works for any num_afc:
        trial.reference_signal = []
        for k in range(self.num_afc-1):
            trial.reference_signal.append(noi[:,k])

        trial.test_signal = noi[:,self.num_afc-1]

        # Scale the sinusoid signal in amplitude and add it to the noise
        trial.test_signal[run.idx1:run.idx2] += run.sine1 * 10**(trial.variable/20)


if __name__ == '__main__':
    pypercept.start(ToneInNoise)
