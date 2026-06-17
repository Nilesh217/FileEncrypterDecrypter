import tkinter as tk
from tkinter import filedialog, messagebox
from cryptography.fernet import Fernet
import os

def generate_new_key():
    """Generates a new valid Fernet key and puts it in the text box."""
    # Generate key and decode from bytes to a regular string
    new_key = Fernet.generate_key().decode() 
    
    # Clear the text box and insert the new key
    key_entry.delete(0, tk.END)
    key_entry.insert(0, new_key)

def process_file(action):
    """Handles both encryption and decryption based on the button pressed."""
    key_string = key_entry.get().strip()
    
    # 1. Validate that a key is present
    if not key_string:
        messagebox.showwarning("Missing Key", "Please paste an encryption key or generate one first.")
        return

    # 2. Try to initialize the Encryptor
    try:
        fernet = Fernet(key_string.encode())
    except ValueError:
        messagebox.showerror("Invalid Key", "The key format is invalid. It must be a 32-byte base64 string.")
        return

    # 3. Open a file picker dialog
    filepath = filedialog.askopenfilename(title=f"Select a File to {action.capitalize()}")
    
    if not filepath:
        return # User closed the file picker window

    # 4. Process the file
    try:
        with open(filepath, "rb") as file:
            file_data = file.read()

        if action == "encrypt":
            processed_data = fernet.encrypt(file_data)
            action_past_tense = "encrypted"
        elif action == "decrypt":
            processed_data = fernet.decrypt(file_data)
            action_past_tense = "decrypted"

        # Overwrite the original file with the processed data
        with open(filepath, "wb") as file:
            file.write(processed_data)

        messagebox.showinfo("Success", f"File successfully {action_past_tense}!\n\nLocation: {filepath}")

    except Exception as e:
        messagebox.showerror("Error", f"An error occurred while processing the file:\n\n{str(e)}\n\n(If decrypting, ensure you are using the correct key for this file.)")

# ==========================================
# Application Window Setup
# ==========================================
# Create the main window
root = tk.Tk()
root.title("Secure File Encrypter")
root.geometry("500x250")
root.resizable(False, False)

# Instructions
instruction_label = tk.Label(root, text="Paste your Encryption Key below, or generate a new one.", pady=10)
instruction_label.pack()

# Key Entry Field
key_entry = tk.Entry(root, width=50, font=("Helvetica", 10))
key_entry.pack(pady=5)

# Generate Key Button
generate_btn = tk.Button(root, text="Generate New Key for Copying", command=generate_new_key)
generate_btn.pack(pady=5)

# Separator
tk.Label(root, text="---------------------------------------------------------").pack()

# Encrypt / Decrypt Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

encrypt_btn = tk.Button(button_frame, text="Select File to Encrypt", bg="#ffcccc", width=20, command=lambda: process_file("encrypt"))
encrypt_btn.grid(row=0, column=0, padx=10)

decrypt_btn = tk.Button(button_frame, text="Select File to Decrypt", bg="#ccffcc", width=20, command=lambda: process_file("decrypt"))
decrypt_btn.grid(row=0, column=1, padx=10)

# Run the application
root.mainloop()