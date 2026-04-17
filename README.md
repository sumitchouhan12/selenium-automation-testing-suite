# 🚀 Selenium Automation Testing Suite

![Automation](https://img.shields.io/badge/Automation-Selenium-green)
![Python](https://img.shields.io/badge/Python-3.11-blue)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

A robust and scalable **Selenium Automation Testing Framework** built using Python.
This project follows the **Page Object Model (POM)** design pattern and demonstrates real-world automation testing practices with structured test cases and HTML reporting.

---

## 📌 Features

* ✅ Automated Login Testing (Valid / Invalid / Empty Inputs)
* ✅ Page Object Model (POM) architecture
* ✅ Explicit waits for stable execution
* ✅ HTML Test Report generation
* ✅ Clean and modular folder structure
* ✅ Easy to scale for large test suites

---

## 🛠️ Tech Stack

<p align="left">
  <img src="https://skillicons.dev/icons?i=python" height="40"/>
  <img src="https://skillicons.dev/icons?i=git" height="40"/>
  <img src="https://skillicons.dev/icons?i=github" height="40"/>
  <img src="https://skillicons.dev/icons?i=vscode" height="40"/>
</p>

* Python
* Selenium WebDriver
* WebDriver Manager
* unittest Framework
* HTML Test Runner

---

## 📂 Project Structure

```
selenium-automation-testing-suite/
│
├── Locators/
│   └── locators.py
│
├── Pages/
│   ├── loginPage.py
│   └── homePage.py
│
├── Tests/
│   └── login.py
│
├── Reports/
│   └── (Generated HTML Reports)
│
├── main.py
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/sumitchouhan12/selenium-automation-testing-suite.git
cd selenium-automation-testing-suite
```

---

### 2️⃣ Install Dependencies

```bash
pip install selenium webdriver-manager html-testRunner
```

---

### 3️⃣ Run Test Cases

```bash
python Tests/login.py
```

---

## 📊 Test Scenarios Covered

| Test Case     | Description                       |
| ------------- | --------------------------------- |
| Valid Login   | Login with correct credentials    |
| Invalid Login | Login with incorrect password     |
| Empty Fields  | Login without username & password |

---

## 📈 HTML Reports

After execution, reports are generated inside:

```
/Reports/
```

👉 Open the `.html` file in your browser to view detailed test results.

---

## 🌐 Test Website Used

https://opensource-demo.orangehrmlive.com

---

## 🔥 Key Highlights

* Industry-standard **Page Object Model (POM)**
* Stable automation using **Explicit Waits**
* Automatic driver management using **WebDriver Manager**
* Structured and maintainable codebase

---

## 🧠 Learnings from this Project

* Writing scalable automation test cases
* Implementing POM design pattern
* Handling dynamic elements using Selenium
* Generating professional test reports

---

## 🤝 Contribution

Contributions are welcome. Feel free to fork this repository and improve it.

---

## 📧 Contact

**Sumit Singh Chouhan**
BTech CSE | Python Developer

---

## ⭐ Support

If you found this project helpful, please give it a ⭐ on GitHub.
