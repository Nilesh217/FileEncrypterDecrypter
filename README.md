# Secure Local File Encrypter

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![Cryptography](https://img.shields.io/badge/Library-Cryptography-green.svg)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-lightgrey.svg)

A lightweight, locally-run desktop application designed to protect sensitive data by encrypting and decrypting files of any format. Built with Python, the application features a user-friendly graphical interface that eliminates the need for command-line interaction, making robust data security accessible for everyday use.

## 🔐 Technical & Security Standard
The core encryption relies on **Fernet** (from the Python `cryptography` library), which implements industry-standard **128-bit AES** (Advanced Encryption Standard) in CBC mode with PKCS7 padding. This ensures that data cannot be read or manipulated without the precise, securely generated 32-byte key.

## ✨ Features
* **Universal Compatibility:** Reads and writes in binary mode, allowing it to secure any file type (documents, images, videos, zip archives).
* **Key Management:** Users can instantly generate mathematically secure encryption keys, which are displayed as copy-pasteable text for storage in secure vaults (like password managers).
* **Intuitive GUI:** Features straightforward controls for key input and opens native system file dialogs for selecting target files. 
* **In-Place Processing:** Safely overwrites the original file with the encrypted or decrypted data, preventing duplicate file clutter.

<img width="622" height="347" alt="{B312735F-B703-48E9-B301-D4D8D660C858}" src="https://github.com/user-attachments/assets/032c5dd3-146a-41c3-9f55-e56d7d3d492d" />


## 🚀 Installation & Setup

### Prerequisites
You will need Python 3 installed on your system.

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/secure-file-encrypter.git
cd secure-file-encrypter
```

### 2. Install dependencies
Install the required `cryptography` library using pip:
```bash
pip install cryptography
```
*(Note: Tkinter is included in the standard Python library, so no installation is required for the GUI.)*

## 💻 Usage

Run the script using Python:
```bash
python app.py
```

### Encrypting a file:
1. Click **"Generate New Key for Copying"**.
2. **IMPORTANT:** Copy the generated key and save it somewhere extremely safe (e.g., a Password Manager). *If you lose this key, your encrypted files are unrecoverable.*
3. Click **"Select File to Encrypt"**.
4. Choose the file you wish to secure. The file will be encrypted in-place.

### Decrypting a file:
1. Paste your previously saved key into the text entry box.
2. Click **"Select File to Decrypt"**.
3. Choose your encrypted file. It will be restored to its original format.

## 📦 Building a Standalone Executable
If you want to turn this tool into a standalone application (`.exe` on Windows or `.app` on macOS) so it can be run without installing Python:

1. Install PyInstaller:
```bash
pip install pyinstaller
```
2. Build the application:
```bash
pyinstaller --onefile --windowed app.py
```
3. Your standalone application will be generated in the `dist` folder.

## ⚠️ Important Security Warning
* **Do not lose your key!** There is no "forgot password" feature. The 32-byte key is the only mathematical way to decrypt the data.
* Ensure you store your keys offline or in an encrypted password manager. 
* Do not commit your keys to version control systems like GitHub.

## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
