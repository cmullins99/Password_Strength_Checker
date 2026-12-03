# 🔐 Python Password Strength Checker

A Python-based cybersecurity project that evaluates password strength, identifies security weaknesses, and provides recommendations for creating stronger passwords.

## 📌 Overview

The Python Password Strength Checker analyzes passwords using security criteria such as length, character diversity, and predictability.

It uses the `zxcvbn` library to estimate how difficult a password would be to guess.

## 🎯 Features

- 🔍 Password strength analysis
- 📏 Password length evaluation
- 🔠 Uppercase and lowercase detection
- 🔢 Number detection
- 🔣 Special character detection
- 🛡️ Password guessability estimation
- 💡 Security recommendations
- 🔒 Hidden password input using Python `getpass`
- 🧪 Unit testing with `unittest`

## 🛠️ Technologies Used

- Python 3
- Regular Expressions (`re`)
- zxcvbn
- getpass
- unittest
- Git & GitHub

## 📊 Password Strength Ratings

| Score | Rating | Description |
| --- | --- | --- |
| 0 | Weak | Extremely easy to guess |
| 1 | Weak | Easily guessed |
| 2 | Fair | Some resistance to guessing |
| 3 | Strong | More difficult to guess |
| 4 | Very Strong | Significantly harder to guess |

## 📁 Project Structure

text

```text
python-password-strength-checker/
│
├── main.py
├── password_analyzer.py
├── recommendations.py
├── requirements.txt
├── README.md
│
└── tests/
    ├── __init__.py
    └── test_analyzer.py
```

## 🚀 Installation

### 1\. Clone the repository

bash

```bash
git clone https://github.com/YOUR-USERNAME/python-password-strength-checker.git
```

### 2\. Navigate to the project folder

bash

```bash
cd python-password-strength-checker
```

### 3\. Create a virtual environment

bash

```bash
python -m venv venv
```

Activate it:

**Windows:**

bash

```bash
venv\Scripts\activate
```

**Mac/Linux:**

bash

```bash
source venv/bin/activate
```

### 4\. Install dependencies

bash

```bash
pip install -r requirements.txt
```

## ▶️ Running the Application

Start the password checker:

bash

```bash
python main.py
```

Enter your password when prompted.

The application will analyze the password and display its strength rating and recommendations.

## 💻 Example Output

text

```text
=============================================
       PASSWORD STRENGTH CHECKER
=============================================

Enter your password: ********

PASSWORD ANALYSIS
---------------------------------------------
Password Length: 14
Uppercase Letters: True
Lowercase Letters: True
Numbers: True
Special Characters: True

STRENGTH RESULTS
---------------------------------------------
Score: 3/4
Strength: Strong

RECOMMENDATIONS
---------------------------------------------
- Consider using a longer password.
- Avoid predictable words and patterns.

=============================================
          ANALYSIS COMPLETE
=============================================
```

_Example output is illustrative. Actual results depend on the password entered._

## 🧪 Running Tests

Run the unit tests using:

bash

```bash
python -m unittest discover -s tests
```

Test cases include:

- Empty passwords
- Password length
- Uppercase letters
- Lowercase letters
- Numbers
- Special characters

## 🔒 Security Considerations

- Passwords are not intentionally stored or logged.
- Uses `getpass` to hide password input in the terminal.
- Password analysis is performed locally.
- No external password transmission is required.
- Password strength estimates do not guarantee account security.

## 🔮 Future Improvements

- [ ]Develop a graphical interface using Tkinter.
- [ ]Add a random password generator.
- [ ]Add password breach checking using a privacy-preserving method.
- [ ]Improve password pattern detection.
- [ ]Add detailed password security reports.
- [ ]Add passphrase analysis.

## 📚 Learning Objectives

This project demonstrates practical experience with:

- Python programming
- Cybersecurity fundamentals
- Password security
- Regular expressions
- Functions and modular programming
- Input validation
- Software testing
- Git and GitHub

## ⚠️ Disclaimer

This project is intended for educational purposes and cybersecurity awareness. It is not a complete security auditing solution. Password strength ratings are estimates and cannot guarantee protection against compromise.

## 👨‍💻 Author

**Your Name**

GitHub: @YOUR-USERNAME

---

⭐ If you find this project useful, consider giving the repository a star\!

## How to add it to GitHub

1. Open your GitHub repository.
2. Click `README.md`.
3. Click the pencil icon (Edit).
4. Select all existing content and replace it with the README above.
5. Click Commit changes.
6. Add the commit message: `Update project README`.

Your repository will now have a clean, professional project landing page.
