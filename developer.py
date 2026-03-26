from tkinter import*
from tkinter import messagebox
from tkinter import ttk
from PIL import Image,ImageTk




class Developer:
    def __init__(self,root):
        self.root = root
        self.root.title("Developer Detail")
        self.root.geometry("1530x790+0+0")
        self.root.wm_iconbitmap(r"F:\Hackthon\Face Recognition\face_recog1.ico")
        title_lbl=Label(self.root,text="Developer",font=("Times New Roman",35,"bold"),bg="white",fg="blue")
        title_lbl.place(x=0,y=0,width=1530,height=45)

        img_top=Image.open(r"F:\Hackthon\Face Recognition\photos\devp3.jpg")
        img_top=img_top.resize((1530,720),Image.Resampling.LANCZOS)
        self.photoimg_top=ImageTk.PhotoImage(img_top)

        f_lb = Label(self.root, image=self.photoimg_top)
        f_lb.place(x=0, y=55, width=1530, height=720)
        
        main_frame=Frame(f_lb,bd=3,bg="white")
        main_frame.place(x=1000, y=30, width=500, height=650)

        img_top1=Image.open(r"F:\Hackthon\Swapnil.jpeg")
        img_top1=img_top1.resize((200,200),Image.Resampling.LANCZOS)
        self.photoimg_top1=ImageTk.PhotoImage(img_top1)

        f_lb1=Label(main_frame,image=self.photoimg_top1)
        f_lb1.place(x=300,y=40,width=190,height=200)

        dev_lb=Label(main_frame,text="Mr.Swapnil Amol Dhage",font=("Times New Roman",15,"bold"),bg="white",fg="Black")
        dev_lb.place(x=0, y=40)

        dev_lb=Label(main_frame,text="I am currently pursuing a Btech",font=("Times New Roman",15,"bold"),bg="white",fg="red")
        dev_lb.place(x=0, y=80)

        dev_lb=Label(main_frame,text="in Computer Engineering.",font=("Times New Roman",15,"bold"),bg="white",fg="red")
        dev_lb.place(x=0, y=120)

        dev_lb=Label(main_frame,text="Role:-",font=("Times New Roman",15,"bold"),bg="white",fg="black")
        dev_lb.place(x=0, y=160)

        dev_lb=Label(main_frame,text="Coding & Testing of the project.",font=("Times New Roman",15,"bold"),bg="white",fg="red")
        dev_lb.place(x=0, y=200)

        
        
       
if __name__ == '__main__':
    root = Tk()
    obj = Developer(root)
    root.mainloop()