# Made by Maow
# https://github.com/MaowTheCat
import os
import tkinter as tk
from tkinter import messagebox, ttk

class POSApp:
    def __init__(self, root):
        self.root = root
        self.root.title("POS Ordering System")
        self.root.geometry("800x650")
        self.root.tk.call("tk", "scaling", 1.5)

        self.items_ordered = []
        self.log_dir = "order logs"
        os.makedirs(self.log_dir, exist_ok=True)
        
        # Prevent overwriting old orders on restart
        self.order_number = len(os.listdir(self.log_dir))

        # Menu Data: (Display Name, Requires Alcohol Choice)
        self.drinks = [
            ("The Lobster", False),
            ("Strawberry Mojito", True),
            ("Raspberry Mojito", True),
            ("Watermelon Mojito", True),
            ("Pina Colada", True),
            ("Mixed Fruit Mojito", True),
        ]
        self.shots = ["White Rum", "Vodka", "Gin"]
        self.food = ["Fries with Sauce", "Grapes", "Pizza Toast"]

        self.setup_ui()

    def setup_ui(self):
        # Configure grid spacing
        for col in range(3):
            self.root.columnconfigure(col, weight=1, pad=15)

        # --- Column 0: Drinks & Shots ---
        ttk.Label(self.root, text="Drinks", font=("Arial", 14, "bold")).grid(row=0, column=0, pady=10)
        
        for idx, (drink_name, ask_alc) in enumerate(self.drinks, start=1):
            cmd = (lambda d=drink_name: self.ask_alcohol(d)) if ask_alc else (lambda d=drink_name: self.add_item(d))
            ttk.Button(self.root, text=drink_name, command=cmd).grid(row=idx, column=0, sticky="ew", padx=10, pady=3)

        shot_start_row = len(self.drinks) + 2
        ttk.Label(self.root, text="Shots", font=("Arial", 14, "bold")).grid(row=shot_start_row, column=0, pady=(15, 5))

        for idx, shot_name in enumerate(self.shots, start=shot_start_row + 1):
            ttk.Button(
                self.root, 
                text=shot_name, 
                command=lambda s=f"{shot_name} Shot": self.add_item(s)
            ).grid(row=idx, column=0, sticky="ew", padx=10, pady=3)

        # --- Column 1: Food ---
        ttk.Label(self.root, text="Food", font=("Arial", 14, "bold")).grid(row=0, column=1, pady=10)

        for idx, food_name in enumerate(self.food, start=1):
            ttk.Button(
                self.root, 
                text=food_name, 
                command=lambda f=food_name: self.add_item(f)
            ).grid(row=idx, column=1, sticky="ew", padx=10, pady=3)

        # --- Column 2: Current Order & Actions ---
        ttk.Label(self.root, text="Current Order", font=("Arial", 14, "bold")).grid(row=0, column=2, pady=10)

        self.order_listbox = tk.Listbox(self.root, height=15, font=("Arial", 11))
        self.order_listbox.grid(row=1, column=2, rowspan=7, sticky="nsew", padx=10, pady=5)

        ttk.Button(self.root, text="Remove Selected Item", command=self.remove_selected).grid(row=8, column=2, sticky="ew", padx=10, pady=5)
        ttk.Button(self.root, text="Clear Whole Order", command=self.clear_order).grid(row=9, column=2, sticky="ew", padx=10, pady=5)
        ttk.Button(self.root, text="Complete Order", command=self.complete_order).grid(row=10, column=2, sticky="ew", padx=10, pady=15)

    def add_item(self, item):
        self.items_ordered.append(item)
        self.order_listbox.insert(tk.END, item)

    def ask_alcohol(self, item):
        popup = tk.Toplevel(self.root)
        popup.title("Alcohol Configuration")
        popup.geometry("350x130")
        popup.transient(self.root)  # Keep popup on top of main window
        popup.grab_set()            # Lock interaction until user chooses

        ttk.Label(popup, text=f"Add alcohol to {item}?", font=("Arial", 11)).pack(pady=15)

        btn_frame = ttk.Frame(popup)
        btn_frame.pack()

        def select(choice):
            self.add_item(f"{item} ({choice})")
            popup.destroy()

        ttk.Button(btn_frame, text="Alcohol", command=lambda: select("Alcohol")).pack(side="left", padx=10)
        ttk.Button(btn_frame, text="No Alcohol", command=lambda: select("No Alcohol")).pack(side="left", padx=10)

    def remove_selected(self):
        selected = self.order_listbox.curselection()
        if not selected:
            return
        index = selected[0]
        self.order_listbox.delete(index)
        self.items_ordered.pop(index)

    def clear_order(self):
        if self.items_ordered and messagebox.askyesno("Confirm", "Clear the entire order?"):
            self.items_ordered.clear()
            self.order_listbox.delete(0, tk.END)

    def complete_order(self):
        if not self.items_ordered:
            messagebox.showwarning("Empty Order", "No items have been selected yet!")
            return

        self.order_number += 1
        path = os.path.join(self.log_dir, f"order_{self.order_number}.txt")

        try:
            with open(path, "w") as file:
                for item in self.items_ordered:
                    file.write(item + "\n")

            messagebox.showinfo("Success", f"Order #{self.order_number} saved successfully!")
            self.items_ordered.clear()
            self.order_listbox.delete(0, tk.END)
        except Exception as e:
            messagebox.showerror("Error", f"Could not save file.\nError: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = POSApp(root)
    root.mainloop()