# Image Organizer Automation

## Project Description
A Python-based automation tool that automatically organizes image files into a separate folder.

## Features
- Supports JPG, JPEG, and PNG formats.
- Automatically creates an Images folder.
- Moves supported image files into the Images folder.
- Keeps other file types untouched.
- Prevents overwriting existing files.
- Displays the total number of images moved.

## Technologies Used
- Python
- OS Module
- Shutil Module

## Project Structure
```text
Task Automation/
│
├── file_organizer.py
├── README.md
│
└── Automation_Test/
    ├── Images/
    └── notes.txt
```

## How to Run

1. Install Python.
2. Download or clone this repository.
3. Open the project in VS Code.
4. Run:

```bash
python file_organizer.py
```

## Expected Output
```text
Moved: image1.jpg
Moved: image2.png
Total images moved: 2
File organization completed!
```

## Author
Junapudi Satish