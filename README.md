# Exam Revision Tracker

A simple CLI tool to track your exam revision progress.

## Features
- Tracks progress for "Chapitre" and "TD" for each module.
- Shows days remaining until each exam.
- Visual progress bars.
- Customizable total counts for each module.
- Saves progress automatically to `revision_data.json`.

## Preview

**Main Menu:**
```text
==========================================
      EXAM REVISION TRACKER (ING3 IA)     
==========================================

1. Show Status
2. Update Progress
3. Configure Module (Set Totals)
4. Exit

Select an option (1-4): 
```

**Status View:**
```text
==========================================
      EXAM REVISION TRACKER (ING3 IA)     
==========================================

--- Current Status ---

COMPIL (Exam: 06/01/2026 - 19 days left)
  Chapitre: [██████████----------] 50% (5/10)
  TD:       [████----------------] 20% (2/10)

PLD (Exam: 08/01/2026 - 21 days left)
  Chapitre: [--------------------] 0% (0/10)
  TD:       [--------------------] 0% (0/10)
```

**Configure Module View:**
```text
==========================================
      EXAM REVISION TRACKER (ING3 IA)     
==========================================

--- Configure Module (Set Totals) ---
1. COMPIL
2. PLD
...

Select module number (or Enter to cancel): 1

Configuring COMPIL
Current Totals - Chapitre: 10, TD: 10
Enter new total for Chapitre (current: 10): 12
Enter new total for TD (current: 10): 7
Configuration updated!
```


## Usage

1. **Run from Terminal**:
   Open your terminal (PowerShell or CMD), navigate to the folder, and run:
   ```bash
   python revision_tracker.py
   ```

2. **Configure Modules**: 
   - Select option `3` to set the total number of Chapitres and TDs for each module (since they vary).

3. **Update Progress**:
   - Select option `2` as you finish studying a Chapitre or TD to update your progress.

4. **Check Status**:
   - Select option `1` to see your overall progress and exam dates.

## Data & Configuration
- **Progress Data**: Stored in `revision_data.json`. This file tracks what you have done.
- **Default Configuration**: Stored in `modules_config.json`. 
  - If you want to reset the tool or give it to a friend, edit `modules_config.json` with the correct modules and dates.
  - When the tool runs for the first time (or if `revision_data.json` is deleted), it loads the settings from `modules_config.json`.
