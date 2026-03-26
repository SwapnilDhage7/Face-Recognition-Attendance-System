🎯 Face Recognition Attendance System
<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/OpenCV-4.x-green?style=for-the-badge&logo=opencv" />
  <img src="https://img.shields.io/badge/MySQL-8.0-orange?style=for-the-badge&logo=mysql" />
  <img src="https://img.shields.io/badge/Tkinter-GUI-purple?style=for-the-badge" />
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" />
</p>
> An AI-powered, real-time employee/student attendance management system using facial recognition — built with Python, OpenCV, and MySQL.
---
📸 Screenshots
Main Dashboard	Face Recognition	Attendance Report
(Dark futuristic UI with module cards)	(Live webcam with face bounding boxes)	(Table view with export options)
---
✨ Features
Real-Time Face Recognition — Detects and identifies faces via webcam using OpenCV's LBPH algorithm
Automatic Attendance Marking — Records Entry/Exit with timestamp and date to both CSV and MySQL
Anti-Duplicate Check — Prevents marking the same person twice in one session
Text-to-Speech Greetings — Speaks a personalised welcome/goodbye message on recognition
Employee Registration — Add new employees with details and capture face images
Model Training — One-click ML model training from captured face images
Attendance Dashboard — View, search, import, and export attendance records
Weekly Excel Report — Styled multi-sheet `.xlsx` report with week-by-week breakdowns
SMS Notifications — Twilio integration to send OTP and absence alerts via SMS
Time Slot Manager — Configure entry/exit time windows
Dark Futuristic UI — Modern card-based dashboard with live clock
---
🏗️ Project Structure
```
Face-Recognition-Attendance-System/
│
├── main.py                    # Application entry point & main dashboard
├── face_recognition.py        # Core face recognition & attendance marking logic
├── emp_detail.py              # Employee registration & face image capture
├── train.py                   # LBPH model training
├── attendance.py              # Attendance view, CSV/Excel export, SMS alerts
├── time_slot.py               # Time slot configuration manager
├── register.py                # User registration (login system)
├── developer.py               # Developer credits page
├── help.py                    # Help desk page
├── setup.py                   # cx_Freeze build config (create .exe)
│
├── classifier.xml             # Trained LBPH face recognizer model
├── haarcascade_frontalface_default.xml  # OpenCV face detection cascade
├── face_recog1.ico            # Application icon
├── face_recognition_system.mwb         # MySQL Workbench schema
│
├── Data/                      # Captured face images for training
│   └── <Name>.<ID>.<count>.jpg
│
├── photos/                    # UI background and decorative images
│
└── attendance_report/
    └── employee_attendance.csv         # Auto-generated attendance log
```
---
🛠️ Tech Stack
Layer	Technology
Language	Python 3.10+
GUI	Tkinter
Face Detection	OpenCV Haar Cascade
Face Recognition	OpenCV LBPH Face Recognizer
Image Processing	Pillow (PIL)
Database	MySQL 8.0
Excel Reports	openpyxl
SMS Alerts	Twilio
Text-to-Speech	pyttsx3
Packaging	cx_Freeze
---
⚙️ Prerequisites
Python 3.10 or higher
MySQL Server 8.0+
A working webcam
---
🚀 Installation & Setup
1. Clone the repository
```bash
git clone https://github.com/your-username/face-recognition-attendance-system.git
cd face-recognition-attendance-system
```
2. Install dependencies
```bash
pip install opencv-python opencv-contrib-python pillow mysql-connector-python pyttsx3 openpyxl twilio numpy
```
3. Set up the MySQL database
Open MySQL Workbench and run the following SQL, or import `face_recognition_system.mwb`:
```sql
CREATE DATABASE face_recognition_system;
USE face_recognition_system;

CREATE TABLE employee (
    Employee_ID INT PRIMARY KEY,
    Name        VARCHAR(100),
    Department  VARCHAR(100),
    Phone       VARCHAR(20),
    Email       VARCHAR(100)
);

CREATE TABLE attendance (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    Name        VARCHAR(100),
    Employee_ID INT,
    Time        VARCHAR(20),
    Date        VARCHAR(20),
    Status      VARCHAR(20)
);

CREATE TABLE register (
    First_Name VARCHAR(50),
    Last_Name  VARCHAR(50),
    Email      VARCHAR(100) PRIMARY KEY,
    Contact    VARCHAR(20),
    Password   VARCHAR(100)
);
```
4. Configure database credentials
Open `face_recognition.py` and `attendance.py`, and update:
```python
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_PASSWORD",   # ← change this
    database="face_recognition_system"
)
```
5. (Optional) Configure Twilio SMS
In `attendance.py`, replace the placeholder credentials with your own:
```python
TWILIO_ACCOUNT_SID = "your_account_sid"
TWILIO_AUTH_TOKEN  = "your_auth_token"
TWILIO_FROM_NUMBER = "+1XXXXXXXXXX"
```
6. Create required folders
```bash
mkdir Data photos attendance_report
```
7. Run the application
```bash
python main.py
```
---
📖 How to Use
Step 1 — Register an Employee
Click Student Details → fill in the form → click Take Photo to capture face images. Images are saved to the `Data/` folder.
Step 2 — Train the Model
Click Train Face → click Train Data. This reads all images in `Data/` and writes a trained `classifier.xml`.
Step 3 — Run Face Recognition
Click Face Detector → click Face Recognition. The webcam opens, detects faces, and marks attendance automatically. Press ESC to stop.
Step 4 — View Attendance
Click Attendance to open the dashboard. You can:
Search by name, date, or status
Import/export CSV
Generate a formatted weekly Excel report
---
📂 Face Image Naming Convention
Images in the `Data/` folder must follow this format:
```
<Name>.<Employee_ID>.<count>.jpg
```
Example:
```
John.1.1.jpg
John.1.2.jpg
Jane.2.1.jpg
```
The model uses the numeric `Employee_ID` (second segment) for recognition and database lookup.
---
🏢 Time Slot Configuration
Use the Time Slots module to configure the valid Entry and Exit windows. The face recognition module checks the current time against these windows before marking attendance.
Default logic in `face_recognition.py`:
Entry — before `16:10:00`
Exit — after `10:10:00`
---
📦 Building an Executable (Windows)
```bash
python setup.py build
```
The built `.exe` will appear in the `build/` folder. Requires `tcl86t.dll` and `tk86t.dll` in the same directory (included in this repo).
---
🔒 Security Notes
Do not commit real credentials to GitHub. Use environment variables or a `.env` file for passwords and Twilio keys.
Add a `.gitignore` to exclude sensitive files:
```gitignore
# Credentials & secrets
*.env
config.py

# Large data files
Data/
attendance_report/
*.csv

# Build output
build/
dist/

# Python cache
__pycache__/
*.pyc
*.pyo

# IDE
.vscode/
.idea/
```
---
👨‍💻 Developer
Mr. Swapnil Amol Dhage
B.Tech in Computer Engineering
Role: Coding & Testing
📧 swapnildhage339@gmail.com

---
📄 License
This project is licensed under the MIT License.
---
🤝 Contributing
Pull requests are welcome! For major changes, please open an issue first to discuss what you'd like to change.
Fork the repo
Create your feature branch (`git checkout -b feature/AmazingFeature`)
Commit your changes (`git commit -m 'Add some AmazingFeature'`)
Push to the branch (`git push origin feature/AmazingFeature`)
Open a Pull Request
---
<p align="center">Made with ❤️ for a Hackathon project</p>
