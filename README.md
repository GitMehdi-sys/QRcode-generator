# QR Code Generator

A simple Python application to convert URLs into QR codes. Includes both command-line and GUI versions.

## Features

- ✨ Convert any URL to a QR code
- 💾 Save QR codes as PNG images
- 🖥️ Command-line interface (CLI) version
- 🎨 Graphical User Interface (GUI) version
- ⚙️ Customizable QR code size and quality

## Installation

### 1. Install Python
Make sure you have Python 3.7 or higher installed on your system.

### 2. Install Required Packages

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install qrcode[pil] Pillow
```

## Usage

### Command-Line Version

Run the CLI version for a simple interactive experience:

```bash
python qr_code_generator.py
```

You'll be prompted to:
1. Enter the URL you want to convert
2. (Optional) Enter a custom filename

#### Quick Example:

```python
from qr_code_generator import generate_qr_code

# Generate a QR code
generate_qr_code("https://www.example.com", "my_qr_code.png")
```

### GUI Version

For a graphical interface, run:

```bash
python qr_code_generator_gui.py
```

The GUI allows you to:
- Enter URLs easily
- Preview QR codes before saving
- Adjust QR code size
- Save to any location with a file dialog

## Examples

### Example 1: Basic Usage (CLI)

```python
from qr_code_generator import generate_qr_code

# Simple QR code generation
generate_qr_code("https://github.com")
```

### Example 2: Custom Settings (CLI)

```python
from qr_code_generator import generate_qr_code

# Custom filename and size
generate_qr_code(
    url="https://www.youtube.com",
    filename="youtube_qr.png",
    size=15,
    border=2
)
```

### Example 3: Batch Generation

```python
from qr_code_generator import generate_qr_code

urls = [
    "https://google.com",
    "https://github.com",
    "https://stackoverflow.com"
]

for i, url in enumerate(urls):
    generate_qr_code(url, f"qr_code_{i+1}.png")
```

## Parameters

### `generate_qr_code()` Function

- **url** (str): The URL to convert into a QR code
- **filename** (str): Output filename (default: "qr_code.png")
- **size** (int): Size of each box in the QR code (default: 10)
- **border** (int): Border size in boxes (default: 4)

## Output

QR codes are saved as PNG images in the current directory (or specified location). The images have:
- Black foreground
- White background
- High quality suitable for printing

## Tips

1. **URL Format**: The script automatically adds "https://" if you don't include it
2. **Size**: Larger size values create bigger QR codes (good for printing)
3. **Border**: Minimum border of 4 is recommended for reliable scanning
4. **Testing**: Always test your QR codes with a phone scanner before printing

## Troubleshooting

**Issue**: "Module not found" error
- **Solution**: Make sure you've installed the required packages: `pip install qrcode[pil] Pillow`

**Issue**: QR code won't scan
- **Solution**: Increase the border size or make sure the URL is correct

**Issue**: GUI won't open
- **Solution**: Make sure tkinter is installed (usually comes with Python)

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

This means you can:
- ✅ Use it commercially
- ✅ Modify it
- ✅ Distribute it
- ✅ Use it privately

Just keep the original copyright notice and license in any copies.

## Contributing

Contributions are welcome! Feel free to:
- Fork the repository
- Create a feature branch
- Make your improvements
- Submit a pull request

## Author

Created by Elmehdi Elmouate

## Acknowledgments

- Built with [qrcode](https://github.com/lincolnloop/python-qrcode) library
- Uses [Pillow](https://python-pillow.org/) for image processing
