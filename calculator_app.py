import tkinter as tk
from tkinter import ttk
import math

class Calculator:
    """A comprehensive calculator application with basic and advanced operations"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Calculator")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        
        # Configure style
        self.setup_styles()
        
        # Current expression and result
        self.current_expression = ""
        self.result_var = tk.StringVar()
        
        # Create UI components
        self.create_display()
        self.create_buttons()
    
    def setup_styles(self):
        """Configure the visual style of the calculator"""
        style = ttk.Style()
        style.theme_use('clam')
        self.root.configure(bg='#2C3E50')
    
    def create_display(self):
        """Create the calculator display area"""
        display_frame = tk.Frame(self.root, bg='#2C3E50', pady=20)
        display_frame.pack(fill=tk.BOTH)
        
        # Result display
        display = tk.Entry(
            display_frame, 
            textvariable=self.result_var,
            font=('Arial', 24, 'bold'),
            justify='right',
            bd=0,
            bg='#34495E',
            fg='#ECF0F1',
            insertbackground='#ECF0F1'
        )
        display.pack(fill=tk.BOTH, padx=20, ipady=20)
        display.focus_set()
    
    def create_buttons(self):
        """Create all calculator buttons"""
        buttons_frame = tk.Frame(self.root, bg='#2C3E50')
        buttons_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Button layout: [text, row, col, colspan, color]
        buttons = [
            # Advanced functions row
            ('√', 0, 0, 1, '#E67E22'), ('x²', 0, 1, 1, '#E67E22'), 
            ('xʸ', 0, 2, 1, '#E67E22'), ('sin', 0, 3, 1, '#E67E22'),
            
            # Clear and operations
            ('C', 1, 0, 1, '#E74C3C'), ('⌫', 1, 1, 1, '#E74C3C'),
            ('÷', 1, 2, 1, '#95A5A6'), ('×', 1, 3, 1, '#95A5A6'),
            
            # Number pad
            ('7', 2, 0, 1, '#34495E'), ('8', 2, 1, 1, '#34495E'),
            ('9', 2, 2, 1, '#34495E'), ('-', 2, 3, 1, '#95A5A6'),
            
            ('4', 3, 0, 1, '#34495E'), ('5', 3, 1, 1, '#34495E'),
            ('6', 3, 2, 1, '#34495E'), ('+', 3, 3, 1, '#95A5A6'),
            
            ('1', 4, 0, 1, '#34495E'), ('2', 4, 1, 1, '#34495E'),
            ('3', 4, 2, 1, '#34495E'), ('cos', 4, 3, 1, '#E67E22'),
            
            ('0', 5, 0, 2, '#34495E'), ('.', 5, 2, 1, '#34495E'),
            ('=', 5, 3, 1, '#27AE60'),
        ]
        
        # Create buttons
        for (text, row, col, colspan, color) in buttons:
            btn = tk.Button(
                buttons_frame,
                text=text,
                font=('Arial', 16, 'bold'),
                bg=color,
                fg='#ECF0F1',
                bd=0,
                padx=20,
                pady=20,
                command=lambda t=text: self.on_button_click(t)
            )
            btn.grid(row=row, column=col, columnspan=colspan, sticky='nsew', padx=2, pady=2)
        
        # Configure grid weights for responsive layout
        for i in range(6):
            buttons_frame.grid_rowconfigure(i, weight=1)
        for i in range(4):
            buttons_frame.grid_columnconfigure(i, weight=1)
    
    def on_button_click(self, char):
        """Handle button click events"""
        if char == 'C':
            self.clear()
        elif char == '⌫':
            self.backspace()
        elif char == '=':
            self.calculate()
        elif char == '√':
            self.square_root()
        elif char == 'x²':
            self.square()
        elif char == 'xʸ':
            self.add_to_expression('**')
        elif char == 'sin':
            self.trigonometric('sin')
        elif char == 'cos':
            self.trigonometric('cos')
        elif char == '×':
            self.add_to_expression('*')
        elif char == '÷':
            self.add_to_expression('/')
        else:
            self.add_to_expression(char)
    
    def add_to_expression(self, char):
        """Add character to current expression"""
        self.current_expression += str(char)
        self.result_var.set(self.current_expression)
    
    def clear(self):
        """Clear the calculator display"""
        self.current_expression = ""
        self.result_var.set("")
    
    def backspace(self):
        """Remove last character from expression"""
        self.current_expression = self.current_expression[:-1]
        self.result_var.set(self.current_expression)
    
    def calculate(self):
        """Evaluate the current expression"""
        try:
            # Evaluate the expression safely
            result = eval(self.current_expression)
            # Format result to avoid floating point issues
            if isinstance(result, float):
                result = round(result, 10)
            self.result_var.set(str(result))
            self.current_expression = str(result)
        except ZeroDivisionError:
            self.result_var.set("Error: Division by zero")
            self.current_expression = ""
        except Exception as e:
            self.result_var.set("Error")
            self.current_expression = ""
    
    def square_root(self):
        """Calculate square root of current expression"""
        try:
            if self.current_expression:
                result = math.sqrt(eval(self.current_expression))
                result = round(result, 10)
                self.result_var.set(str(result))
                self.current_expression = str(result)
        except ValueError:
            self.result_var.set("Error: Invalid input")
            self.current_expression = ""
        except Exception:
            self.result_var.set("Error")
            self.current_expression = ""
    
    def square(self):
        """Calculate square of current expression"""
        try:
            if self.current_expression:
                result = eval(self.current_expression) ** 2
                result = round(result, 10)
                self.result_var.set(str(result))
                self.current_expression = str(result)
        except Exception:
            self.result_var.set("Error")
            self.current_expression = ""
    
    def trigonometric(self, func):
        """Calculate trigonometric functions (in radians)"""
        try:
            if self.current_expression:
                value = eval(self.current_expression)
                if func == 'sin':
                    result = math.sin(value)
                elif func == 'cos':
                    result = math.cos(value)
                result = round(result, 10)
                self.result_var.set(str(result))
                self.current_expression = str(result)
        except Exception:
            self.result_var.set("Error")
            self.current_expression = ""


def main():
    """Main function to run the calculator application"""
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()


if __name__ == "__main__":
    main()
