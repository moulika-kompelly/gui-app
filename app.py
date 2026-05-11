import tkinter as tk
from tkinter import messagebox
import pyautogui

# Function to take screenshot
def take_screenshot():

    # Capture screenshot
    screenshot = pyautogui.screenshot()

    # Save screenshot
    screenshot.save("screenshot.png")

    # Show success message
    messagebox.showinfo(
        "Success",
        "Screenshot Saved Successfully!"
    )
    # Create main window
root = tk.Tk()

# Window title
root.title("Screenshot GUI App")

# Window size
root.geometry("300x200")

# Create label
label = tk.Label(
    root,
    text="Screenshot Application",
    font=("Arial", 16)
)
label.pack(pady=20)

# Create button
button = tk.Button(
    root,
    text="Take Screenshot",
    command=take_screenshot,
    font=("Arial", 14)
)

button.pack(pady=20)

# Run GUI window
root.mainloop()
