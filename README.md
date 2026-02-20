# Basic Encryption Tool

A simple Python application that demonstrates basic encryption and decryption concepts. This tool allows you to encrypt text messages using a key and decrypt them later, helping you understand the fundamentals of data encoding and decoding.

## Features

- **Text Encryption**: Encrypt messages using a simple XOR-based cipher with a user-provided key
- **Text Decryption**: Decrypt encrypted messages using the same key
- **File Operations**: Save encrypted text to files and load encrypted files for decryption
- **User-Friendly GUI**: Clean and intuitive interface built with tkinter
- **Consistent Results**: Tested encryption/decryption ensures data integrity

## Tools and Technologies Used

- **Python**: Core programming language
- **tkinter**: GUI framework (built into Python)
- **File Handling**: Save and load encrypted data
- **XOR Cipher**: Simple encryption algorithm for educational purposes

## Installation

No additional dependencies required! This tool uses only Python's standard library.

1. Make sure you have Python 3.6+ installed
2. Download or clone this repository
3. Run the application

## How to Use

### Running the Application

```bash
python encryption_tool.py
```

### Basic Usage

1. **Enter Encryption Key**: Type your secret key in the "Encryption Key" field
   - Use the "Show" checkbox to reveal/hide the key
   - Remember this key - you'll need it to decrypt!

2. **Enter Message**: Type your message in the "Message" text box

3. **Encrypt**:
   - Click the "Encrypt" button
   - The encrypted text will appear in the "Result" section

4. **Save Encrypted Text**:
   - After encrypting, click "Save Encrypted"
   - Choose a location and filename (default extension: .enc)

5. **Decrypt**:
   - Load an encrypted file using "Load File" OR paste encrypted text in the message box
   - Enter the same key used for encryption
   - Click "Decrypt"
   - The original message will appear in the "Result" section

6. **Clear**: Click "Clear" to reset all fields

## Testing

Run the test script to verify encryption/decryption consistency:

```bash
python test_encryption.py
```

This will test multiple scenarios including:
- Regular text messages
- Special characters
- Numbers
- Empty messages
- Different key lengths

## How It Works

### Encryption Algorithm

The tool uses a simple **XOR cipher** algorithm:

1. Each character in the message is XORed with a corresponding character from the key
2. The key is cycled through if it's shorter than the message
3. The XOR operation is symmetric: `(A XOR B) XOR B = A`

**Example:**
- Message: "Hello"
- Key: "key"
- Process: H XOR k, e XOR e, l XOR y, l XOR k, o XOR e

### Why XOR?

- Simple and fast
- Symmetric (encryption and decryption use the same operation)
- Easy to understand for learning purposes
- Note: This is for educational purposes only - not suitable for real-world security!

## File Format

Encrypted files are saved as plain text files (`.enc` extension recommended) containing the encrypted characters. These files can be:
- Saved and loaded later
- Shared (but keep the key secret!)
- Decrypted with the correct key

## Important Notes

⚠️ **Security Warning**: This is an educational tool demonstrating basic encryption concepts. The XOR cipher used here is NOT secure for real-world applications. For actual security needs, use established encryption libraries like `cryptography` or `pycryptodome`.

## Example Workflow

1. Type message: "My secret message"
2. Enter key: "mypassword123"
3. Click "Encrypt" → Get encrypted text
4. Click "Save Encrypted" → Save to `secret.enc`
5. Later: Load `secret.enc`, enter key "mypassword123", click "Decrypt"
6. Result: "My secret message" ✓

## Troubleshooting

- **Decryption fails**: Make sure you're using the exact same key used for encryption
- **File won't load**: Check that the file exists and is readable
- **Special characters**: The tool handles Unicode characters, but ensure file encoding is UTF-8

## Learning Outcomes

By using this tool, you'll understand:
- How encryption transforms data
- The relationship between encryption keys and encrypted data
- File I/O operations in Python
- Basic GUI development
- The importance of key management

## License

This is an educational project. Feel free to modify and learn from it!
