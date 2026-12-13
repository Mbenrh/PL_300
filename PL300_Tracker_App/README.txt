# 📊 PL-300 Study Tracker

**A desktop application to organize, track, and monitor your preparation for the Microsoft Power BI Data Analyst (PL-300) certification.**

The PL-300 Study Tracker is a lightweight Python desktop application designed to make certification preparation more structured and measurable. It combines a daily study roadmap, progress tracking, assessment scorecards, mistake analysis, and useful learning resources in one place.

---

## 🎯 Project Objectives

Preparing for the Microsoft PL-300 certification requires more than simply reading documentation. It involves understanding concepts, practicing in Power BI Desktop, evaluating performance, and continuously reviewing mistakes.

This application helps learners:

- Organize their revision with a structured 21-day study plan.
- Track completed and pending revision tasks.
- Monitor preparation progress through a progress bar.
- Record practice assessment and mock exam scores.
- Identify weak knowledge areas.
- Maintain a personal mistake log.
- Access useful Microsoft and Power BI learning resources.

---

## ✨ Features

### 1. 📅 Daily Study Plan

A structured three-week revision roadmap covering the main PL-300 topics.

Each study day includes:

- A daily learning objective.
- Recommended reading chapters.
- Relevant documentation links.
- Practical exercises and revision tasks.
- Personal notes and observations.
- Interactive checkboxes to track completed tasks.

**Progress tracking:**
- Automatically calculates completed tasks.
- Displays daily completion status.
- Shows overall revision progress.
- Saves progress automatically.
- Allows navigation between study days.
- Supports marking an entire day as completed or resetting it.

### 2. 📈 Assessment Scorecard

A dedicated section to monitor performance across the four official PL-300 skill domains:

| Domain | Description |
|---|---|
| Prepare the data | Data acquisition, transformation and preparation |
| Model the data | Data modeling, relationships and DAX |
| Visualize and analyze the data | Reports, dashboards and analytical features |
| Manage and secure Power BI | Workspaces, administration and security |

The scorecard includes:

- Initial practice assessment.
- Section-based knowledge checkpoint.
- Full mock examination.
- Final practice assessment.

Use it to compare your results and identify areas requiring additional revision.

### 3. 📝 Mistake Log

An important feature for learning from practice assessments and mock examinations.

Record your mistakes using four fields:

| Field | Purpose |
|---|---|
| Date | When the mistake occurred |
| Question | The question or topic |
| Constraint | The important requirement or condition you missed |
| Trap | Why your selected answer was incorrect |

You can add new mistakes, review existing entries, and delete entries when they are no longer needed.

**Recommended practice:** Never simply memorize the correct answer. Understand why the incorrect answer was tempting and what condition makes the correct answer appropriate.

### 4. 📚 Learning Resources

Quick access to useful PL-300 preparation resources, including:

- Microsoft Learn documentation.
- Official PL-300 study guide.
- Power BI Desktop.
- Power Query documentation.
- DAX Guide.
- SQLBI.
- Guy in a Cube.
- Official practice assessment.

Links open directly in your default browser.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.8+ | Main programming language |
| Tkinter | Desktop graphical user interface |
| ttk | UI components and progress bars |
| JSON | Local data persistence |
| pathlib | File and directory handling |
| webbrowser | Opening external learning resources |

**Architecture:** Standalone desktop application.

**Database:** Not required. Application data is stored locally in a JSON file.

**External dependencies:** None required to run the Python source code. Tkinter must be available in your Python installation.

---

## 📂 Project Structure

```text
PL300_Tracker_App/
│
├── pl300_tracker.py       # Main application source code
│
├── README.md              # Project documentation
│
├── README.txt             # Original quick-start notes
│
├── run_windows.bat        # Windows launcher
│
├── run_mac_linux.sh       # macOS/Linux launcher
│
├── pl300_tracker.spec     # PyInstaller configuration
│
├── dist/
│   └── pl300_tracker.exe  # Windows executable
│
└── build/                 # PyInstaller build artifacts
```

---

## 🚀 Installation and Setup

### Prerequisites

- Python 3.8 or higher.
- Tkinter (normally included with standard Python installations).
- Git (if cloning the repository).

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/PL_300.git
```

### Step 2: Navigate to the project

```bash
cd PL_300/PL300_Tracker_App
```

Adjust the path if you place the application in another directory.

### Step 3: Run the application

**Windows:**

Double-click:

```text
run_windows.bat
```

Or execute:

```bash
python pl300_tracker.py
```

**macOS / Linux:**

```bash
chmod +x run_mac_linux.sh
./run_mac_linux.sh
```

Alternatively:

```bash
python3 pl300_tracker.py
```

---

## 💾 Data Persistence

Your progress is saved automatically in a local JSON file:

```text
~/.pl300_tracker.json
```

On Windows, this normally corresponds to:

```text
C:\Users\YOUR_USERNAME\.pl300_tracker.json
```

The application stores:

- Completed and pending tasks.
- Daily personal notes.
- Assessment scores.
- Mistake log entries.

**Important:** Your personal progress is stored locally, not on GitHub. Cloning the repository on another computer starts with that computer's own local progress file.

Keep a backup of `.pl300_tracker.json` if you want to transfer your progress to another machine.

---

## 🖥️ Running Without Python

A standalone Windows executable is available in:

```text
dist/pl300_tracker.exe
```

Double-click the executable to launch the application.

The executable is platform-specific. Windows, macOS and Linux builds must be generated separately.

### Building the application yourself

Install PyInstaller:

```bash
pip install pyinstaller
```

Generate the executable:

```bash
pyinstaller --onefile --windowed pl300_tracker.py
```

The generated executable will be available inside the `dist/` directory.

---

## 📖 Suggested Study Workflow

1. Open the Daily Plan and select the current revision day.
2. Review the recommended reading materials.
3. Complete the practical Power BI exercises.
4. Mark completed tasks using the checkboxes.
5. Record your observations and difficulties in the notes section.
6. Enter your assessment results in the Scorecard.
7. Record incorrect answers in the Mistake Log.
8. Revisit weak domains before attempting another assessment.
9. Monitor your overall progress until you are ready for the certification exam.

---

## 🎓 About the PL-300 Certification

The Microsoft Power BI Data Analyst Associate certification validates skills in:

1. Prepare the data.
2. Model the data.
3. Visualize and analyze the data.
4. Manage and secure Power BI.

Official certification information:

https://learn.microsoft.com/credentials/certifications/power-bi-data-analyst-associate/

Official study guide:

https://learn.microsoft.com/credentials/certifications/resources/study-guides/pl-300

---

## 🤝 Contributing

Contributions and improvements are welcome!

If you want to improve the project:

1. Fork the repository.
2. Create a new feature branch.
3. Implement your changes.
4. Test the application.
5. Submit a pull request describing your improvements.

Potential future improvements include:

- Customizable study plans.
- More detailed score analytics.
- Exporting revision progress to PDF.
- Study reminders.
- Flashcards and quizzes.
- Interactive performance visualizations.
- Multiple user profiles.

---

## 👩‍💻 Author

Developed as a personal productivity project to support structured preparation for the **Microsoft PL-300 Power BI Data Analyst Associate certification**.

---

**Learn. Practice. Track. Improve. Pass your PL-300.** 🚀

