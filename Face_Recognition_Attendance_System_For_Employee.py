from tkinter import*
from PIL import Image, ImageTk
from tkinter import ttk
import mysql.connector
from time import strftime
from datetime import datetime
import tkinter
import random
import os
from tkinter import messagebox
from main import Face_Recognition_System 

def main():
    win=Tk()
    app=Login_Window(win)
    win.mainloop()

class Login_Window:
    def __init__(self,root):
        self.root=root
        self.root.title("Login Window")
        self.root.geometry("1550x800+0+0")
        self.root.wm_iconbitmap(r"F:\Hackthon\Face Recognition\face_recog1.ico")


        img=Image.open(r"F:\Hackthon\Face Recognition\photos\Face8.jpg")
        img= img.resize((1550, 880), Image.Resampling.LANCZOS)
        self.photoimg= ImageTk.PhotoImage(img)

        bg_img=Label(self.root, image=self.photoimg)
        bg_img.place(x=0, y=0, width=1550, height=880)

        frame=Frame(self.root,bg="white")
        frame.place(x=610,y=170,width=340,height=500)

        img1=Image.open(r"F:\Hackthon\Face Recognition\photos\download.jpg")
        img1=img1.resize((100,100),Image.Resampling.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)
        lbl_img1=Label(image=self.photoimg1,bg="white",borderwidth=0)
        lbl_img1.place(x=730,y=175,width=100,height=100)


        get_str=Label(frame,text="Get Started",font=("times new roman",20,"bold"),fg="black",bg="white")
        get_str.place(x=95,y=100)

        #username
        username_lbl=Label(frame,text="Username",font=("times new roman",15,"bold"),fg="black",bg="white")
        username_lbl.place(x=80,y=155)

        self.textuser=ttk.Entry(frame,text="Username",font=("times new roman",15,"bold"))
        self.textuser.place(x=50,y=190,width=270)

        #password
        password_lbl=Label(frame,text="Password",font=("times new roman",15,"bold"),fg="black",bg="white")
        password_lbl.place(x=80,y=240)

        self.textpass=ttk.Entry(frame,text="Password",font=("times new roman",15,"bold"))
        self.textpass.place(x=50,y=270,width=270)

        #icon img

        img2=Image.open(r"F:\Hackthon\Face Recognition\photos\user2.jpg")
        img2=img2.resize((35,35),Image.Resampling.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)
        lbl_img1=Label(image=self.photoimg2,bg="white",borderwidth=0)
        lbl_img1.place(x=655,y=323,width=35,height=35)

        img3=Image.open(r"F:\Hackthon\Face Recognition\photos\password.jpg")
        img3=img3.resize((35,35),Image.Resampling.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)
        lbl_img1=Label(image=self.photoimg3,bg="white",borderwidth=0)
        lbl_img1.place(x=655,y=405,width=35,height=35)

        #login button
        login_btn= Button(frame,text="Login",command=self.login,font=("times new roman",15,"bold"),bd=3,relief=RIDGE,fg="white",bg="blue",activebackground="blue",activeforeground="white")
        login_btn.place(x=110,y=320,width=120,height=35)

        #register Button

        register_btn= Button(frame,text="New User Register",command=self.register_window,font=("times new roman",12,"bold"),bd=3,borderwidth=0,fg="black",bg="white",activebackground="white",activeforeground="black")
        register_btn.place(x=20,y=370,width=160,height=35)

        #forgot password Button

        forgot_btn= Button(frame,text="Forgot Password",command=self.forgot_password_window,font=("times new roman",12,"bold"),bd=3,borderwidth=0,fg="black",bg="white",activebackground="white",activeforeground="black")
        forgot_btn.place(x=10,y=400,width=160,height=35)

    def register_window(self):
        self.new_window=Toplevel(self.root)
        self.app=Register(self.new_window)

    def login(self):
        if self.textuser.get()=="" or self.textpass.get()=="":
            messagebox.showerror("Error","All fields are required")
            return
            
        try:
            conn=mysql.connector.connect(host="localhost",user="root",password="Swapnil@09",database="face_recognition_system")
            my_cursor=conn.cursor()
            my_cursor.execute("SELECT * FROM register WHERE Email=%s AND password=%s",((self.textuser.get(), self.textpass.get())))
            row=my_cursor.fetchone()
            if row is None:
                messagebox.showerror("Error","Invaild username and Password")
            else:
                open_main=messagebox.askyesno("YesNo","Access only admin")
                if open_main>0:
                    self.new_window=Toplevel(self.root)
                    self.app=Face_Recognition_System(self.new_window)
                else:
                    if not open_main:
                        return
            conn.commit()
            self.clear()
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {str(err)}")
        finally:
            if conn.is_connected():
                conn.close() 

    def clear(self):
        self.textuser.delete(0, END)
        self.textpass.delete(0, END)
        


    #=============reset password===========
    def reset_password(self):
        if self.new_password_entry.get()=="" or self.confirm_password_entry.get()=="":
            messagebox.showerror("Error","All field are required",parent=self.root2)
            return
        if self.new_password_entry.get()!=self.confirm_password_entry.get():
            messagebox.showerror("Error","Password does not match",parent=self.root2)
            return
        if len(self.new_password_entry.get()) < 8:
            messagebox.showerror("Error", "Password must be at least 8 characters long",parent=self.root2)
            return
        else:
            try:
                conn=mysql.connector.connect(host="localhost",user="root",password="Swapnil@09",database="face_recognition_system")
                my_cursor=conn.cursor()
                query=("SELECT * FROM register WHERE Email=%s")
                value=(self.textuser.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()
                if row==None:
                    messagebox.showerror("Error","PLease enter the correct data",parent=self.root2)
                else:
                    query=("UPDATE register SET password=%s WHERE Email=%s")
                    value=(self.new_password_entry.get(),self.textuser.get())
                    my_cursor.execute(query,value)

                    conn.commit()
                    conn.close()
                    messagebox.showinfo("Success","Password is Reset",parent=self.root2)
                    self.root2.destroy()
            except mysql.connector.Error as err:
                messagebox.showerror("Database Error", f"Error: {err}",parent=self.root2)




    #=========forgot password==============
    def forgot_password_window(self):
        if self.textuser.get()=="":
            messagebox.showerror("Error","Please Enter the Email Address")
            return
        try:
            
            conn=mysql.connector.connect(host="localhost",user="root",password="Swapnil@09",database="face_recognition_system")
            my_cursor=conn.cursor()
            query=("SELECT * FROM register WHERE Email=%s")
            value=(self.textuser.get(),)
            my_cursor.execute(query,value)
            row=my_cursor.fetchone()

            if row==None:
                messagebox.showerror("Error","Please enter the valid Username",parent=self.root2)
            else:
                conn.close()
                self.root2=Toplevel()
                self.root2.title("Forgot Password")
                self.root2.geometry("340x550+610+170")
                self.root2.configure(bg="light blue")
                l=Label(self.root2,text="Forgot Password",font=("times new roman",15,"bold"),fg="black",bg="light blue")
                l.place(x=0,y=10,width=340)

               # New Password Label and Entry
            
                new_password_label = Label(self.root2, text="New Password:", font=("Arial", 15), bg="light blue")
                new_password_label.place(x=20, y=60)
                self.new_password_entry = Entry(self.root2, show='*', font=("Arial", 15))
                self.new_password_entry.place(x=20, y=100, width=300)

                # Confirm Password Label and Entry
                confirm_password_label = Label(self.root2, text="Confirm Password:", font=("Arial", 15), bg="light blue")
                confirm_password_label.place(x=20, y=150)
                self.confirm_password_entry = Entry(self.root2, show='*', font=("Arial", 15))
                self.confirm_password_entry.place(x=20, y=180, width=300)

                reset_button = Button(self.root2, text="Reset",command=self.reset_password ,font=("Arial", 15),fg="white",bg="green")
                reset_button.place(x=20, y=240, width=300)

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}",parent=self.root2)
        finally:
            # Ensure the connection is closed
            if conn.is_connected():
                my_cursor.close()
                conn.close()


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

        login_btn= Button(frame,text="Already Have An Account",command=self.return_login,font=("times new roman",12,"bold"),bd=3,borderwidth=0,fg="black",bg="light blue",activebackground="light blue",activeforeground="black")
        login_btn.place(x=15,y=490,width=300)


    #=============Function Declaration============

    def register_data(self):
        if self.var_fname.get()=="" or self.var_email.get()==""or self.var_lname.get()=="" or self.var_contact.get()=="":
            messagebox.showerror("Error","All field are required",parent=self.root)
        elif self.var_password.get() != self.var_conf_password.get():
            messagebox.showerror("Error", "Passwords do not match. Please try again.",parent=self.root)
        elif self.var_check.get()==0:
            messagebox.showerror("Error", "Please agree terms and condition.",parent=self.root)
        else:
            try:
                conn=mysql.connector.connect(host="localhost",user="root",password="Swapnil@09",database="face_recognition_system")
                my_cursor=conn.cursor()
                query=("SELECT * FROM register WHERE Email=%s")
                value=(self.var_email.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()
                if row is not None:
                    messagebox.showerror("Error","User Already exist,Please try again",parent=self.root)
                else:
                    my_cursor.execute("INSERT INTO register VALUES(%s,%s,%s,%s,%s)",(self.var_fname.get(),self.var_lname.get(),self.var_contact.get(),self.var_email.get(),self.var_password.get()))
                    conn.commit()
                    messagebox.showinfo("Success", "Register Sussessfully.",parent=self.root)
            except mysql.connector.Error as err:
                messagebox.showerror("Database Error", f"Error: {str(err)}",parent=self.root)
            finally:
                if conn.is_connected():
                    conn.close()

        #=========already have an account=============
    def return_login(self):
        self.root.destroy()


if __name__=="__main__":
    main()








