import pandas as pd
import matplotlib.pyplot as plt
import os
import glob

# FILE PATH
_thisDir = os.path.dirname(os.path.abspath(__file__))
os.chdir(_thisDir)

# LOAD DATA
files = glob.glob("../data/*.csv")
data_list = []

for file in files:
    df = pd.read_csv(file)
    data_list.append(df)

data = pd.concat(data_list, ignore_index=True)

# DATA CLEANING: Exclude practice trials
experimental_data = data[data['phase'] == 'experimental']

# Include only correct responses in the RT analysis
rt_data = experimental_data[experimental_data['correct'] == 1]

# Exclude RTs below 150 ms as anticipatory responses
rt_data = rt_data[rt_data['rt'] >= 0.15]

# SUMMARY STATISTICS
rt_summary = rt_data.groupby(['participant_nr', 'condition'])['rt'].agg(['mean', 'std', 'count'])

# Include all experimental trials in the accuracy analysis
# Missed responses are counted as incorrect
accuracy_summary = experimental_data.groupby(['participant_nr', 'condition'])['correct'].agg(['mean', 'std', 'count'])

# SAVE SUMMARY STATISTICS
rt_summary.to_csv("../results/tables/rt_summary.csv")
accuracy_summary.to_csv("../results/tables/accuracy_summary.csv")

# GROUP-LEVEL STATISTICS
group_summary = rt_summary.groupby('condition')['mean'].agg(['mean', 'std', 'sem', 'count'])
group_summary.to_csv("../results/tables/group_summary.csv")

# FIGURE 1: MEAN REACTION TIME
plt.figure()

plt.bar(group_summary.index, group_summary['mean'], yerr=group_summary['sem'], capsize=5)

plt.xlabel("Numerical Distance")
plt.ylabel("Mean Reaction Time (s)")
plt.title("Reaction Time by Numerical Distance")

# Add individual participant means
plt.scatter(rt_summary.index.get_level_values('condition'),
            rt_summary['mean'], color='black',
            label='Individual participants')

plt.legend()

plt.savefig("../results/figures/mean_rt.png")
plt.show()

# FIGURE 2: REACTION TIME DISTRIBUTION
plt.figure()

plt.hist(rt_data['rt'], bins=20, label='All correct trials')
plt.legend()

plt.xlabel("Reaction Time (s)")
plt.ylabel("Frequency")
plt.title("Distribution of Reaction Times")

plt.savefig("../results/figures/rt_distribution.png")
plt.show()