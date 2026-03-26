import os
from tkinter import*
from tkinter import messagebox
from tkinter import ttk
import cv2
import cv2.face
import mysql.connector
from PIL import Image, ImageTk
import numpy as np

class Train_Dataset:
    def __init__(self,root):
        self.root = root
        self.root.title("Train Detail")
        self.root.geometry("1530x790+0+0")
        
        # Get the directory where this script is located
        self.script_dir = os.path.dirname(os.path.abspath(__file__))
        self.photos_dir = os.path.join(self.script_dir, "photos")
        
        # Create photos directory if it doesn't exist
        os.makedirs(self.photos_dir, exist_ok=True)
        
        title_lb = Label(self.root, text="Train Data Set", font=("Times New Roman", 30, "bold"), bg="white",fg="darkblue")
        title_lb.place(x=0, y=0, width=1530, height=55)

        # Load images with error handling
        self.load_images()
        
        #button
        b1 = Button(self.root,text="Train Data",command=self.train_classifier ,cursor="hand2",font=("Times New Roman",45,"bold"),bg="darkblue",fg="white")
        b1.place(x=0, y=300, width=1530, height=100)

    def load_images(self):
        """Load all images with error handling"""
        image_files = [
            "face12.jpg",
            "face11.jpg", 
            "face9.jpg",
            "F:\Hackthon\Face Recognition\photos\devp4.jpg"
        ]
        
        positions = [
            (0, 70, 550, 200),
            (550, 70, 550, 200),
            (1000, 70, 550, 200),
            (5, 440, 1530, 325)
        ]
        
        for i, (img_file, (x, y, w, h)) in enumerate(zip(image_files, positions)):
            img_path = os.path.join(self.photos_dir, img_file)
            
            try:
                if os.path.exists(img_path):
                    img = Image.open(img_path)
                    img = img.resize((w, h), Image.Resampling.LANCZOS)
                    photoimg = ImageTk.PhotoImage(img)
                    
                    f_lb = Label(self.root, image=photoimg)
                    f_lb.image = photoimg  # Keep a reference
                    f_lb.place(x=x, y=y, width=w, height=h)
                else:
                    # Create a placeholder if image doesn't exist
                    self.create_placeholder(x, y, w, h, f"Image {img_file} not found")
                    
            except Exception as e:
                self.create_placeholder(x, y, w, h, f"Error loading {img_file}")

    def create_placeholder(self, x, y, w, h, text):
        """Create a colored placeholder label"""
        placeholder = Label(self.root, text=text, font=("Arial", 12), 
                          bg="lightgray", fg="red", relief="raised")
        placeholder.place(x=x, y=y, width=w, height=h)

    def train_classifier(self):
        data_dir = os.path.join(self.script_dir, "Data")  # Use relative path
        if not os.path.exists(data_dir):
            messagebox.showerror("Error", f"Data directory '{data_dir}' does not exist.\nPlease create 'Data' folder with images.", parent=self.root)
            return
        
        #join the path (list compressing)
        path=[os.path.join(data_dir,file) for file in os.listdir(data_dir) if file.lower().endswith(('.png', '.jpg', '.jpeg'))]
        if not path:
            messagebox.showerror("Error", "No images found in the Data directory.\nAdd images named like: person1.1.jpg, person2.2.jpg", parent=self.root)
            return

        faces=[]
        ids=[]
        for image in path:
            try:
                img=Image.open(image).convert('L')  #Grayscale img
                img_np=np.array(img,'uint8')
                # Extract ID from filename: person1.1.jpg -> ID=1
                id=int(os.path.split(image)[1].split(".")[1])
                
                faces.append(img_np)
                ids.append(id)
                cv2.imshow("train photo",img_np)
                cv2.waitKey(500)  # Show image for 500ms
            except Exception as e:
                print(f"Error processing {image}: {e}")
                continue
        
        if not faces:
            messagebox.showerror("Error", "No valid faces found for training.", parent=self.root)
            cv2.destroyAllWindows()
            return

        ids=np.array(ids)
        #==================Train the Classifier and save==============
        clf=cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces,ids)
        clf.write(os.path.join(self.script_dir, "classifier.xml"))
        cv2.destroyAllWindows()
        messagebox.showinfo("Success", "Training completed!\nclassifier.xml saved successfully.", parent=self.root)

if __name__ == '__main__':
    root = Tk()
    obj = Train_Dataset(root)
    root.mainloop()