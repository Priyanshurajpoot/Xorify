Xorify - Simple Encryption
A simple Python app to encrypt/decrypt text and files using an XOR cipher and generate QR codes.
Warning: This uses a basic XOR cipher for educational purposes only. It is NOT secure for real data.
Setup (Windows)

Clone the repository (if you haven't already):git clone https://github.com/Priyanshurajpoot/Xorify.git
cd Xorify


Create and activate a virtual environment:python -m venv venv
.\venv\Scripts\Activate.ps1


If you see an error about scripts being disabled, run PowerShell as Administrator and type:Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned




Install dependencies:pip install -r requirements.txt


Run the app:streamlit run xorify.py


Open your browser and go to http://localhost:8501.

Features

Text Encryption: Encrypt/decrypt text with an XOR cipher, generate QR codes for decrypted text, download results.
File Encryption: Upload and encrypt/decrypt .txt files, download results.
Simple, user-friendly interface with separate tabs for text and file operations.

How to Run

Follow the Setup (Windows) steps above to set up the environment.
Run the app with:streamlit run xorify.py


Open http://localhost:8501 in your browser.
If the page doesn’t load, try a different port:streamlit run xorify.py --server.port 8502



How to Use
The app has two tabs: Text Encryption and File Encryption.
Text Encryption Tab

Type your text (e.g., "Hello, Xorify!") in the text box.
Enter a key range (a number like 5) for encryption strength.
Click Encrypt to encrypt the text, or Decrypt to decrypt it.
View the result below, and use Download Result to save it as a text file.
After decrypting, a QR code appears. Click Download QR Code to save it as an image.
Click Clear to reset the text and result.
Try invalid inputs (e.g., empty text or negative key) to see error messages.

File Encryption Tab

Click Choose File to upload a .txt file (e.g., a file with "Hello, Xorify!").
Enter a key range (e.g., 5).
Click Encrypt File to encrypt the file, or Decrypt File to decrypt it.
Click Download Encrypted File or Download Decrypted File to save the result.
Ensure files are text-based and under 10MB, or you’ll see an error.

License
MIT License
