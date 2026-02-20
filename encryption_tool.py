import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
class EncryptionTool:
    def __init__(self, root):
        self.root = root
        self.root.title("Basic Encryption Tool")
        self.root.geometry("700x600")
        self.root.resizable(True, True)
        style = ttk.Style()
        style.theme_use('clam')
        
        self.setup_ui()
    
    def setup_ui(self):
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        title_label = ttk.Label(main_frame, text="Basic Encryption Tool", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        key_frame = ttk.LabelFrame(main_frame, text="Encryption Key", padding="10")
        key_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        key_frame.columnconfigure(1, weight=1)
        
        ttk.Label(key_frame, text="Key:").grid(row=0, column=0, padx=(0, 10))
        self.key_entry = ttk.Entry(key_frame, width=40, show="*")
        self.key_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 10))
        self.show_key_var = tk.BooleanVar()
        show_key_check = ttk.Checkbutton(key_frame, text="Show", 
                                         variable=self.show_key_var,
                                         command=self.toggle_key_visibility)
        show_key_check.grid(row=0, column=2)
        message_frame = ttk.LabelFrame(main_frame, text="Message", padding="10")
        message_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        message_frame.columnconfigure(0, weight=1)
        message_frame.rowconfigure(0, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        self.message_text = scrolledtext.ScrolledText(message_frame, height=10, width=60)
        self.message_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, columnspan=3, pady=(0, 10))
        
        ttk.Button(button_frame, text="Encrypt", command=self.encrypt_message).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Decrypt", command=self.decrypt_message).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Save Encrypted", command=self.save_encrypted).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Load File", command=self.load_file).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Clear", command=self.clear_all).pack(side=tk.LEFT, padx=5)
        result_frame = ttk.LabelFrame(main_frame, text="Result", padding="10")
        result_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        result_frame.columnconfigure(0, weight=1)
        result_frame.rowconfigure(0, weight=1)
        main_frame.rowconfigure(4, weight=1)
        
        self.result_text = scrolledtext.ScrolledText(result_frame, height=10, width=60, state=tk.DISABLED)
        self.result_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
    
    def toggle_key_visibility(self):
        if self.show_key_var.get():
            self.key_entry.config(show="")
        else:
            self.key_entry.config(show="*")
    
    def get_key(self):
        key = self.key_entry.get().strip()
        if not key:
            messagebox.showwarning("Warning", "Please enter an encryption key!")
            return None
        return key
    
    def encrypt(self, text, key):
        if not text:
            return ""
        
        encrypted = []
        key_length = len(key)
        
        for i, char in enumerate(text):
            key_char = key[i % key_length]
            encrypted_char = chr(ord(char) ^ ord(key_char))
            encrypted.append(encrypted_char)
        
        return ''.join(encrypted)
    
    def decrypt(self, encrypted_text, key):
        return self.encrypt(encrypted_text, key)
    
    def encrypt_message(self):
        key = self.get_key()
        if key is None:
            return
        
        message = self.message_text.get("1.0", tk.END).strip()
        if not message:
            messagebox.showwarning("Warning", "Please enter a message to encrypt!")
            return
        
        try:
            encrypted = self.encrypt(message, key)
            self.display_result(encrypted)
            messagebox.showinfo("Success", "Message encrypted successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Encryption failed: {str(e)}")
    
    def decrypt_message(self):
        key = self.get_key()
        if key is None:
            return
        
        encrypted_message = self.message_text.get("1.0", tk.END).strip()
        if not encrypted_message:
            messagebox.showwarning("Warning", "Please enter encrypted text to decrypt!")
            return
        
        try:
            decrypted = self.decrypt(encrypted_message, key)
            self.display_result(decrypted)
            messagebox.showinfo("Success", "Message decrypted successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Decryption failed: {str(e)}")
    
    def display_result(self, text):
        self.result_text.config(state=tk.NORMAL)
        self.result_text.delete("1.0", tk.END)
        self.result_text.insert("1.0", text)
        self.result_text.config(state=tk.DISABLED)
    
    def save_encrypted(self):
        result = self.result_text.get("1.0", tk.END).strip()
        if not result:
            messagebox.showwarning("Warning", "No encrypted text to save! Please encrypt a message first.")
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".enc",
            filetypes=[("Encrypted files", "*.enc"), ("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(result)
                messagebox.showinfo("Success", f"Encrypted text saved to:\n{file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save file: {str(e)}")
    
    def load_file(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Encrypted files", "*.enc"), ("Text files", "*.txt"), ("All files", "*.*")]
        )
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                self.message_text.delete("1.0", tk.END)
                self.message_text.insert("1.0", content)
                
                messagebox.showinfo("Success", f"File loaded successfully!\n\nNow enter the key and click 'Decrypt'.")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load file: {str(e)}")
    
    def clear_all(self):
        self.message_text.delete("1.0", tk.END)
        self.result_text.config(state=tk.NORMAL)
        self.result_text.delete("1.0", tk.END)
        self.result_text.config(state=tk.DISABLED)
        self.key_entry.delete(0, tk.END)


def main():
    root = tk.Tk()
    app = EncryptionTool(root)
    root.mainloop()


if __name__ == "__main__":
    main()
