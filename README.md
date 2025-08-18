# 🔐 Password Checker

A simple cybersecurity project that checks if your password has been exposed in a data breach using the **Have I Been Pwned API**.  
This helps you avoid using unsafe passwords that attackers might already know.

---

## 🚀 Features
- Checks if a password has been compromised in known data breaches  
- Uses **SHA-1 hashing** for secure password handling  
- Leverages the **k-anonymity model** (only first 5 characters of hash are sent to the API)  
- Simple command-line interface (CLI)  

---

## 🛠️ Tech Stack
- Python 3  
- `requests` library  
- [Have I Been Pwned API](https://haveibeenpwned.com/API/v3)

---

## 📂 Project Structure
password-checker/
│── password_checker.py # Main script
│── requirements.txt # Dependencies
│── README.md # Project documentation


---

## ⚡ Installation & Usage

1. **Clone the repo**  
   ```bash
   git clone https://github.com/Priscillagit/password-checker.git
   cd password-checker
   
2. Set up a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate   # On Mac/Linux
venv\Scripts\activate      # On Windows


3. Install dependencies
pip install -r requirements.txt


4. Run the checker
python password_checker.py


5. Enter passwords when prompted
Example:
Enter a password to check (or 'q' to quit): 123456
❌ Oh no — '123456' was found 23,174,662 times... You should probably change your password!

📖 Example Output
Enter a password to check (or 'q' to quit): mySecurePass!
✅ Good news — 'mySecurePass!' was NOT found. This password seems safe (for now).

🔒 Security Note
Your actual password is never sent to the API.
The script uses a hash prefix (k-anonymity) method, keeping your password safe.

👩‍💻 Author
Built by Priscillagit as part of cybersecurity practice projects.
