import tkinter as tk
from dashboard_ui import CalculatorUI

def main():
    """Initializes the window and launches the Pastel Calculator."""
    root = tk.Tk()
    
    # Hide the window briefly for background processing
    root.withdraw()
    
    # Centralizing the window on screen for premium feel
    window_width = 380
    window_height = 520
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    center_x = int(screen_width/2 - window_width / 2)
    center_y = int(screen_height/2 - window_height / 2)
    root.geometry(f'{window_width}x{window_height}+{center_x}+{center_y}')
    
    # Bring the window back and finalize UI
    root.deiconify()
    CalculatorUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
