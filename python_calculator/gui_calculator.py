import tkinter as tk
from tkinter import messagebox

# Colors for a modern look
BG_COLOR = "#2C3E50"  # Dark background
DISPLAY_BG = "#34495E" # Display area color
BTN_NUM_BG = "#BDC3C7" # Number buttons
BTN_OP_BG = "#E67E22"  # Operation buttons
BTN_EQ_BG = "#2ECC71"  # Equal button
TEXT_COLOR = "#FFFFFF" # White text

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Antigravity Calculator")
        self.root.geometry("350x500")
        self.root.configure(bg=BG_COLOR)
        
        # Display screen
        self.input_text = tk.StringVar()
        self.display = tk.Entry(
            root, 
            textvariable=self.input_text, 
            font=("Arial", 28, "bold"), 
            bg=DISPLAY_BG, 
            fg=TEXT_COLOR, 
            borderwidth=0, 
            highlightthickness=0,
            justify='right'
        )
        self.display.pack(pady=30, padx=10, fill="both", expand=True)

        # Container for buttons
        self.btns_frame = tk.Frame(root, bg=BG_COLOR)
        self.btns_frame.pack(fill="both", expand=True)

        # Buttons labels
        buttons = [
            'C', '%', '^', '/',
            '7', '8', '9', '*',
            '4', '5', '6', '-',
            '1', '2', '3', '+',
            '0', '.', '=', ' '
        ]

        # Add buttons to the frame
        for i, btn in enumerate(buttons):
            if btn.strip():  # Skip placeholders
                r = i // 4
                c = i % 4
                self.create_button(btn, r, c)

    def create_button(self, char, row, col):
        """Creates a styled button and adds it to the grid"""
        # Set button colors based on type
        if char == 'C':
            bg = "#E74C3C" # Clear button red
        elif char == '=':
            bg = BTN_EQ_BG # Equal button green
        elif char in ['/', '*', '-', '+', '^', '%']:
            bg = BTN_OP_BG # Operations orange
        else:
            bg = BTN_NUM_BG # Numbers grey

        def cmd():
            self.btn_click(char)

        button = tk.Button(
            self.btns_frame,
            text=char,
            font=("Arial", 18, "bold"),
            bg=bg,
            fg="#2C3E50" if bg == BTN_NUM_BG else TEXT_COLOR,
            activebackground="#D5DBDB",
            relief="flat",
            command=cmd
        )
        button.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
        
        # Configure grid expansion
        self.btns_frame.grid_columnconfigure(col, weight=1)
        self.btns_frame.grid_rowconfigure(row, weight=1)

    def btn_click(self, char):
        """Handles button clicks"""
        current_text = self.input_text.get()

        if char == 'C':
            self.input_text.set("")
        elif char == '=':
            try:
                # Replace visual operators with Python equivalents if necessary
                # expression = current_text.replace('^', '**').replace('%', '/100*') # Simple modulus
                # More robust: use ^ as power
                expression = current_text.replace('^', '**')
                
                # Careful with eval, but for a local calculator it's okay
                result = eval(expression)
                self.input_text.set(result)
            except ZeroDivisionError:
                messagebox.showerror("Error", "Cannot divide by zero!")
                self.input_text.set("")
            except Exception as e:
                messagebox.showerror("Error", "Invalid expression!")
                self.input_text.set("")
        else:
            self.input_text.set(current_text + str(char))

if __name__ == "__main__":
    root = tk.Tk()
    Calculator(root)
    root.mainloop()
