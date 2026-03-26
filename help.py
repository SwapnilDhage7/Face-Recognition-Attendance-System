from tkinter import*
from tkinter import messagebox
from tkinter import ttk
import cv2
import mysql.connector
from PIL import Image, ImageTk




class Help:
        def __init__(self,root):
            self.root = root
            self.root.title("Help Desk")
            self.root.geometry("1530x790+0+0")
            self.root.wm_iconbitmap(r"F:\Hackthon\Face Recognition\face_recog1.ico")


            title_lb = Label(self.root, text="Help Desk",font=("Times New Roman", 30, "bold"), bg="white",fg="darkblue")
            title_lb.place(x=0, y=0, width=1530, height=55)

            img_top = Image.open(r"F:\Hackthon\Face Recognition\photos\help.jpg")
            img_top = img_top.resize((1530, 720), Image.Resampling.LANCZOS)
            self.photoimg_top = ImageTk.PhotoImage(img_top)

            f_lb = Label(self.root, image=self.photoimg_top)
            f_lb.place(x=0, y=60, width=1530, height=720)

            dev_label = Label(f_lb, text="Email:swapnildhage339@gmail.com", font=("Times New Roman", 15, "bold"), bg="white",fg="black")
            dev_label.place(x=600, y=180)

            dev_label_1= Label(f_lb, text="Email:pom245025@gmail.com", font=("Times New Roman", 15, "bold"),bg="white", fg="black")
            dev_label_1.place(x=600, y=220)

            dev_label_1= Label(f_lb, text="Email:tahertamboli23@gmail.com", font=("Times New Roman", 15, "bold"),bg="white", fg="black")
            dev_label_1.place(x=600, y=260)


if __name__ == '__main__':
    root = Tk()
    obj = Help(root)
    root.mainloop()