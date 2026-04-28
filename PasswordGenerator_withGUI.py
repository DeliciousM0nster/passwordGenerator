import tkinter as tk
from tkinter import ttk, scrolledtext
import tkinter.font as tkfont
import random

class PasswordGeneratorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Chris' Passwords Generator")
        self.root.geometry("400x600")

        style = ttk.Style()
        style.theme_use("clam")

        style.configure("TFrame", background="#f0f0f5")
        style.configure("TLabel", background="#f0f0f5", font=("Segoe UI", 11))
        style.configure("TCheckbutton", background="#f0f0f5", font=("Segoe UI", 10))
        style.configure("TButton", font=("Segoe UI", 11, "bold"), padding=6)

        ### Main Frame ###
        frame = ttk.Frame(root, padding=20)
        frame.pack(fill="both", expand=True)

        title = ttk.Label(frame, text="Password Generator", font=("Segoe UI", 24, "bold"))
        title.pack(pady=10)

        ### -------- Options -------- ###
        optionsFrame = ttk.Frame(frame)
        optionsFrame.pack(pady=5)

        ### Checkboxes (Column 1)
        self.opts = {
            "Lowercase": tk.BooleanVar(value=True),
            "Numbers": tk.BooleanVar(value=True),
            "Uppercase": tk.BooleanVar(value=True),
            "$!#&@?=%": tk.BooleanVar(value=True),
            "^*(){}|:;\"<>/`~_'+,[].-": tk.BooleanVar(value=False)
        }

        task_names = list(self.opts.keys())
        for i, task in enumerate(task_names):
            row = i
            col = 0
            ttk.Checkbutton(
                optionsFrame,
                text=task,
                variable=self.opts[task]
            ).grid(row=row, column=col, padx=15, pady=5, sticky="w")

        ### Numbers (Column 2)
        label_lnth = ttk.Label(optionsFrame, text="Length:")
        label_lnth.grid(row=0, column=1, padx=10, pady=5, sticky="e")

        self.ticker_lnth_val = tk.IntVar(value=24)
        self.ticker_lnth = ttk.Spinbox(
            optionsFrame,
            from_=0,
            to=100,
            textvariable=self.ticker_lnth_val,
            width=10,
            justify="center"
        )
        self.ticker_lnth.grid(row=1, column=1, padx=10, pady=5)

        label_qnty = ttk.Label(optionsFrame, text="Quantity:")
        label_qnty.grid(row=2, column=1, padx=10, pady=5, sticky="e")

        self.ticker_qnty_val = tk.IntVar(value=5)
        self.ticker_qnty = ttk.Spinbox(
            optionsFrame,
            from_=0,
            to=100,
            textvariable=self.ticker_qnty_val,
            width=10,
            justify="center"
        )
        self.ticker_qnty.grid(row=3, column=1, padx=10, pady=5)

        ### -------- Generate Button -------- ###
        generate_button = ttk.Button(frame, text="Generate!!!", command=self.createPasswords)
        generate_button.pack(pady=25)

        ### -------- Output box -------- ###
        self.output_box = scrolledtext.ScrolledText(root, width=40, height=15, wrap=tk.WORD)
        self.output_box.pack(pady=10)
        self.output_box.config(state="disabled")  # start as read‑only

    def createPasswords(self):
        availableCharacters = []

        lnth = self.ticker_lnth_val.get()
        qnty = self.ticker_qnty_val.get()

        if self.opts["Lowercase"].get():
            availableCharacters += ["q","w","e","r","t","y","u","i","o","p","a","s","d","f","g","h","j","k","l","z","x","c","v","b","n","m"]
        if self.opts["Uppercase"].get():
            availableCharacters += ["Q","W","E","R","T","Y","U","I","O","P","A","S","D","F","G","H","J","K","L","Z","X","C","V","B","N","M"]
        if self.opts["Numbers"].get():
            availableCharacters += ["0","1","2","3","4","5","6","7","8","9"]
        if self.opts["$!#&@?=%"].get():
            availableCharacters += ["$","!","#","&","@","?","%","="]
        if self.opts["^*(){}|:;\"<>/`~_'+,[].-"].get():
            availableCharacters += ["%","^","&","*","(",")","=","{","}","|",":",";","\"","<",">","/","`","~", "_", "'", "+", ",", "[", "]", ".", "-"]

        passwords = []
        message = f""

        for i in range(qnty):
            random.shuffle(availableCharacters)
            passwords.append(''.join(availableCharacters[:lnth]))

        for i, v in enumerate(passwords):
            message += f"{int(i)+1}:\t{v}\n\n"

        self.output_box.config(state="normal")   # allow editing
        self.output_box.delete("1.0", tk.END)    # clear previous text
        self.output_box.insert(tk.END, message)  # insert new text
        self.output_box.config(state="disabled") # make read‑only again
            

# -------------------------
# Run the App
# -------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGeneratorGUI(root)
    root.mainloop()
