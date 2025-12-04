#!/usr/bin/env python3
"""
Measurement of detectability of frequency change in individual harmonics (6th to 10th)
of pure tones with fundamental frequencies of 280 Hz and 1400 Hz, in the presence of broad band noise.

Usage: Superoptimal_experiment1_rein.py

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
from pypercept.utils import gensin, hanwin, rms


class Experiment1_pure(AFCExperiment, Sequential):

    def init_experiment(self, exp):

        exp.description = """
        This experiment assesses the detectability of frequency changes in individual harmonics
        (6th to 10th) of pure tones with fundamental frequencies of 280 Hz and 1400 Hz,
        in the context of background noise. The objective is to understand how noise interference
        affects the perception of frequency changes in these specific harmonic ranges,
        providing insights into auditory processing under realistic listening conditions.

        The noise is always a running noise, i.e. an independent noise
        realisation in all intervals and in all trials.
        """

        self.C_noise = 121.11
        self.C_sinus = 114.33

        self.noise_level = 45 - self.C_noise

        exp.add_parameter('F0', [280, 1400], 'Hz', 'fundamental frequency')
        exp.add_parameter('rank', [6, 7, 8, 9, 10], '', 'harmonic number')
        exp.set_variable('delta_f', np.log2(35), '', 'frequency difference')
        exp.add_adapt_setting('1up3down', reversed_up_down = False,
                              max_reversals = 10, start_step = 2, min_step = 1.2)

        exp.task = "Which tone had a higher pitch (1,2)?"

        exp.num_afc = 2       # The number of AFC alternatives

        exp.sample_rate = 48000

        exp.isi_signal = 0.5 # Inter-Stimulus-Interval, duration of silence in s
        exp.pre_signal  = 0.2
        exp.post_signal = 0.1

        exp.debug = False
        exp.debug_plot_signal = False
        exp.feedback = True


    def init_run(self, run):
        # The durations of sine and noise and window ramp, in seconds:
        run.sine_dur = 0.21
        run.ramp_dur = 0.01

        # The same durations in number of samples:
        run.sine_nsamp = int(np.round(run.sine_dur * run.sample_rate))
        run.ramp_nsamp = int(np.round(run.ramp_dur * run.sample_rate))

        # Pre-generate the sinusoid with RMS = 1
        run.sine1_freq = run.F0 * run.rank
        run.sine1 = gensin(run.sine1_freq, np.sqrt(2), run.sine_dur, run.sample_rate)
        run.sine1 = hanwin(run.sine1, run.ramp_nsamp)

        # Length of const background noise, in samples
        run.bgnoise_nsamp = int(np.round((self.num_afc) * run.sine_nsamp)) \
                            + (self.num_afc-1) * self.isi_signal.size \
                            + self.pre_signal.size \
                            + self.post_signal.size


    def init_trial(self, trial, run):
        sine2_freq = run.sine1_freq + 2**trial.variable

        trial.sine2 = gensin(sine2_freq, np.sqrt(2), run.sine_dur, run.sample_rate)
        trial.sine2 = hanwin(trial.sine2, run.ramp_nsamp)

        # 49 dB SPL or Roving 52...58 dB SPL
        if run.rank == 6 or run.rank == 10:
            sine_level = 49 - self.C_sinus
        else:
            sine_level = np.random.randint(52, 58)-self.C_sinus

        # Generate a new instance of running background noise
        noise = np.random.randn(run.bgnoise_nsamp)
        noise = noise/rms(noise,axis=0) * 10**(self.noise_level/20)
        trial.background_signal = hanwin(noise, run.ramp_nsamp)

        # Scale the sinusoid signal in amplitude and add it to the noise
        trial.reference_signal = run.sine1 * 10**(sine_level/20)
        trial.test_signal      = trial.sine2 * 10**(sine_level/20)



if __name__ == '__main__':
    pypercept.start(Experiment1_pure)



