================================================================
                 PL-300 STUDY TRACKER
       Microsoft Power BI Data Analyst Certification
================================================================

PROJECT DESCRIPTION
-------------------

PL-300 Study Tracker is a desktop application developed in Python
to help learners organize, monitor, and manage their preparation
for the Microsoft Power BI Data Analyst Associate certification.

The application provides a structured 21-day revision plan,
assessment score tracking, mistake management, and direct access
to useful learning resources.

The objective is to make certification preparation more organized,
measurable, and effective.

================================================================
1. MAIN FEATURES
================================================================

[1] DAILY STUDY PLAN
--------------------

A structured 21-day revision roadmap covering important PL-300
topics.

Each day includes:
- Daily learning objectives.
- Recommended reading chapters.
- Relevant Microsoft Learn documentation.
- Practical Power BI exercises.
- Revision tasks and questions.
- Personal notes and observations.

Available actions:
- Navigate between study days.
- Mark individual tasks as completed.
- Mark an entire day as completed.
- Reset a day's progress.
- Write personal notes.
- Track overall completion percentage.

The application automatically calculates your revision progress.


[2] ASSESSMENT SCORECARD
------------------------

Track your performance through four PL-300 knowledge domains:

- Prepare: Prepare the data.
- Model: Model the data.
- Visualize: Visualize and analyze the data.
- Manage: Manage and secure Power BI.

Four assessment checkpoints are provided:

- Day 1: Initial practice assessment.
- Day 14: Section 4 quiz (/15).
- Day 17: Full mock examination (/50).
- Day 19: Second practice assessment.

You can enter your scores for each domain and monitor your
performance throughout your preparation.

Suggested targets:
- Section 4 quiz: 13+/15.
- Full mock examination: 35+/50.
- Full mock examination: 45+/50 for a stronger readiness target.


[3] MISTAKE LOG
---------------

Record and analyze mistakes made during practice assessments
and mock examinations.

Each entry contains:

- Date: When the mistake occurred.
- Question: The question or topic.
- Constraint: The important condition that was overlooked.
- Trap: Why the incorrect answer was selected.

Available actions:
- Add new mistakes.
- View recorded mistakes.
- Delete selected entries.

The purpose is to understand mistakes rather than simply memorize
correct answers.


[4] LEARNING RESOURCES
----------------------

The application provides direct links to useful preparation
resources:

- Official Microsoft PL-300 Study Guide.
- Microsoft certification exam page.
- Microsoft Learn training course.
- Official practice assessment.
- DAX Guide.
- SQLBI.
- Guy in a Cube.
- Power BI Desktop download.

Click a resource to open it in your default web browser.

================================================================
2. TECHNOLOGIES USED
================================================================

Programming Language:
- Python 3.8+

GUI Framework:
- Tkinter
- Tkinter ttk

Data Storage:
- JSON

Python Standard Libraries:
- json
- webbrowser
- tkinter
- pathlib

Additional Packaging Tool:
- PyInstaller (optional)

The application does not require an external database or
third-party Python packages to run from source.

================================================================
3. PROJECT STRUCTURE
================================================================

PL300_Tracker_App/
|
|-- pl300_tracker.py
|     Main Python application.
|
|-- README.txt
|     Project documentation and installation instructions.
|
|-- pl300_tracker.spec
|     PyInstaller configuration.
|
|-- run_windows.bat
|     Windows application launcher.
|
|-- run_mac_linux.sh
|     macOS/Linux application launcher.
|
|-- dist/
|     Contains the packaged executable.
|
|     |-- pl300_tracker.exe
|
|-- build/
      Contains PyInstaller build files.


================================================================
4. SYSTEM REQUIREMENTS
================================================================

Minimum requirements:

- Python 3.8 or higher.
- Windows, macOS, or Linux.
- Tkinter installed and available.
- Internet connection for opening online resources.

On Windows, when installing Python, make sure to select:

"Add python.exe to PATH"

Tkinter is normally included with standard Python installations.


================================================================
5. INSTALLATION AND EXECUTION
================================================================

OPTION A: RUN ON WINDOWS
------------------------

1. Download or clone the project repository.

2. Open the project directory.

3. Double-click:

   run_windows.bat

Alternatively, open PowerShell or Command Prompt:

   cd path\to\PL300_Tracker_App

   python pl300_tracker.py


OPTION B: RUN ON MACOS / LINUX
------------------------------

Open a terminal inside the project directory.

Make the launcher executable:

   chmod +x run_mac_linux.sh

Run the application:

   ./run_mac_linux.sh

Alternatively:

   python3 pl300_tracker.py


OPTION C: RUN WITHOUT INSTALLING PYTHON
----------------------------------------

A Windows executable is provided in:

   dist/pl300_tracker.exe

Double-click the executable to launch the application.

Note: The executable is platform-specific. A separate build
is required for macOS or Linux.


================================================================
6. BUILD YOUR OWN EXECUTABLE
================================================================

The application can be packaged using PyInstaller.

Step 1: Install PyInstaller.

   pip install pyinstaller

Step 2: Navigate to the project directory.

Step 3: Execute:

   pyinstaller --onefile --windowed pl300_tracker.py

Step 4: Find the generated executable inside:

   dist/

IMPORTANT:

Build the executable on the operating system where it will
be used.


================================================================
7. DATA STORAGE AND PERSISTENCE
================================================================

The application automatically saves your progress in a JSON file.

Storage location:

   ~/.pl300_tracker.json

On Windows:

   C:\Users\YOUR_USERNAME\.pl300_tracker.json

The file contains:

- Completed daily tasks.
- Personal notes.
- Assessment scores.
- Mistake log entries.

Data is saved automatically when changes are made and when
the application is closed.

IMPORTANT:

Your progress is stored locally on your computer.

It is NOT automatically synchronized with GitHub or other devices.

To transfer your progress to another computer, copy the JSON
file to the corresponding user directory on that computer.

Keep a backup of this file to avoid losing your progress.


================================================================
8. RECOMMENDED STUDY WORKFLOW
================================================================

For an effective PL-300 preparation experience:

STEP 1:
Open the Daily Plan and select your current revision day.

STEP 2:
Review the recommended learning materials.

STEP 3:
Complete the practical exercises using Power BI Desktop.

STEP 4:
Mark completed tasks and update your personal notes.

STEP 5:
Record your assessment results in the Scorecard.

STEP 6:
Add incorrect answers to the Mistake Log.

STEP 7:
Identify your weakest knowledge domains.

STEP 8:
Revisit difficult topics and repeat practical exercises.

STEP 9:
Complete the final practice assessment and evaluate
your readiness for the certification examination.


================================================================
9. PL-300 EXAM DOMAINS
================================================================

The Microsoft Power BI Data Analyst certification covers
four major skill areas:

1. PREPARE THE DATA
   - Get data from different sources.
   - Clean and transform data.
   - Configure data loading.

2. MODEL THE DATA
   - Design data models.
   - Create relationships.
   - Implement DAX calculations.
   - Optimize model performance.

3. VISUALIZE AND ANALYZE THE DATA
   - Create reports and dashboards.
   - Configure visualizations.
   - Implement interactive reports.
   - Analyze data and identify insights.

4. MANAGE AND SECURE POWER BI
   - Manage workspaces.
   - Configure refresh and gateways.
   - Implement security.
   - Manage and distribute Power BI content.


================================================================
10. OFFICIAL LEARNING RESOURCES
================================================================

Microsoft PL-300 Study Guide:
https://learn.microsoft.com/credentials/certifications/resources/study-guides/pl-300

Microsoft Certification:
https://learn.microsoft.com/credentials/certifications/data-analyst-associate/

Microsoft Learn Training:
https://learn.microsoft.com/training/courses/pl-300t00

Power BI Desktop:
https://powerbi.microsoft.com/desktop

DAX Guide:
https://dax.guide/

SQLBI:
https://www.sqlbi.com/

Guy in a Cube:
https://www.youtube.com/@GuyInACube


================================================================
11. CONTRIBUTION
================================================================

Contributions, suggestions, and improvements are welcome.

To contribute:

1. Fork the repository.
2. Clone your fork.
3. Create a new branch.
4. Implement your improvements.
5. Test your changes.
6. Submit a pull request.

Possible future improvements:

- Customizable revision plans.
- Additional practice assessments.
- PDF progress reports.
- Performance charts.
- Study reminders.
- Flashcards and interactive quizzes.
- Multiple study profiles.


================================================================
12. AUTHOR AND PROJECT INFORMATION
================================================================

Project Name: PL-300 Study Tracker

Project Type: Desktop Productivity Application

Programming Language: Python

Framework: Tkinter

Purpose: Microsoft PL-300 Certification Preparation

Version: 1.0

Developed as a personal productivity tool to support structured
learning, practice assessment tracking, and continuous improvement
during PL-300 certification preparation.

 
