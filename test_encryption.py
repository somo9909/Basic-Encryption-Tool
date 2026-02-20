from encryption_tool import EncryptionTool
import tkinter as tk


def test_encryption_decryption():
    root = tk.Tk()
    root.withdraw()
    
    app = EncryptionTool(root)
    
    test_cases = [
        ("Hello, World!", "secretkey"),
        ("This is a test message", "password123"),
        ("Special chars: !@#$%^&*()", "key"),
        ("Numbers: 1234567890", "test"),
        ("", "key"),
    ]
    
    print("Testing Encryption/Decryption Consistency\n")
    print("=" * 60)
    
    all_passed = True
    
    for i, (message, key) in enumerate(test_cases, 1):
        print(f"\nTest Case {i}:")
        print(f"  Original: {repr(message)}")
        print(f"  Key: {key}")
        
        # Encrypt
        encrypted = app.encrypt(message, key)
        print(f"  Encrypted: {repr(encrypted)}")
        
        # Decrypt
        decrypted = app.decrypt(encrypted, key)
        print(f"  Decrypted: {repr(decrypted)}")
        
        # Verify
        if message == decrypted:
            print(f"  [PASSED] - Original matches decrypted")
        else:
            print(f"  [FAILED] - Original does not match decrypted")
            all_passed = False
        
        print("-" * 60)
    
    root.destroy()
    
    print("\n" + "=" * 60)
    if all_passed:
        print("All tests PASSED!")
    else:
        print("Some tests FAILED!")
    
    return all_passed


if __name__ == "__main__":
    test_encryption_decryption()
