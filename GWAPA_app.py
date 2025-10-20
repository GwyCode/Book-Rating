import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk

class Node:
    def __init__(self, name, author):
        self.name = name
        self.author = author
        self.next = None

class Favorite:
    def __init__(self):
        self.head = None

    def insert(self, name, author):
        New_Node = Node(name, author)
        if not self.head:
            self.head = New_Node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = New_Node

    def search(self, keyword):
        current = self.head
        found = False
        keyword = keyword.lower()

        while current:
            if current.name.lower().startswith(keyword) or current.author.lower().startswith(keyword):
                print("Found!")
                print(f"Book: {current.name}")
                print(f"Author: {current.author}")
                found = True
                break
            current = current.next

        if not found:
            print("Book or Author not found!")

    def delete(self, name):
        current = self.head
        prev = None
        while current:
            if current.name == name:
                if prev:
                    prev.next = current.next
                else:
                    self.head = current.next
                print(f"Book or Author deleted!")
                return
            prev = current
            current = current.next
        print("Book or Author not found!")

class GUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Activity 8")
        self.root.geometry("500x650")
        self.rating = 0
        self.stars = []
        self.selected_image_path = None
        self.saved_reviews = []

        control_frame = tk.Frame(root)
        control_frame.pack(fill="both", expand=True)

        top_frame = tk.Frame(control_frame, bg="#6495ED", height=100)
        top_frame.pack(fill="x", side="top")

        self.center_frame = tk.Frame(control_frame, bg="#ECE7CA")
        self.center_frame.pack(fill="both", expand=True)

        self.search = tk.Entry(self.center_frame, font=("Times New Roman", 16), justify="left", fg="#DCDCDC")
        self.search.insert(0, "Search🔍")
        self.search.pack(side="top", fill="x", padx=20, pady=20, ipady=10)
        self.search.bind("<FocusIn>", self.clear_placeholder)
        self.search.bind("<FocusOut>", self.restore_placeholder)
        self.search.bind("<KeyRelease>", self.search_reviews)

        self.form_frame = None

        # Scrollable saved items area
        canvas_frame = tk.Frame(self.center_frame, bg="#ECE7CA")
        canvas_frame.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(canvas_frame, bg="#ECE7CA")
        self.canvas.pack(side="left", fill="both", expand=True)

        scrollbar = tk.Scrollbar(canvas_frame, orient="vertical", command=self.canvas.yview)
        scrollbar.pack(side="right", fill="y")

        self.scrollable_frame = tk.Frame(self.canvas, bg="#ECE7CA")
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw", tags="frame")

        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfig("frame", width=e.width))
        self.scrollable_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.configure(yscrollcommand=scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.add_button = tk.Button(self.center_frame, font=("Times New Roman", 20), text="+", bg="#76ABDF", command=self.Add_NewFrame)
        self.add_button.pack(side="bottom", anchor="w", padx=20, pady=15, ipady=3, ipadx=9)

    def clear_placeholder(self, event):
        if self.search.get() == "Search🔍":
            self.search.delete(0, tk.END)
            self.search.config(fg="black")

    def restore_placeholder(self, event):
        if not self.search.get():
            self.search.insert(0, "Search🔍")
            self.search.config(fg="#DCDCDC")

    def Add_NewFrame(self):
        self.rating = 0
        self.stars = []
        self.selected_image_path = None

        if self.form_frame:
            self.form_frame.destroy()

        self.form_frame = tk.Frame(self.center_frame, bg="white", height=400, width=400)
        self.form_frame.pack(in_=self.search, after=self.search, anchor="n", padx=20, pady=10)

        left_frame = tk.Frame(self.form_frame, bg="white")
        left_frame.pack(side="left", padx=20, pady=20)

        right_frame = tk.Frame(self.form_frame, bg="white")
        right_frame.pack(side="right", padx=20, pady=20)

        tk.Label(right_frame, text="Book Name:", bg="white").pack(anchor="w")
        self.book_name_entry = tk.Entry(right_frame, width=30)
        self.book_name_entry.pack(anchor="w", pady=(0, 10))

        tk.Label(right_frame, text="Author Name:", bg="white").pack(anchor="w")
        self.author_name_entry = tk.Entry(right_frame, width=30)
        self.author_name_entry.pack(anchor="w", pady=(0, 10))

        star_frame = tk.Frame(right_frame, bg="white")
        star_frame.pack(anchor="w", pady=(10, 10))

        for i in range(1, 6):
            star = tk.Label(star_frame, text="☆", font=("Arial", 20), bg="white", fg="gray")
            star.pack(side="left", padx=2)
            star.bind("<Button-1>", lambda e, i=i: self.set_rating(i))
            self.stars.append(star)

        save_button = tk.Button(right_frame, text="Save", font=("Arial", 12), bg="green", command=self.save_review)
        save_button.pack(anchor="s", pady=(10, 0))

        try:
            placeholder = Image.open("icon.png").resize((200, 200))
        except:
            placeholder = Image.new("RGB", (200, 200), color="gray")
        photo = ImageTk.PhotoImage(placeholder)

        img_label = tk.Label(left_frame, image=photo, bg="white", cursor="hand2")
        img_label.image = photo
        img_label.pack()

        def on_click(event):
            file_path = filedialog.askopenfilename(
                filetypes=[("Image Files", "*.png *.jpg *.jpeg *.gif")]
            )
            if file_path:
                self.selected_image_path = file_path
                new_img = Image.open(file_path)
                new_img.thumbnail((200, 200))
                new_photo = ImageTk.PhotoImage(new_img)
                img_label.config(image=new_photo)
                img_label.image = new_photo

        img_label.bind("<Button-1>", on_click)

    def set_rating(self, value):
        self.rating = value
        for i in range(5):
            if i < value:
                self.stars[i].config(text="★", fg="gold")
            else:
                self.stars[i].config(text="☆", fg="gray")

    def save_review(self):
        book_name = self.book_name_entry.get()
        author_name = self.author_name_entry.get()
        rating = self.rating
        image_path = self.selected_image_path

        if self.form_frame:
            self.form_frame.destroy()
            self.form_frame = None

        self.saved_reviews.append({
            "book": book_name,
            "author": author_name,
            "rating": rating,
            "image": image_path
        })

        self.display_reviews()

    def display_reviews(self, filter_text=""):
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        sorted_reviews = sorted(self.saved_reviews, key=lambda x: -x["rating"])

        for review in sorted_reviews:
            if filter_text:
                if filter_text.lower() not in review["book"].lower() and filter_text.lower() not in review["author"].lower():
                    continue

            frame = tk.Frame(self.scrollable_frame, bg="white", bd=2, relief="groove")
            frame.pack(fill="x", padx=0, pady=5)

            # Image section
            if review["image"]:
                try:
                    img = Image.open(review["image"])
                    img.thumbnail((100, 100))
                    photo = ImageTk.PhotoImage(img)
                    img_label = tk.Label(frame, image=photo, bg="white")
                    img_label.image = photo
                    img_label.pack(side="left", padx=10, pady=10)
                except:
                    pass

            info = tk.Frame(frame, bg="white")
            info.pack(side="left", fill="x", expand=True, padx=10, pady=10)

            tk.Label(info, text="Book Name:", font=("Arial", 12), bg="white").grid(row=0, column=0, sticky="w")
            tk.Label(info, text=review['book'], font=("Arial", 12, "bold"), bg="white").grid(row=0, column=1, sticky="w")

            tk.Label(info, text="Author Name:", font=("Arial", 12), bg="white").grid(row=1, column=0, sticky="w")
            tk.Label(info, text=review['author'], font=("Arial", 12, "bold"), bg="white").grid(row=1, column=1, sticky="w")

            tk.Label(info, text="Rating:", font=("Arial", 12), bg="white", fg="gold").grid(row=2, column=0, sticky="w")
            tk.Label(info, text='★' * review['rating'] + '☆' * (5 - review['rating']),
                    font=("Arial", 12), bg="white", fg="gold").grid(row=2, column=1, sticky="w")

            # Delete button with correct item reference
            delete_btn = tk.Button(frame, text="Delete", font=("Arial", 10), bg="red", fg="white",
                                command=lambda item=review: self.delete_review(item))
            delete_btn.pack(side="right", padx=10, pady=10)

    def delete_review(self, item):
        self.saved_reviews.remove(item)
        self.display_reviews(filter_text=self.search.get() if self.search.get() != "Search🔍" else "")

    def search_reviews(self, event):
        query = self.search.get()
        if query == "Search🔍":
            query = ""
        self.display_reviews(filter_text=query)

if __name__ == "__main__":
    root = tk.Tk()  
    app = GUI(root)
    root.mainloop()