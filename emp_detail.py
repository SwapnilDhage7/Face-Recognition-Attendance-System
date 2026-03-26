import os
from tkinter import*
from tkinter import messagebox
from tkinter import ttk
import cv2
import mysql.connector
from PIL import Image, ImageTk




class Employee_Detail:
        def __init__(self,root):
            self.root = root
            self.root.title("Student Detail")
            self.root.geometry("1530x790+0+0")
            self.root.wm_iconbitmap(r"F:\Hackthon\Face Recognition\face_recog1.ico")

            #=====================VARIABLE===========================
            self.var_id = StringVar()
            self.var_name = StringVar()
            self.var_gender = StringVar()
            self.var_email = StringVar()
            self.var_phone = StringVar()




            img = Image.open(r"F:\Hackthon\Face Recognition\photos\emp.jpg")
            img = img.resize((550, 130), Image.Resampling.LANCZOS)
            self.photoimg = ImageTk.PhotoImage(img)

            f_lb = Label(self.root, image=self.photoimg)
            f_lb.place(x=0, y=0, width=550, height=130)

            # second img
            img1 = Image.open(r"F:\Hackthon\Face Recognition\photos\emp2.jpg")
            img1 = img1.resize((550, 130), Image.Resampling.LANCZOS)
            self.photoimg1 = ImageTk.PhotoImage(img1)

            f_lb = Label(self.root, image=self.photoimg1)
            f_lb.place(x=550, y=0, width=550, height=130)

            # third img
            img2 = Image.open(r"F:\Hackthon\Face Recognition\photos\emp3.jpg")
            img2 = img2.resize((550, 130), Image.Resampling.LANCZOS)
            self.photoimg2 = ImageTk.PhotoImage(img2)

            f_lb = Label(self.root, image=self.photoimg2)
            f_lb.place(x=1000, y=0, width=550, height=130)

            # background image
            img3 = Image.open(r"F:\Hackthon\Face Recognition\photos\Face7.jpg")
            img3 = img3.resize((1530, 710), Image.Resampling.LANCZOS)
            self.photoimg3 = ImageTk.PhotoImage(img3)

            bg_img = Label(self.root, image=self.photoimg3)
            bg_img.place(x=0, y=130, width=1530, height=710)

            title_lb = Label(bg_img, text="Student Detail", font=("Times New Roman", 30, "bold"),bg="darkblue", fg="white")
            title_lb.place(x=0, y=0, width=1530, height=55)

            main_frame=Frame(bg_img,bd=3,bg="light blue")
            main_frame.place(x=0, y=50, width=1530, height=650)

            #Employee Left Label

            Left_frame=LabelFrame(main_frame,bd=3,bg="light blue",relief=RIDGE,text="",font=("Times New Roman",15, "bold"))
            Left_frame.place(x=10, y=10, width=740, height=580)

            img_left = Image.open(r"F:\Hackthon\Face Recognition\photos\emp5.jpg")
            img_left = img_left.resize((720, 140), Image.Resampling.LANCZOS)
            self.photoimg_left = ImageTk.PhotoImage(img_left)

            f_lb_1= Label(Left_frame, image=self.photoimg_left)
            f_lb_1.place(x=5, y=0, width=720, height=140)

            # Employee Info
            emp_info_frame = LabelFrame(Left_frame, bd=3, bg="white", relief=RIDGE, text="Student Information",font=("Times New Roman", 15, "bold"))
            emp_info_frame.place(x=5, y=150, width=720, height=395)

            #Emp_id

            emp_id_label=Label(emp_info_frame,text="Student_ID :", font=("Times New Roman", 15, "bold"),bg="white", fg="black")
            emp_id_label.grid(row=0, column=0,padx=10,pady=10,sticky="W")

            empID_entry=ttk.Entry(emp_info_frame,textvariable=self.var_id,width=20,font=("times new roman",13,"bold"))
            empID_entry.grid(row=0, column=1,padx=10,sticky=W)

            #Employee Name
            emp_name_label = Label(emp_info_frame,text="Student_Name :", font=("Times New Roman", 15, "bold"), bg="white",fg="black")
            emp_name_label.grid(row=1, column=0, padx=10, pady=10, sticky="W")

            emp_name_entry = ttk.Entry(emp_info_frame,textvariable=self.var_name ,width=20, font=("times new roman", 13, "bold"))
            emp_name_entry.grid(row=1, column=1, padx=10, sticky=W)

            #GENDER
            gender_label=Label(emp_info_frame, text="Gender" ,font=("Times New Roman", 15, "bold"),bg="white", fg="black",)
            gender_label.grid(row=2, column=0,padx=10,pady=5, sticky=W)

            gender_combo = ttk.Combobox(emp_info_frame,textvariable=self.var_gender, state="readonly",font=("Times New Roman", 13, "bold"), width=20)
            gender_combo["values"]=("Select Gender","Male","Female")
            gender_combo.current(0)
            gender_combo.grid(row=2, column=1,padx=10,pady=10,sticky=W)

            # Employee email
            emp_email_label = Label(emp_info_frame,text="Student_Email :", font=("Times New Roman", 15, "bold"), bg="white",fg="black")
            emp_email_label.grid(row=3, column=0, padx=10, pady=10, sticky=W)

            emp_email_entry = ttk.Entry(emp_info_frame,textvariable=self.var_email ,width=20, font=("times new roman", 13, "bold"))
            emp_email_entry.grid(row=3, column=1, padx=10, sticky=W)

            # Employee phone number
            emp_phone_label = Label(emp_info_frame, text="Mobile No. :", font=("Times New Roman", 15, "bold"),bg="white", fg="black")
            emp_phone_label.grid(row=4, column=0, padx=10, pady=10 ,sticky=W)

            emp_phone_entry = ttk.Entry(emp_info_frame, textvariable=self.var_phone,width=20, font=("times new roman", 13, "bold"))
            emp_phone_entry.grid(row=4, column=1, padx=10, sticky=W)

            #radio btn
            self.var_radio1 = StringVar()

            radio_btn1=ttk.Radiobutton(emp_info_frame,variable=self.var_radio1,text="Take a Photo sample",value="Yes")
            radio_btn1.grid(row=5, column=0, padx=10, pady=10,sticky=W)

            radio_btn2=ttk.Radiobutton(emp_info_frame,variable=self.var_radio1 ,text="No Photo sample",value="No")
            radio_btn2.grid(row=5, column=1, padx=10, pady=10, sticky=W)

            #btn frame
            btn_frame=Frame(emp_info_frame, bd=3, bg="white", relief=RIDGE)
            btn_frame.place(x=0 ,y=285,width=700,height=35)

            #Save Btn
            save_btn=Button(btn_frame,text="Save",command=self.add_detail,width=17,font=("times new roman",13,"bold"),bg="blue",fg="white")
            save_btn.grid(row=0,column=0)

            # Update Btn
            update_btn = Button(btn_frame, text="Update",width=17, command=self.update_data,font=("times new roman", 13, "bold"), bg="blue", fg="white")
            update_btn.grid(row=0, column=1)

            # Delete Btn
            delete_btn = Button(btn_frame, text="Delete",command=self.delete_data,width=17, font=("times new roman", 13, "bold"), bg="blue", fg="white")
            delete_btn.grid(row=0, column=2)

            # Reset Btn
            reset_btn = Button(btn_frame, text="Reset",command=self.reset_data,width=17, font=("times new roman", 13, "bold"), bg="blue", fg="white")
            reset_btn.grid(row=0, column=3)

            #btn frame2
            btn_frame2=Frame(emp_info_frame, bd=3, bg="white", relief=RIDGE)
            btn_frame2.place(x=0, y=320, width=700, height=35)

            # TAke photo sample Btn
            take_photo_btn = Button(btn_frame2, text="Take Photo Sample", command=self.generate_data,width=35, font=("times new roman", 13, "bold"), bg="blue",fg="white")
            take_photo_btn.grid(row=0, column=0)

            # Update photo sample Btn
            update_photo_btn = Button(btn_frame2, text="Update Photo Sample",command=self.generate_data ,width=35, font=("times new roman", 13, "bold"), bg="blue",fg="white")
            update_photo_btn.grid(row=0, column=1)

            # Employee Right Label

            Right_frame = LabelFrame(main_frame, bd=3, bg="light blue", relief=RIDGE, text="", font=("Times New Roman", 15, "bold"))
            Right_frame.place(x=770, y=10, width=740, height=580)

            img_right = Image.open(r"F:\Hackthon\Face Recognition\photos\emp6.jpg")
            img_right = img_right.resize((720, 140), Image.Resampling.LANCZOS)
            self.photoimg_right = ImageTk.PhotoImage(img_right)

            f_lb_1 = Label(Right_frame, image=self.photoimg_right)
            f_lb_1.place(x=5, y=0, width=725, height=140)

            #Search System

            Search_info_frame = LabelFrame(Right_frame, bd=3, bg="white", relief=RIDGE, text="Student Search System",font=("Times New Roman", 15, "bold"))
            Search_info_frame.place(x=5, y=150, width=725, height=80)

            search_bar_label =Label(Search_info_frame, text="Search By", font=("Times New Roman", 15, "bold"), bg="white",fg="Red")
            search_bar_label.grid(row=0, column=0, padx=10, pady=5, sticky="W")

            self.search_combo = ttk.Combobox(Search_info_frame, state="readonly",font=("Times New Roman", 15, "bold"), width=13)
            self.search_combo["values"] = ("Select","Student_ID", "Mobile_No")
            self.search_combo.current(0)
            self.search_combo.grid(row=0, column=1, padx=2, pady=10, sticky=W)

            #Entery field
            self.search_entry=Entry(Search_info_frame,bd="2" ,width=14, font=("times new roman", 15, "bold"))
            self.search_entry.grid(row=0, column=2, padx=10,pady=5, sticky=W)

            # Search Btn
            search_btn = Button(Search_info_frame, text="Search" ,command=self.search_data,width=13, font=("times new roman", 13, "bold"), bg="blue", fg="white")
            search_btn.grid(row=0, column=3,padx=2, pady=5,sticky=W)

            # Show All Data Btn
            show_all_btn = Button(Search_info_frame, text="Show All",command=self.fetch_data,width=13, font=("times new roman", 13, "bold"), bg="blue",fg="white")
            show_all_btn.grid(row=0, column=4,padx=2, pady=5,sticky=W)

            #Table frame
            Table_frame =Frame(Right_frame, bd=3, bg="white", relief=RIDGE)
            Table_frame.place(x=5, y=235, width=725, height=310)

            scroll_x=ttk.Scrollbar(Table_frame, orient=HORIZONTAL)
            scroll_y=ttk.Scrollbar(Table_frame, orient=VERTICAL)

            self.employee_table=ttk.Treeview(Table_frame,columns=("Employee_ID","Name","Gender","Email","Mobile_No","Photo"), xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
            scroll_x.pack(side=BOTTOM, fill=X)
            scroll_y.pack(side=RIGHT, fill=Y)
            scroll_x.config(command=self.employee_table.xview)
            scroll_y.config(command=self.employee_table.yview)

            self.employee_table.heading("Employee_ID", text="Student_ID")
            self.employee_table.heading("Name", text="Student_Name")
            self.employee_table.heading("Gender", text="Gender")
            self.employee_table.heading("Email", text="Email")
            self.employee_table.heading("Mobile_No", text="Mobile_No.")
            self.employee_table.heading("Photo", text="Photo")
            self.employee_table["show"] = "headings"

            self.employee_table.column("Employee_ID", width=150, stretch=NO)
            self.employee_table.column("Name", width=150, stretch=NO)
            self.employee_table.column("Gender", width=150, stretch=NO)
            self.employee_table.column("Email", width=150, stretch=NO)
            self.employee_table.column("Mobile_No", width=150, stretch=NO)
            self.employee_table.column("Photo", width=150, stretch=NO)

            self.employee_table.pack(fill=BOTH,expand=1)
            self.employee_table.bind("<ButtonRelease>",self.get_cursor)
            self.fetch_data()



    #=====================FUNCTION Declaration=====================

        def add_detail(self):
            if self.var_id.get() == "" or self.var_name.get() == "" or self.var_gender.get() == "Select Gender" or self.var_email.get() == "" or self.var_phone.get()== "" or self.var_radio1.get()== "" :
                messagebox.showerror("Error", "Please enter details before saving.", parent=self.root)
            else:
                try:
                    conn=mysql.connector.connect(host="localhost",user="root",password="Swapnil@09",database="face_recognition_system")
                    my_cursor=conn.cursor()
                    my_cursor.execute("INSERT INTO employee VALUES(%s, %s, %s, %s, %s, %s)",(self.var_id.get(),self.var_name.get(),self.var_gender.get(),self.var_email.get(),self.var_phone.get(),self.var_radio1.get()))
                    conn.commit()
                    self.fetch_data()
                    messagebox.showinfo("Success","Successfully added detail",parent=self.root)
                except Exception as e:
                    messagebox.showerror("Error",f"Due To:{str(e)}",parent=self.root)
                    conn.close()

        #========fetch data==============
        def fetch_data(self):
            conn=mysql.connector.connect(host="localhost",user="root",password="Swapnil@09",database="face_recognition_system")
            my_cursor=conn.cursor()
            my_cursor.execute("Select * from employee")
            data=my_cursor.fetchall()

            if len(data) != 0:
                self.employee_table.delete(*self.employee_table.get_children())
                for i in data:
                    self.employee_table.insert('',END,values=i)
                conn.commit()
            conn.close()

        #get cursor
        def get_cursor(self,event=None):
            cursor_focus=self.employee_table.focus()
            content=self.employee_table.item(cursor_focus)
            data=content["values"]
            self.var_id.set(data[0]),
            self.var_name.set(data[1]),
            self.var_gender.set(data[2]),
            self.var_email.set(data[3]),
            self.var_phone.set(data[4]),
            self.var_radio1.set(data[5])

        #update function
        def update_data(self):
            if self.var_id.get() == "" or self.var_name.get()== "" or self.var_gender.get() == "Select Gender" or self.var_email.get() == "" or self.var_phone.get() == "" or self.var_radio1.get() == "":
                messagebox.showerror("Error", "All fields are required.", parent=self.root)
            else:
                try:
                    update = messagebox.askyesno("Update", "Do you want to update details?", parent=self.root)
                    if update > 0:
                        conn = mysql.connector.connect(host="localhost", user="root", password="Swapnil@09",database="face_recognition_system")
                        my_cursor = conn.cursor()
                        my_cursor.execute("UPDATE employee SET  Name=%s,Gender=%s,Email=%s,`Mobile_No`=%s,Photo=%s WHERE Employee_ID=%s",(self.var_name.get(),self.var_gender.get(),self.var_email.get(),self.var_phone.get(),self.var_radio1.get(),self.var_id.get()))
                    else:
                        if not update:
                            return
                    messagebox.showinfo("Success", "Successfully updated details", parent=self.root)
                    conn.commit()
                    self.fetch_data()
                    conn.close()
                except Exception as ex:
                    messagebox.showerror("Error", f"Due To Error:{str(ex)}", parent=self.root)

        #delete function

        def delete_data(self):
            if self.var_id.get()=="":
                messagebox.showerror("Error", "Employee ID must be required", parent=self.root)
            else:
                try:
                    delete=messagebox.askyesno("Delete", "Do you want to delete details?", parent=self.root)
                    if delete > 0:
                        conn=mysql.connector.connect(host="localhost", user="root", password="Swapnil@09",database="face_recognition_system")
                        my_cursor = conn.cursor()
                        SQL="DELETE FROM employee WHERE Employee_ID=%s"
                        val=(self.var_id.get(),)
                        my_cursor.execute(SQL,val)
                    else:
                        if not delete:
                            return
                    conn.commit()
                    self.fetch_data()
                    conn.close()
                    messagebox.showinfo("Success", "Successfully deleted employee details", parent=self.root)
                except Exception as ex:
                    messagebox.showerror("Error", f"Due To Error:{str(ex)}", parent=self.root)

        #reset function
        def reset_data(self):
            self.var_id.set("")
            self.var_name.set("")
            self.var_gender.set("Select Gender")
            self.var_email.set("")
            self.var_phone.set("")
            self.var_radio1.set("")

        def search_data(self):
            try:
                conn = mysql.connector.connect(host="localhost", user="root", password="Swapnil@09", database="face_recognition_system")
                my_cursor = conn.cursor()

                search_by = self.search_combo.get()
                search_txt = self.search_entry.get()

                if search_by == "Select" or search_txt == "":
                    messagebox.showerror("Error", "Please select a search option and enter a search value.", parent=self.root)
                else:
                    query = f"SELECT * FROM employee WHERE {search_by} LIKE %s"
                    my_cursor.execute(query, ('%' + search_txt + '%',))
                    data = my_cursor.fetchall()

                    if len(data) != 0:
                        self.employee_table.delete(*self.employee_table.get_children())
                        for row in data:
                            self.employee_table.insert("", END, values=row)
                    else:
                        messagebox.showinfo("No Result", "No matching data found.", parent=self.root)

                    conn.close()
            except Exception as ex:
                messagebox.showerror("Error", f"Due To Error: {str(ex)}", parent=self.root)

        # =======Generate data set or Take Photo sample
        def generate_data(self):
            if self.var_id.get() == "" or self.var_name.get() == "" or self.var_gender.get() == "Select Gender" or self.var_email.get() == "" or self.var_phone.get() == "" or self.var_radio1.get() == "":
                messagebox.showerror("Error", "All fields are required.", parent=self.root)
            else:
                try:
                    conn = mysql.connector.connect(host="localhost", user="root", password="Swapnil@09", database="face_recognition_system")
                    my_cursor = conn.cursor()
                    my_cursor.execute("SELECT * FROM employee")
                    my_result = my_cursor.fetchall()
                    id = int(self.var_id.get())
                    my_cursor.execute("UPDATE Employee SET Name=%s, Gender=%s, Email=%s, Mobile_No=%s, Photo=%s WHERE Employee_ID=%s",
                             (self.var_name.get(), self.var_gender.get(), self.var_email.get(), self.var_phone.get(), self.var_radio1.get(), self.var_id.get()))
                    conn.commit()
                    self.fetch_data()
                    self.reset_data()
                    conn.close()

                    # Load predefined data on face frontal from OpenCV
                    face_classifier = cv2.CascadeClassifier(cv2.data.haarcascades +"haarcascade_frontalface_default.xml")

                    def face_cropped(img):
                        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                        faces = face_classifier.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

                        if len(faces) == 0:
                            return None  # No face detected

                        for (x, y, w, h) in faces:
                            face_cropped=img[y:y + h, x:x + w]
                            return face_cropped  # Return the cropped face

                    cap = cv2.VideoCapture(0)
                    img_id = 0
                    while True:
                        ret, my_frame = cap.read()
                        if not ret:
                            messagebox.showerror("Error", "Failed to capture image from camera.", parent=self.root)
                            break

                        face = face_cropped(my_frame)
                        if face is not None:
                            img_id += 1
                            face = cv2.resize(face, (500, 500))
                            face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
                            file_name_path = "F:\Hackthon\Face Recognition\Data\Data.1.25.jpg"+str(id)+"."+str(img_id)+".jpg"
                            cv2.imwrite(file_name_path, face)
                            cv2.putText(face, str(img_id), (50, 50), cv2.FONT_HERSHEY_COMPLEX, 2, (0, 255, 0), 2)
                            cv2.imshow("Face Recognition System", face)

                        if (cv2.waitKey(1) == 13 or int(img_id) == 30):
                            break

                    cap.release()
                    cv2.destroyAllWindows()
                    messagebox.showinfo("Result", "Generating data set completed!!!")
                except Exception as ex:
                    messagebox.showerror("Error", f"Due To Error: {str(ex)}", parent=self.root)



if __name__ == '__main__':
    root = Tk()
    obj = Employee_Detail(root)
    root.mainloop()