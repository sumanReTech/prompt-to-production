import tkinter as tk
from core_logic import CalculatorLogic

# Global Pastel constants
BG_COLOR = "#F7F9FB"       # Very light soft grey
TXT_COLOR = "#5B636A"      # Soft Charcoal for readability
DISPLAY_BG = "#FFFFFF"     # Plain white display

# Button themed colors
NUMBER_BG = "#D1EAFF"      # Pastel Blue
OPERATOR_BG = "#FFD1DC"    # Pastel Pink
ACTION_BG = "#D4F1BE"      # Pastel Green
CLEAR_BG = "#FAD0C4"       # Pastel Coral

class CalculatorUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Pastel Calculator Pro")
        self.root.geometry("380x520")
        self.root.configure(bg=BG_COLOR)
        self.root.minsize(300, 450)

        # Connect the logical engine
        self.logic = CalculatorLogic()

        self.setup_ui()

    def setup_ui(self):
        """Builds the nested layout of the calculator."""
        # Main container with padding
        self.container = tk.Frame(self.root, bg=BG_COLOR, padx=15, pady=15)
        self.container.pack(fill="both", expand=True)

        # 1. Display Area (The Screen)
        self.display_var = tk.StringVar(value="0")
        self.display = tk.Label(
            self.container, 
            textvariable=self.display_var, 
            anchor="e", 
            font=("Segoe UI", 32, "bold"),
            bg=DISPLAY_BG, 
            fg=TXT_COLOR,
            padx=10, 
            pady=20,
            relief="flat",
            borderwidth=0
        )
        self.display.pack(fill="x", pady=(0, 20))

        # 2. Grid for Buttons
        self.buttons_frame = tk.Frame(self.container, bg=BG_COLOR)
        self.buttons_frame.pack(fill="both", expand=True)

        # Define grid layout: labels, color types, locations
        buttons = [
            ('C', 'clear', 0, 0), ('(', 'op', 0, 1), (')', 'op', 0, 2), ('/', 'op', 0, 3),
            ('7', 'num', 1, 0),   ('8', 'num', 1, 1), ('9', 'num', 1, 2), ('*', 'op', 1, 3),
            ('4', 'num', 2, 0),   ('5', 'num', 2, 1), ('6', 'num', 2, 2), ('-', 'op', 2, 3),
            ('1', 'num', 3, 0),   ('2', 'num', 3, 1), ('3', 'num', 3, 2), ('+', 'op', 3, 3),
            ('0', 'num', 4, 0),   ('.', 'num', 4, 1), ('=', 'action', 4, 2, 2) # Span two columns
        ]

        for b in buttons:
            label, btype, r, c = b[:4]
            span = b[4] if len(b) > 4 else 1

            self.create_button(label, btype, r, c, span)

        # Make columns responsive
        for i in range(4):
            self.buttons_frame.columnconfigure(i, weight=1)
        # Make rows responsive
        for i in range(5):
            self.buttons_frame.rowconfigure(i, weight=1)

    def create_button(self, label, btype, r, c, span):
        """Creates a stylized pastel button based on its type."""
        # Determine background color
        if btype == 'num':    bg = NUMBER_BG
        elif btype == 'op':   bg = OPERATOR_BG
        elif btype == 'action': bg = ACTION_BG
        else:                bg = CLEAR_BG

        def cmd():
            self.handle_input(label)

        btn = tk.Button(
            self.buttons_frame, 
            text=label, 
            font=("Segoe UI", 16, "bold"),
            bg=bg, 
            fg=TXT_COLOR, 
            activebackground="#E5E7EB", 
            relief="flat",
            borderwidth=0,
            highlightthickness=0,
            padx=10,
            pady=10,
            command=cmd
        )
        btn.grid(row=r, column=c, columnspan=span, sticky="nsew", padx=4, pady=4)

    def handle_input(self, char):
        """Communicates the user's action to logic and updates UI."""
        if char == 'C':
            self.logic.clear_all()
            self.display_var.set("0")
        elif char == '=':
            result = self.logic.evaluate()
            self.display_var.set(result if result != "" else "0")
            # After evaluation, the result becomes the new current expression
            self.logic.expression = str(result)
        else:
            # Prevent "0" from sticking as a prefix
            if self.logic.expression == "Error" or (self.logic.expression == "" and char != '.'):
                self.logic.clear_all()
            
            self.logic.append(char)
            self.display_var.set(self.logic.expression)
