import platform
import datetime
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from PIL import Image, ImageTk
import cv2
import mysql.connector
from time import strftime
import time
import os
import pyttsx3
from datetime import datetime
import threading

class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Recognition")
        self.root.geometry("1530x790+0+0")
        self.root.configure(bg='white')
        
        # Attendance tracking flags
        self.attendance_marked_today = set()
        
        # Initialize text-to-speech
        self.init_tts()
        
        # Cross-platform icon handling
        self.set_window_icon()
        
        # Title bar
        title_lb = Label(self.root, text="", font=("Times New Roman", 30, "bold"), 
                        bg="white", fg="darkblue")
        title_lb.place(x=0, y=0, width=1530, height=55)

        # Left image
        self.load_left_image()
        
        # Right image with button
        self.load_right_image()

        # Status label
        self.status_label = Label(self.root, text="Ready for Face Recognition", 
                                 font=("Times New Roman", 16), bg="lightgreen", fg="black")
        self.status_label.place(x=800, y=20, width=730, height=30)

    def init_tts(self):
        """Initialize text-to-speech with better error handling"""
        try:
            self.engine = pyttsx3.init()
            self.engine.setProperty('rate', 150)
            self.engine.setProperty('volume', 1.0)
            
            # Set voice (Windows)
            voices = self.engine.getProperty('voices')
            if voices:
                self.engine.setProperty('voice', voices[0].id)
            
            print("TTS initialized successfully")
        except Exception as e:
            print(f"TTS initialization failed: {e}")
            self.engine = None

    def speak(self, text):
        """Text-to-speech functionality with threading to avoid blocking"""
        if not self.engine:
            print(f"TTS: {text}")
            return
            
        def speak_thread():
            try:
                self.engine.say(text)
                self.engine.runAndWait()
            except Exception as e:
                print(f"TTS Error: {e}")
        
        thread = threading.Thread(target=speak_thread, daemon=True)
        thread.start()

    def load_left_image(self):
        """Load left image with better error handling"""
        try:
            img1_top = Image.open(r"F:\Hackthon\Face Recognition\photos\face10.jpg")
            img1_top = img1_top.resize((800, 700), Image.Resampling.LANCZOS)
            self.photoimg1_top = ImageTk.PhotoImage(img1_top)
            f_lb = Label(self.root, image=self.photoimg1_top)
            f_lb.place(x=0, y=55, width=800, height=700)
        except Exception as e:
            print(f"Error loading left image: {e}")
            f_lb = Label(self.root, text="Image not found", bg="gray", fg="white", 
                        font=("Arial", 20))
            f_lb.place(x=0, y=55, width=800, height=700)

    def load_right_image(self):
        """Load right image with button"""
        try:
            img2_top = Image.open(r"F:\Hackthon\Face Recognition\photos\face11.jpg")
            img2_top = img2_top.resize((860, 700), Image.Resampling.LANCZOS)
            self.photoimg2_top = ImageTk.PhotoImage(img2_top)
            self.f_lb_right = Label(self.root, image=self.photoimg2_top)
            self.f_lb_right.place(x=800, y=55, width=860, height=700)
        except Exception as e:
            print(f"Error loading right image: {e}")
            self.f_lb_right = Label(self.root, text="Image not found", bg="gray", fg="white",
                                   font=("Arial", 20))
            self.f_lb_right.place(x=800, y=55, width=860, height=700)

        # Face Recognition button
        b1 = Button(self.f_lb_right, command=self.face_recog, text="Face Recognition", 
                   cursor="hand2", font=("Times New Roman", 25, "bold"), 
                   bg="green", fg="white", relief=RAISED, bd=5)
        b1.place(x=370, y=600, width=250, height=70)

    def set_window_icon(self):
        """Set window icon cross-platform"""
        try:
            icon_path = r"F:\Hackthon\Face Recognition\face_recog1.ico"
            if platform.system() == "Windows" and os.path.exists(icon_path):
                self.root.wm_iconbitmap(icon_path)
            print("Icon set successfully")
        except Exception as e:
            print(f"Could not set window icon: {e}")

    def get_today_date(self):
        """Get today's date string"""
        return datetime.now().strftime("%d/%m/%Y")

    def mark_attendance(self, name, emp_id):           
        try:
            today_date = self.get_today_date()
            now = datetime.now()
            time_str = now.strftime("%H:%M:%S")
            current_time = now.time()

            # Check if already marked today
            key = f"{name}_{emp_id}_{today_date}"
            if key in self.attendance_marked_today:
                print(f"[INFO] Attendance already marked today for {name}")
                return False

            entry_cutoff = datetime.strptime("16:10:00", "%H:%M:%S").time()
            exit_start = datetime.strptime("10:10:00", "%H:%M:%S").time()

            csv_file = r"F:\Hackthon\attendance_report\employee_attendance.csv"
            os.makedirs(os.path.dirname(csv_file) if csv_file else "attendance_report", exist_ok=True)
            
            # Create CSV if not exists
            if not os.path.exists(csv_file):
                with open(csv_file, "w", newline='', encoding='utf-8') as f:
                    f.write("Name,Employee_ID,Time,Date,Status\n")

            # Determine status
            status_to_mark = None
            if current_time <= entry_cutoff:
                status_to_mark = "Entry"
            elif current_time >= exit_start:
                status_to_mark = "Exit"

            if status_to_mark:
                # Write to CSV
                with open(csv_file, "a", newline='', encoding='utf-8') as f:
                    f.write(f'"{name}","{emp_id}","{time_str}","{today_date}","{status_to_mark}"\n')

                # Write to MySQL
                try:
                    conn = mysql.connector.connect(
                        host="localhost",
                        user="root",
                        password="Swapnil@09",
                        database="face_recognition_system"
                    )
                    my_cursor = conn.cursor()
                    my_cursor.execute("INSERT INTO attendance (Name, Employee_ID, Time, Date, Status) VALUES (%s, %s, %s, %s, %s)",
                        (name, emp_id, time_str, today_date, status_to_mark)
                    )
                    conn.commit()
                    conn.close()
                    
                    # Mark as attended
                    self.attendance_marked_today.add(key)
                    
                    # Show message and speak
                    if status_to_mark == "Entry":
                        msg = f"Good morning, welcome {name}!"
                        self.status_label.config(text=f"✓ Entry marked for {name} at {time_str}", bg="lightgreen")
                        self.speak(msg)
                        messagebox.showinfo("Success!", f"{msg}\nEntry marked at {time_str}")
                        
                    else:
                        msg = f"Goodbye {name}, have a great evening!"
                        self.status_label.config(text=f"✓ Exit marked for {name} at {time_str}", bg="lightblue")
                        self.speak(msg)
                        messagebox.showinfo("Success!", f"{msg}\nExit marked at {time_str}")
                        

                    print(f"[SUCCESS] {status_to_mark} recorded for {name} ({emp_id}) - {time_str}")
                    return True

                except mysql.connector.Error as db_err:
                    print(f"Database error: {db_err}")
                    messagebox.showerror("Database Error", f"Failed to save to database:\n{db_err}")
                    return False

            else:
                print(f"[INFO] Outside marking time for {name}")
                self.status_label.config(text=f"⏰ Outside marking time for {name}", bg="yellow")
                return False

        except Exception as e:
            print(f"Error while marking attendance: {e}")
            self.status_label.config(text=f"✗ Error: {str(e)[:50]}", bg="red")
            return False

    def face_recog(self):
        def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, text, clf):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)
            coordinates = []

            for (x, y, w, h) in features:
                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)
                id_, predict = clf.predict(gray_image[y:y + h, x:x + w])
                confidence = int(100 * (1 - predict / 300))
                
                print(f"Detected ID: {id_}, Confidence: {confidence}%")
                
                try:
                    conn = mysql.connector.connect(
                        host="localhost", 
                        user="root", 
                        password="Swapnil@09", 
                        database="face_recognition_system"
                    )
                    my_cursor = conn.cursor()
                    my_cursor.execute("SELECT Name,Employee_ID FROM employee WHERE Employee_ID = %s", (id_,))
                    result = my_cursor.fetchone()
                    
                    if result is not None and confidence >= 65:
                        name, emp_id = result[0], result[1]
                        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)
                        cv2.putText(img, f"Name: {name}", (x, y - 55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                        cv2.putText(img, f"ID: {emp_id}", (x, y - 30), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                        cv2.putText(img, f"Confidence: {confidence}%", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                        
                        # Mark attendance in main thread
                        if self.mark_attendance(name, emp_id):
                            cv2.putText(img, "ATTENDANCE MARKED!", (x, y + h + 25), 
                                      cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 255, 0), 3)
                    else:
                        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 3)
                        cv2.putText(img, "Unknown Face", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                        cv2.putText(img, f"Conf: {confidence}%", (x, y + h + 25), cv2.FONT_HERSHEY_COMPLEX, 0.7, (0, 0, 255), 2)

                except Exception as err:
                    print(f"Recognition error: {err}")
                    cv2.putText(img, "Error", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 0, 255), 3)
                finally:
                    try:
                        if 'conn' in locals() and conn.is_connected():
                            my_cursor.close()
                            conn.close()
                    except:
                        pass

                coordinates.append((x, y, w, h))
            return coordinates

        def recognize(img, clf, faceCascade):
            coordinates = draw_boundary(img, faceCascade, 1.1, 10, (255, 25, 255), "Face", clf)
            return img

        # Load models with better error handling
        try:
            faceCascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            if faceCascade.empty():
                raise Exception("Face cascade failed to load")
        except:
            print("Using local haarcascade...")
            faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
            if faceCascade.empty():
                messagebox.showerror("Error", "Face detection model not found!")
                return

        try:
            clf = cv2.face.LBPHFaceRecognizer_create()
            clf.read(r"F:\Hackthon\Face Recognition\classifier.xml")
            print("Classifier loaded successfully")
        except:
            messagebox.showerror("Error", "classifier.xml not found! Please train the model first.")
            return

        # Webcam setup
        video_cap = cv2.VideoCapture(0)
        if not video_cap.isOpened():
            messagebox.showerror("Error", "Cannot access webcam! Check if it's being used by another app.")
            return

        # Set webcam properties
        video_cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        video_cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        
        self.status_label.config(text="🎥 Face Recognition Active - Press ESC to stop", bg="orange")
        print("Face Recognition started. Press ESC to exit...")

        while True:
            ret, img = video_cap.read()
            if not ret:
                print("Failed to capture frame")
                break

            img = recognize(img, clf, faceCascade)
            cv2.imshow("Face Recognition Attendance System (Press ESC to exit)", img)

            if cv2.waitKey(1) & 0xFF == 27:  # ESC key
                break

        video_cap.release()
        cv2.destroyAllWindows()
        self.status_label.config(text="Ready for Face Recognition", bg="lightgreen")

if __name__ == '__main__':
    root = Tk()
    app = Face_Recognition(root)
    root.mainloop()