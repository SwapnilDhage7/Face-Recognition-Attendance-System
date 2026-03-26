from tkinter import*
from PIL import Image, ImageTk
from tkinter import ttk
import mysql.connector
from tkinter import messagebox

class Register:
    def __init__(self,root):
        self.root=root
        self.root.title("Register_Window")
        self.root.geometry("1600x900+0+0")
        self.root.wm_iconbitmap(r"F:\Hackthon\Face Recognition\face_recog1.ico")

        #==========variable=========
        self.var_fname=StringVar()
        self.var_lname=StringVar()
        self.var_contact=StringVar()
        self.var_email=StringVar()
        self.var_password=StringVar()
        self.var_conf_password=StringVar()
        self.var_check=IntVar()

        img=Image.open(r"F:\Hackthon\Face Recognition\photos\bg5.jpg")
        img= img.resize((1600,900), Image.Resampling.LANCZOS)
        self.photoimg= ImageTk.PhotoImage(img)

        bg_img=Label(self.root, image=self.photoimg)
        bg_img.place(x=0, y=0, width=1600, height=900)


        left_img=Image.open(r"F:\Hackthon\Face Recognition\photos\reg4.jpg")
        left_img= left_img.resize((470,550), Image.Resampling.LANCZOS)
        self.photoimg1= ImageTk.PhotoImage(left_img)

        left_bg_img1=Label(self.root, image=self.photoimg1)
        left_bg_img1.place(x=50, y=100, width=470, height=550)

        frame=Frame(self.root,bg="light blue")
        frame.place(x=520,y=100,width=800,height=550)

        reg_frame= LabelFrame(frame, bd=4, bg="light blue", relief=RIDGE, text="Register Here",font=("Times New Roman", 15, "bold"),fg="green")
        reg_frame.place(x=10, y=0, width=780, height=540)

        #===========First name=========
        fname=Label(reg_frame,text="First Name",font=("times new Roman",17,"bold"),bg="light blue")
        fname.place(x=30,y=45)

        fname_entry=ttk.Entry(reg_frame,textvariable=self.var_fname,font=("time new roman",18,"bold"))
        fname_entry.place(x=30,y=80,width=250)

        #=============Last Name==========
        lname=Label(reg_frame,text="Last Name",font=("times new Roman",17,"bold"),bg="light blue")
        lname.place(x=370,y=45)

        self.lname_entry1=ttk.Entry(reg_frame,textvariable=self.var_lname,font=("time new roman",18,"bold"))
        self.lname_entry1.place(x=370,y=80,width=250)

        #=========contact No==========
        contact=Label(reg_frame,text="Contact No.",font=("times new Roman",17,"bold"),bg="light blue")
        contact.place(x=30,y=150)

        self.contact_entry=ttk.Entry(reg_frame,textvariable=self.var_contact,font=("time new roman",18,"bold"))
        self.contact_entry.place(x=30,y=180,width=250)

        #=======Email==========
        email=Label(reg_frame,text="Email",font=("times new Roman",17,"bold"),bg="light blue")
        email.place(x=370,y=150)

        self.email_entry1=ttk.Entry(reg_frame,textvariable=self.var_email,font=("time new roman",18,"bold"))
        self.email_entry1.place(x=370,y=180,width=250)

        #=========Security==========
        password=Label(reg_frame,text="Password",font=("times new Roman",17,"bold"),bg="light blue")
        password.place(x=30,y=240)

        self.password_entry=ttk.Entry(reg_frame,textvariable=self.var_password,font=("times new Roman",17,"bold"),show="*")
        self.password_entry.place(x=30,y=270,width=250)
        

        #=======Security ==========
        confirm_pass=Label(reg_frame,text="Confirm Password",font=("times new Roman",17,"bold"),bg="light blue")
        confirm_pass.place(x=370,y=240)

        self.confirm_pass_entry1=ttk.Entry(reg_frame,textvariable=self.var_conf_password,font=("time new roman",18,"bold"),show="*")
        self.confirm_pass_entry1.place(x=370,y=270,width=250)

        check_btn=Checkbutton(reg_frame,text="I Agree the terms and condition",variable=self.var_check,font=("time new roman",15,"bold"),onvalue=1,offvalue=0,bg="light blue")
        check_btn.place(x=30,y=340)
     


        #======Button========
        img_btn=Image.open(r"F:\Hackthon\Face Recognition\photos\btn2.jpg")
        img_btn=img_btn.resize((300,50),Image.Resampling.LANCZOS)
        self.photoimg_btn=ImageTk.PhotoImage(img_btn)

        btn1=Button(reg_frame,command=self.register_data,image=self.photoimg_btn,borderwidth=0,cursor="hand2")
        btn1.place(x=10,y=410,width=300)


    #=============Function Declaration============

    def register_data(self):
        if self.var_fname.get()=="" or self.var_email.get()==""or self.var_lname.get()=="" or self.var_contact.get()=="":
            messagebox.showerror("Error","All field are required")
        elif self.var_password.get() != self.var_conf_password.get():
            messagebox.showerror("Error", "Passwords do not match. Please try again.")
        elif self.var_check.get()==0:
            messagebox.showerror("Error", "Please agree terms and condition.")
        else:
            try:
                conn=mysql.connector.connect(host="localhost",user="root",password="Swapnil@09",database="face_recognition_system")
                my_cursor=conn.cursor()
                query=("SELECT * FROM register WHERE Email=%s")
                value=(self.var_email.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()
                if row is not None:
                    messagebox.showerror("Error","User Already exist,Please try again")
                else:
                    my_cursor.execute("INSERT INTO register VALUES(%s,%s,%s,%s,%s)",(self.var_fname.get(),self.var_lname.get(),self.var_email.get(),self.var_contact.get(),self.var_password.get()))
                    conn.commit()
                    messagebox.showinfo("Success", "Register Sussessfully.")
            except mysql.connector.Error as err:
                messagebox.showerror("Database Error", f"Error: {str(err)}")
            finally:
                if conn.is_connected():
                    conn.close()
    
    




if __name__=="__main__":
    root=Tk()
    app=Register(root)
    root.mainloop()
