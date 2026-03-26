import cx_Freeze
import sys
import os 
base = None

if sys.platform == 'win32':
    base = "Win32GUI"

os.environ['TCL_LIBRARY'] = r"C:\Users\swapnil dhage\AppData\Local\Programs\Python\Python313\tcl\tcl8.6"
os.environ['TK_LIBRARY'] = r"C:\Users\swapnil dhage\AppData\Local\Programs\Python\Python313\tcl\tk8.6"

executables = [cx_Freeze.Executable("Face_Recognition_Attendance_System_For_Employee.py", base=base, icon=r"F:\Hackthon\Face Recognition\face_recog1.ico")]


cx_Freeze.setup(
    name = "Face_Recognition_Attendance_System_For_Employee ",
    options = {"build_exe": {"packages":["tkinter","os"], "include_files":[r"F:\Hackthon\Face Recognition\face_recog1.ico",'tcl86t.dll','tk86t.dll', 'photos','Data','Database','attendance_report']}},
    version = "1.0",
    description = "Face Recognition Attendace System For Employee | Developed By Swapnil Dhage",
    executables = executables
    )