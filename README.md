# PDF decryption in Python

Python commmand line tool to permanently decrypt PDF files (with known password). This tool removes password protection from PDF files, allowing you to open them without needing to enter the password each time.

## Requirements
- Python 3.x
- pypdf library (with arch, install python-pypdf with pacman)
- python-cryptography library (with arch, install python-cryptography with pacman)

## Usage

For convenience, make the script executable:
```
chmod +x pdf_decrypt.py
```

Then run the script from the command line with the following syntax:
```
./pdf_decrypt.py <input_pdf> <output_pdf> <password>
```
- `<input_pdf>`: Path to the encrypted PDF file you want to decrypt.
- `<output_pdf>`: Path where the decrypted PDF file will be saved.
- `<password>`: The password used to decrypt the PDF file.


