# Psychoacoustic Experiments 🎧

Hearing test implementations for measuring frequency discrimination thresholds in complex tones.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![pypercept](https://img.shields.io/badge/pypercept-experimental-orange.svg)](https://github.com)
[![License](https://img.shields.io/badge/License-GPL%20v3-blue.svg)](LICENSE)

## About

This repository contains Python implementations of psychoacoustic experiments designed to measure the detectability of frequency changes in individual harmonics of complex tones in the presence of background noise.

Developed as part of the Psychoacoustics 2 course at Jade University of Applied Sciences.

## Research Question

**How does background noise affect our ability to detect small frequency changes in individual harmonics of complex tones?**

We investigated:
- Detection thresholds for frequency changes in harmonics 6-10
- Comparison between fundamental frequencies of 280 Hz and 1400 Hz
- The masking effect of broadband noise on harmonic discrimination

## Experiments

### Experiment 1: Pure Tones (`Superoptimal_experiment1_rein.py`)
Measures frequency discrimination for pure tones with:
- F0 = 280 Hz or 1400 Hz
- Harmonics: 6th, 7th, 8th, 9th, 10th
- Background: Running broadband noise

### Experiment 2: Complex Tones (`Superoptimal_experiment1_komplex.py`)
Similar paradigm but with complex tone targets containing multiple harmonics.

### Hearing Tests
- `Superoptimal_hortest_disk_rein.py` - Discrimination test with pure tones
- `Superoptimal_hortest_disk_komplex.py` - Discrimination test with complex tones
- `Superoptimal_hortest_hochfreq.py` - High-frequency hearing test

## Methodology

### Adaptive Procedure
- **1-up-3-down** staircase method
- Targets 79.4% correct detection threshold
- 10 reversals for threshold estimation

### Stimulus Parameters
```python
exp.sample_rate = 48000
exp.num_afc = 2           # 2-Alternative Forced Choice
exp.isi_signal = 0.5      # 500ms inter-stimulus interval
sine_dur = 0.21           # 210ms tone duration
ramp_dur = 0.01           # 10ms onset/offset ramps
```

### Signal Generation
- Pure tones with Hanning window ramps
- Broadband noise (independent realization per interval)
- Calibrated levels: Noise = 45 dB, Tones = calibrated for equal loudness

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/psychoacoustic-experiments.git
cd psychoacoustic-experiments

# Install dependencies
pip install numpy pypercept sounddevice
```

### pypercept Library
This project uses the `pypercept` library for running AFC experiments. 

## Usage

### Run an Experiment
```python
python Superoptimal_experiment1_rein.py
```

The experiment will:
1. Display instructions
2. Present 2-AFC trials
3. Adapt the frequency difference based on responses
4. Save results to JSON file

### Analyze Results
Results are saved as JSON files (e.g., `pypercept_ti.json`) containing:
- Trial-by-trial responses
- Reversal points
- Threshold estimates

## Project Structure

```
├── Superoptimal_experiment1_rein.py      # Main experiment (pure tones)
├── Superoptimal_experiment1_komplex.py   # Complex tone variant
├── Superoptimal_hortest_disk_rein.py     # Hearing test (pure)
├── Superoptimal_hortest_disk_komplex.py  # Hearing test (complex)
├── Superoptimal_hortest_hochfreq.py      # High frequency test
└── pypercept_*.json                       # Result files
```

## Results

Our findings showed:
- Lower detection thresholds for higher harmonics
- Significant masking effect of noise on harmonic discrimination
- F0 of 1400 Hz showed different patterns than 280 Hz

## Authors

- **Tudor Ionescu** - tudor.ionescu@student.jade-hs.de
- **Lea Gercken** - lea.gercken@student.jade-hs.de
- **Christin Schinke** - christin.schinke@student.jade-hs.de

## License

This project is licensed under the GNU General Public License v3.0.

Based on the `pypercept` library examples, licensed under GPL.

## Acknowledgments

- Jade University of Applied Sciences - Psychoacoustics 2 course
- Prof. Hansen for supervision
- pypercept library developers

## References

- Moore, B. C. J. (2012). An Introduction to the Psychology of Hearing
- Patterson, R. D. (1976). Auditory filter shapes derived with noise stimuli
