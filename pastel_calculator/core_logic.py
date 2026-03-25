"""
Core Logic for the Pastel Calculator
Handles mathematical evaluation and safety.
"""

class CalculatorLogic:
    def __init__(self):
        self.expression = ""

    def append(self, char):
        """Adds a character to the calculation buffer."""
        self.expression += str(char)

    def evaluate(self):
        """
        Safely computes the current expression.
        Returns the result as a string or "Error".
        """
        if not self.expression:
            return ""
            
        try:
            # Basic validation: ensure no dangerous characters are present
            # Only allowed: digits, operators (+, -, *, /), parenthesis, and decimal
            allowed = "0123456789+-*/.()"
            if any(char not in allowed for char in self.expression):
                return "Error"

            # Use eval safely since we just validated the characters
            result = eval(self.expression)
            
            # Formatted string for clean output
            return f"{result:g}"
        except ZeroDivisionError:
            return "Error (Div/0)"
        except Exception:
            return "Error"

    def clear_all(self):
        """Resets the entire expression."""
        self.expression = ""

    def backspace(self):
        """Removes the last character entered."""
        self.expression = self.expression[:-1]
