"""
QR Code Generator - Convert URLs to QR Codes
This script creates QR codes from URLs and saves them as PNG images.
"""

import qrcode
from pathlib import Path

def generate_qr_code(url, filename="qr_code.png", size=10, border=4):
    """
    Generate a QR code from a URL and save it as an image.
    
    Parameters:
    -----------
    url : str
        The URL to convert into a QR code
    filename : str
        The name of the output file (default: qr_code.png)
    size : int
        The size of each box in the QR code (default: 10)
    border : int
        The border size in boxes (default: 4)
    
    Returns:
    --------
    str
        Path to the saved QR code image
    """
    # Create QR code instance
    qr = qrcode.QRCode(
        version=1,  # Controls the size of the QR code
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=size,
        border=border,
    )
    
    # Add data to the QR code
    qr.add_data(url)
    qr.make(fit=True)
    
    # Create an image from the QR code
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Save the image
    output_path = Path(filename)
    img.save(output_path)
    
    print(f"✓ QR code generated successfully!")
    print(f"✓ Saved to: {output_path.absolute()}")
    
    return str(output_path.absolute())


def main():
    """Main function to run the QR code generator interactively."""
    print("=" * 50)
    print("QR Code Generator - URL to QR Code Converter")
    print("=" * 50)
    print()
    
    # Get URL from user
    url = input("Enter the URL to convert: ").strip()
    
    if not url:
        print("Error: URL cannot be empty!")
        return
    
    # Add https:// if not present
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
        print(f"Added https:// prefix: {url}")
    
    # Get optional filename
    filename = input("Enter filename (press Enter for 'qr_code.png'): ").strip()
    if not filename:
        filename = "qr_code.png"
    
    # Ensure .png extension
    if not filename.endswith('.png'):
        filename += '.png'
    
    # Generate the QR code
    try:
        generate_qr_code(url, filename)
        print()
        print("Scan the QR code with your phone to visit the URL!")
    except Exception as e:
        print(f"Error generating QR code: {e}")


if __name__ == "__main__":
    main()
