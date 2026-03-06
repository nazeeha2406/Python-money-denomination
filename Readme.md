# 💰 Money Denomination

A Python-based command-line program that takes the number of currency notes 
as input and calculates the total amount with a detailed breakdown and summary.

---

## 📌 Table of Contents
- [About the Project](#about-the-project)
- [Features](#features)
- [Concepts Used](#concepts-used)
- [How to Run](#how-to-run)
- [Sample Input & Output](#sample-input--output)
- [Program Logic](#program-logic)
- [Screenshot](#screenshot)
- [Author](#author)

---

## 📖 About the Project
This project was built as a small Python exercise to practice:
- Taking multiple user inputs
- Performing arithmetic operations
- Formatting output with proper alignment
- Using loops and validation

---

## ✨ Features
- ✅ Enter number of notes for each denomination
- ✅ Displays value of each denomination
- ✅ Input validation — rejects negative numbers
- ✅ Repeat option — run again without restarting
- ✅ Summary section showing Total, Total Notes, Highest Value
- ✅ Perfectly aligned output using `%d` formatting

---

## 🛠️ Concepts Used
- `int(input())` — Taking user input
- `%d` format specifier — Aligned number formatting
- `%-15s` — Left aligned string formatting
- `if / else` — Input validation
- `while True` — Repeat loop
- `break` — Exit the loop
- `max()` — Finding highest denomination value

---

## 💻 How to Run
Requirements: Python 3.x
```bash
# Clone the repository
git clone https://github.com/nazeeha2406/Python-money-denomination.git

# Navigate to the folder
cd money-denomination

# Run the program
python money_calc.py
```

---

## 📥 Sample Input & Output
```
No of 2000 Notes ? 21
No of 500  Notes ? 12
No of 200  Notes ? 12
No of 100  Notes ? 12
No of 50   Notes ? 12
No of 20   Notes ? 21
No of 10   Notes ? 12

      MONEY DENOMINATION
==============================
2000 X          21 =  42000
 500 X          12 =   6000
 200 X          12 =   2400
 100 X          12 =   1200
  50 X          12 =    600
  20 X          21 =    420
  10 X          12 =    120
==============================
Total           =  52740
Total Notes     =    102
Highest Value   =  42000
==============================

Run again? (Y/N):
```

---

## 🔍 Program Logic
```
Step 1: Take number of notes for each denomination as input
Step 2: Validate — if any value is negative, show error
Step 3: Calculate value of each denomination (notes × value)
Step 4: Calculate Total Amount, Total Notes, Highest Value
Step 5: Display aligned output
Step 6: Ask user to run again
```

---

## 👤 Author
Your Name
- GitHub: @nazeeha2406

⭐ If you found this helpful, feel free to star the repo!