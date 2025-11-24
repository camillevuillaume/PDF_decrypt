#!/usr/bin/env python3
"""Decrypt a password-protected PDF file using pypdf library."""

import argparse

from pypdf import PdfReader, PdfWriter


def decrypt_pdf_file(input_pdf_path, output_pdf_path, password):
    """Decrypts a password-protected PDF file.decrypt_pdf_file
        Args:
            input_pdf_path (str): Path to the input encrypted PDF file.
            output_pdf_path (str): Path to save the decrypted PDF file.
            password (str): Password to decrypt the PDF file.
    """
    # Create a PDF reader object
    reader = PdfReader(input_pdf_path)

    # Check if the PDF is encrypted
    if reader.is_encrypted:
        # Try to decrypt the PDF with the provided password
        if reader.decrypt(password) == 0:
            print("Failed to decrypt the PDF. Incorrect password.")
            return

    # Create a PDF writer object
    writer = PdfWriter()

    # Copy all pages from the reader to the writer
    for page in reader.pages:
        writer.add_page(page)

    # Write the decrypted content to a new PDF file
    with open(output_pdf_path, "wb") as output_pdf_file:
        writer.write(output_pdf_file)

    print(f"Decrypted PDF saved as: {output_pdf_path}")


# main

if __name__ == "__main__":

    # Set up argument parser
    parser = argparse.ArgumentParser(
        description="Decrypt a password-protected PDF file."
    )
    parser.add_argument(
        "input_pdf", help="Path to the input encrypted PDF file.")
    parser.add_argument(
        "output_pdf", help="Path to save the decrypted PDF file.")
    parser.add_argument("password", help="Password to decrypt the PDF file.")

    # Parse arguments
    args = parser.parse_args()

    # Call the decrypt function
    decrypt_pdf_file(args.input_pdf, args.output_pdf, args.password)
