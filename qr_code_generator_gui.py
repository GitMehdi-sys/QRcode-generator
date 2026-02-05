"""
QR Code Generator with GUI
A simple graphical interface to convert URLs to QR codes
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import qrcode
from PIL import Image, ImageTk
from pathlib import Path


class QRCodeGeneratorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("QR Code Generator")
        self.root.geometry("600x700")
        self.root.resizable(False, False)
        
        # Variables
        self.qr_image = None
        self.qr_photo = None
        
        self.setup_ui()
    
    def setup_ui(self):
        """Set up the user interface."""
        # Title
        title_label = tk.Label(
            self.root,
            text="QR Code Generator",
            font=("Arial", 20, "bold"),
            pady=20
        )
        title_label.pack()
        
        # URL Input Frame
        input_frame = ttk.Frame(self.root, padding="20")
        input_frame.pack(fill=tk.X)
        
        ttk.Label(input_frame, text="Enter URL:", font=("Arial", 12)).pack(anchor=tk.W)
        
        self.url_entry = ttk.Entry(input_frame, font=("Arial", 11), width=50)
        self.url_entry.pack(fill=tk.X, pady=10)
        self.url_entry.insert(0, "https://")
        
        # Size options
        options_frame = ttk.Frame(self.root, padding="20")
        options_frame.pack(fill=tk.X)
        
        ttk.Label(options_frame, text="QR Code Size:", font=("Arial", 10)).grid(row=0, column=0, sticky=tk.W)
        self.size_var = tk.IntVar(value=10)
        size_spinbox = ttk.Spinbox(options_frame, from_=5, to=20, textvariable=self.size_var, width=10)
        size_spinbox.grid(row=0, column=1, padx=10)
        
        # Buttons Frame
        button_frame = ttk.Frame(self.root, padding="20")
        button_frame.pack(fill=tk.X)
        
        generate_btn = ttk.Button(
            button_frame,
            text="Generate QR Code",
            command=self.generate_qr,
            width=20
        )
        generate_btn.pack(side=tk.LEFT, padx=5)
        
        save_btn = ttk.Button(
            button_frame,
            text="Save QR Code",
            command=self.save_qr,
            width=20
        )
        save_btn.pack(side=tk.LEFT, padx=5)
        
        clear_btn = ttk.Button(
            button_frame,
            text="Clear",
            command=self.clear_all,
            width=15
        )
        clear_btn.pack(side=tk.LEFT, padx=5)
        
        # Preview Frame
        preview_frame = ttk.LabelFrame(self.root, text="QR Code Preview", padding="20")
        preview_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        self.canvas = tk.Canvas(preview_frame, width=400, height=400, bg="white")
        self.canvas.pack()
        
        # Status bar
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(
            self.root,
            textvariable=self.status_var,
            relief=tk.SUNKEN,
            anchor=tk.W
        )
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def generate_qr(self):
        """Generate QR code from the entered URL."""
        url = self.url_entry.get().strip()
        
        if not url or url == "https://":
            messagebox.showwarning("Warning", "Please enter a valid URL!")
            return
        
        # Add https:// if not present
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
            self.url_entry.delete(0, tk.END)
            self.url_entry.insert(0, url)
        
        try:
            # Create QR code
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=self.size_var.get(),
                border=4,
            )
            qr.add_data(url)
            qr.make(fit=True)
            
            # Create image
            self.qr_image = qr.make_image(fill_color="black", back_color="white")
            
            # Display on canvas
            self.display_qr()
            
            self.status_var.set(f"QR Code generated successfully for: {url}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate QR code: {str(e)}")
            self.status_var.set("Error generating QR code")
    
    def display_qr(self):
        """Display the QR code on the canvas."""
        if self.qr_image:
            # Resize for display
            display_size = (400, 400)
            qr_resized = self.qr_image.resize(display_size, Image.Resampling.LANCZOS)
            
            # Convert to PhotoImage
            self.qr_photo = ImageTk.PhotoImage(qr_resized)
            
            # Clear canvas and display
            self.canvas.delete("all")
            self.canvas.create_image(200, 200, image=self.qr_photo)
    
    def save_qr(self):
        """Save the QR code to a file."""
        if not self.qr_image:
            messagebox.showwarning("Warning", "Please generate a QR code first!")
            return
        
        # Ask for save location
        filename = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("All files", "*.*")],
            initialfile="qr_code.png"
        )
        
        if filename:
            try:
                self.qr_image.save(filename)
                messagebox.showinfo("Success", f"QR code saved to:\n{filename}")
                self.status_var.set(f"QR Code saved to: {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save QR code: {str(e)}")
    
    def clear_all(self):
        """Clear all inputs and preview."""
        self.url_entry.delete(0, tk.END)
        self.url_entry.insert(0, "https://")
        self.canvas.delete("all")
        self.qr_image = None
        self.qr_photo = None
        self.status_var.set("Ready")


def main():
    root = tk.Tk()
    app = QRCodeGeneratorGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
