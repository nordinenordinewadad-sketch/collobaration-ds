## Git workflow

`git status` checks the working tree, `git add` prepares selected changes, `git commit` records them in the local history, and `git push` publishes those commits to GitHub.

# Python Task Manager

A simple console application for organizing daily tasks.

## Features

- Add a task with a numbered title.
- Reject empty task titles.
- Display all tasks, with a clear message when the list is empty.
- Search task titles by case-insensitive keyword.
- Keep tasks in a Python list while the program is running.
- Use a repeating menu until the user exits.

## Steps completed

1. Built the console menu and task list in the single file `main.py`.
2. Added task creation and display.
3. Added keyword search and empty-input handling.
4. Published the first version to GitHub.
5. Improved search so keyword capitalization does not affect results.
6. Updated this README to document the final behavior.

## How to run in Visual Studio Code

1. Open this project folder in Visual Studio Code.
2. Open `main.py`.
3. Click **Run Python File** in the upper-right corner.
4. Follow the menu shown in the terminal.

You can also run the program from a terminal with:

```bash
python main.py
```

## Project structure

```text
task-manager/
├── main.py
└── README.md
```
