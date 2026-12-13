PL-300 Study Tracker (desktop app)
Requires Python 3.8+ (python.org; on Windows tick "Add python.exe to PATH"). Tkinter is included.
Windows: double-click run_windows.bat      Mac/Linux: ./run_mac_linux.sh
Or: python pl300_tracker.py
Progress saves automatically to ~/.pl300_tracker.json (your user folder).

To make a standalone .exe/.app (no Python needed on the target PC), build on that OS:
  pip install pyinstaller
  pyinstaller --onefile --windowed pl300_tracker.py
The app appears in the dist folder.
