# Numerical Distance Task

This project examines the numerical distance effect using a numerical comparison task programmed in PsychoPy. Participants are presented with two single-digit numbers and asked to select the larger number as quickly and accurately as possible. The task compares reaction time and accuracy between small and large numerical distance conditions. An accompanying Python script summarizes and visualizes the behavioral data collected from four participants.

## Background
Numerical magnitude processing refers to the ability to represent and compare numerical quantities. A well-established phenomenon that reflects this cognitive process is the numerical distance effect: people take longer to compare numbers that are numerically close (e.g., 3 and 4) than numbers that are farther apart (e.g., 2 and 8). This effect was first demonstrated by Moyer and Landauer (1967) and provides insight into how numerical magnitudes are mentally represented and processed.

Understanding numerical magnitude processing is important because the ability to distinguish and compare numerical quantities is thought to support more complex mathematical skills, such as arithmetic and mathematical problem-solving. This ability is also important in everyday situations, such as comparing prices, quantities, or times. By examining how numerical distance influences reaction time and accuracy, this task provides a behavioral measure of the difficulty associated with comparing numerical magnitudes.

**Reference**

Moyer, R. S., & Landauer, T. K. (1967). Time required for judgements of numerical inequality. Nature, 215(5109), 1519–1520. https://doi.org/10.1038/2151519a0

## Hypothesis

Participants will respond more slowly when comparing numbers with a small numerical distance than when comparing numbers with a large numerical distance.

## Task Design

The experiment uses a within-subjects design with two numerical distance conditions:

| Condition | Distance | Experimental number pairs |
|---|---|---|
| Small | 1 or 2 | 2–3, 3–4, 6–7, 7–8, 3–5, 5–7 |
| Large | 5 or 6 | 1–6, 2–7, 3–8, 4–9, 1–7, 3–9 |

### Trial Structure

Each participant completes two blocks:

- Practice block: 8 trials (4 per condition)
- Experimental block: 48 trials (24 per condition)

Trial information is loaded from `experiment/conditions.csv`, and trial order is randomized separately within each block. The position of the larger number (left or right) is balanced across trials within each condition. The average numerical magnitude is matched across the two conditions.

### Trial Sequence

1. Fixation cross: 500 ms
2. Number presentation: Until a response is made or 3,000 ms have elapsed
3. Feedback: 500 ms (practice trials only)
4. Inter-trial interval: 500 ms

During practice trials, participants receive feedback indicating whether their response was correct, incorrect, or too slow. No feedback is provided during experimental trials.

### Response Keys

- Left arrow: Select the number on the left.
- Right arrow: Select the number on the right.
- Enter: Continue to the next block or finish the task.
- Escape: Exit the experiment while saving any completed trials.

Reaction time and response accuracy are recorded on each trial.

### Example Trial

```
  Fixation       Number comparison       Feedback*         ITI
+----------+    +-----------------+    +----------+    +----------+
|          |    |                 |    |          |    |          |
|    +     | -> |    3       4    | -> | Correct! | -> |          |
|          |    |                 |    |          |    |          |
+----------+    +-----------------+    +----------+    +----------+
   500 ms          Up to 3000 ms          500 ms          500 ms
```

*Feedback is presented during practice trials only.*

## Installation

First, clone this repository or download it by clicking **Code → Download ZIP** on GitHub and extracting the file. Keep the original folder structure. 

This project was developed and tested using the following versions:

- Python 3.10.11
- PsychoPy 2026.2.3
- pandas 2.3.3
- matplotlib 3.10.9

### Option 1: PsychoPy Standalone (Recommended)

Download and install PsychoPy Standalone from:
https://www.psychopy.org/download.html

The required libraries are included in the PsychoPy Standalone environment used to develop this project.

### Option 2: Python Environment

If using a separate Python 3.10 environment, install the required dependencies by running the following command from the project root directory:

```bash
pip install -r requirements.txt
```

## How to Run the Experiment

1. Open PsychoPy and switch to Coder view.
2. Open `experiment/numerical_distance.py`.
3. Click the Run button.
4. Enter a unique, anonymous participant ID and session number in the participant information dialog.
5. Follow the on-screen instructions to complete the practice and experimental trials.

Alternatively, from the project root directory, run:

```bash
python experiment/numerical_distance.py
```

Trial-level data are automatically saved in the `data/` folder after each completed trial.

The output filename follows this format:

`sub-{participant_nr}_ses-{session}.csv`

Use a unique participant ID and session combination for each run to avoid overwriting existing data.

To reproduce the original results, keep the four original participant data files unchanged and remove any additional test-run data before running the analysis.

## Data Dictionary

Each row in the raw data file represents one completed trial.

| Column | Description |
|---|---|
| participant_nr | Anonymous participant ID |
| session | Session number |
| trial | Sequential trial number across both blocks (1–56) |
| phase | Trial phase (practice or experimental) |
| condition | Numerical distance condition (small or large) |
| left_number | Number presented on the left |
| right_number | Number presented on the right |
| distance | Absolute numerical difference between the two numbers |
| correct_response | Correct response key (left or right) |
| response | Participant's response (left, right, or none) |
| correct | Response accuracy (1 = correct, 0 = incorrect or missed) |
| rt | Reaction time in seconds from stimulus onset; blank if no response is made |

## How to Run the Analysis

The analysis script automatically loads all CSV files from the `data/` folder.

To run the analysis:

1. Open `analysis/analyze.py` in PsychoPy Coder.
2. Click the Run button.
3. Close the first figure window to display the second figure.

Alternatively, from the project root directory, run:

```bash
python analysis/analyze.py
```

### Data Cleaning

- Practice trials are excluded from all analyses.
- Only correct responses are included in the reaction time analysis.
- Reaction times below 150 ms are excluded as anticipatory responses.
- All experimental trials are included in the accuracy analysis, with missed responses counted as incorrect.

### Output Files

The analysis script generates the following files:

| File | Description |
|---|---|
| results/tables/rt_summary.csv | Mean, SD, and trial count for reaction time by participant and condition |
| results/tables/accuracy_summary.csv | Mean, SD, and trial count for accuracy by participant and condition |
| results/tables/group_summary.csv | Group-level mean reaction time, SD, SEM, and participant count by condition |
| results/figures/mean_rt.png | Mean reaction time by condition with SEM error bars and individual participant means |
| results/figures/rt_distribution.png | Distribution of reaction times after data cleaning |

Existing output files are automatically updated each time the analysis script is run.

## Results

Data were collected from four participants, each completing 8 practice trials and 48 experimental trials. Of the 192 experimental trials, 14 (7.3%) were excluded from the reaction time analysis because of incorrect or missed responses. No additional trials were excluded based on the 150 ms cutoff, leaving 178 trials for the reaction time analysis.

| Condition | Mean RT (ms) | SEM (ms) | Mean accuracy |
|---|---|---|---|
| Small distance | 492.87 | 20.93 | 87.5% |
| Large distance | 464.94 | 21.34 | 97.9% |

### Figure 1. Mean Reaction Time by Numerical Distance

![Mean Reaction Time](results/figures/mean_rt.png)

Participants responded approximately 28 ms more slowly in the small distance condition than in the large distance condition, consistent with the predicted numerical distance effect. Three of the four participants showed this pattern. Accuracy was also lower in the small distance condition, suggesting that the slower responses were not simply due to a speed–accuracy trade-off.

Error bars represent ±1 SEM.

### Figure 2. Distribution of Reaction Times

![Reaction Time Distribution](results/figures/rt_distribution.png)

The distribution of reaction times was positively skewed, with responses concentrated around 400–500 ms. A smaller number of trials had longer reaction times, resulting in a right tail.

### Limitations

Given the small sample size (N = 4) and the absence of inferential statistical tests, the results should be interpreted as preliminary and descriptive.

Although the average numerical magnitude was matched across conditions, the digits 1 and 9 appeared only in the large distance condition. Participants may have used these digits as cues to respond more quickly without fully comparing the two numbers. Future studies could use a wider range of number pairs to reduce this potential confound.

## Repository Structure

```text
numerical_distance_task/
├── README.md
├── requirements.txt
├── experiment/
│   ├── numerical_distance.py
│   └── conditions.csv
├── data/
├── analysis/
│   └── analyze.py
└── results/
    ├── tables/
    │   ├── rt_summary.csv
    │   ├── accuracy_summary.csv
    │   └── group_summary.csv
    └── figures/
        ├── mean_rt.png
        └── rt_distribution.png
```
