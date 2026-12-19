import pandas as pd
from psychopy.gui import DlgFromDict
from psychopy.visual import Window, TextStim
from psychopy.core import quit, wait
from psychopy.hardware.keyboard import Keyboard
import os

# FILE PATH
_thisDir = os.path.dirname(os.path.abspath(__file__))
os.chdir(_thisDir)

# SETTINGS
FIXATION_DURATION = 0.5
RESPONSE_TIMEOUT = 3.0
FEEDBACK_DURATION = 0.5
ITI_DURATION = 0.5
LEFT_KEY = 'left'
RIGHT_KEY = 'right'
# Number of trials is set by the rows in conditions.csv:
# 8 practice trials and 48 experimental trials

# PARTICIPANT INFO
exp_info = {'participant_nr': '', 'session': '001'}
dlg = DlgFromDict(exp_info)

if not dlg.OK:
    print("User pressed 'Cancel'!")
    quit()

# WINDOW & KEYBOARD
win = Window(size=(1000, 600), fullscr=False, color="black", units="height")
kb = Keyboard()

# WELCOME ROUTINE
welcome_txt = TextStim(win, text="Welcome to this experiment!", color="white", height=0.05)

welcome_txt.draw()
win.flip()
wait(2)

# INSTRUCTION ROUTINE
instruct = TextStim(
    win,
    text="In this task, you will see two numbers on the screen.\n\n"
         "Your task is to choose the larger number as quickly "
         "and accurately as possible.\n\n"
         "Press the LEFT arrow key if the left number is larger.\n"
         "Press the RIGHT arrow key if the right number is larger.\n\n"
         "Press ENTER to begin the practice trials.",
    color="white",
    height=0.035,
    wrapWidth=1.2
)

instruct.draw()
win.flip()
kb.clearEvents()
keys = kb.waitKeys(keyList=['return', 'escape'], waitRelease=False)

if keys[0].name == 'escape':
    win.close()
    quit()

# STIMULI
fixation = TextStim(win, text="+", color="white", height=0.08)
left_number = TextStim(win, text="", pos=(-0.3, 0), color="white", height=0.15)
right_number = TextStim(win, text="", pos=(0.3, 0), color="white", height=0.15)
feedback = TextStim(win, text="", color="white", height=0.05)

# LOAD TRIALS
trials = pd.read_csv("conditions.csv")

practice_trials = trials[trials['phase'] == 'practice']
experimental_trials = trials[trials['phase'] == 'experimental']

# RANDOMIZATION
practice_trials = practice_trials.sample(frac=1)
experimental_trials = experimental_trials.sample(frac=1)

# DATA STORAGE
filename = f"../data/sub-{exp_info['participant_nr']}_ses-{exp_info['session']}.csv"

results = pd.DataFrame(columns=[
    "participant_nr", "session", "trial", "phase",
    "condition", "left_number", "right_number",
    "distance", "correct_response", "response",
    "correct", "rt"])
    
# ESCAPE FUNCTION
def check_escape():
    if kb.getKeys(['escape'], waitRelease=False):
        results.to_csv(filename, index=False)
        win.close()
        quit()

# TRIAL FUNCTION
def run_trials(trial_list):
    for idx, row in trial_list.iterrows():
        # Fixation
        fixation.draw()
        win.flip()
        wait(FIXATION_DURATION)
        check_escape()
        
        # Number presentation
        left_number.text = str(row['left_number'])
        right_number.text = str(row['right_number'])

        left_number.draw()
        right_number.draw()

        kb.clearEvents()
        win.callOnFlip(kb.clock.reset)
        win.flip()

        # RESPONSE
        keys = kb.waitKeys(
            maxWait=RESPONSE_TIMEOUT,
            keyList=[LEFT_KEY, RIGHT_KEY, 'escape'],
            waitRelease=False
        )

        if not keys:
            response = "none"
            rt = None
            correct = 0

        elif keys[0].name == 'escape':
            results.to_csv(filename, index=False)
            win.close()
            quit()

        else:
            response = keys[0].name
            rt = keys[0].rt
            correct = int(response == row['correct_response'])
            
        # SAVE DATA
        results.loc[len(results)] = [
            exp_info['participant_nr'],
            exp_info['session'],
            len(results) + 1,
            row['phase'],
            row['condition'],
            row['left_number'],
            row['right_number'],
            row['distance'],
            row['correct_response'],
            response,
            correct,
            rt
        ]

        results.to_csv(filename, index=False)

        # PRACTICE FEEDBACK
        if row['phase'] == 'practice':
            if response == 'none':
                feedback.text = "Too slow!"
            elif correct == 1:
                feedback.text = "Correct!"
            else:
                feedback.text = "Incorrect!"

            feedback.draw()
            win.flip()
            wait(FEEDBACK_DURATION)

        # INTER-TRIAL INTERVAL
        win.flip()
        wait(ITI_DURATION)
        check_escape()

# RUN PRACTICE TRIALS
run_trials(practice_trials)

# TRANSITION SCREEN
transition = TextStim(
    win,
    text="Practice is complete!\n\n"
         "You will now begin the main experiment.\n\n"
         "Please respond as quickly and accurately as possible.\n"
         "You will no longer receive feedback.\n\n"
         "Press ENTER to continue.",
    color="white",
    height=0.035,
    wrapWidth=1.2
)

transition.draw()
win.flip()
kb.clearEvents()
keys = kb.waitKeys(keyList=['return', 'escape'])

if keys[0].name == 'escape':
    results.to_csv(filename, index=False)
    win.close()
    quit()
    
# RUN EXPERIMENTAL TRIALS
run_trials(experimental_trials)

# END SCREEN
end_txt = TextStim(
    win,
    text="Task complete!\n\n"
         "Thank you for participating!\n\n"
         "Press ENTER to finish.",
    color="white",
    height=0.05
)

end_txt.draw()
win.flip()
kb.clearEvents()
kb.waitKeys(keyList=['return', 'escape'])

results.to_csv(filename, index=False)
win.close()
quit()