# 🎂 Birthday Magic Square

A Django-based web application that generates a **4×4 Magic Square** using a traditional birthday-based method.

Enter your date of birth in **DD, MM, CC, YY** format and generate a magic square along with its calculated magic constant.

## ✨ Features

- Dropdown-based date component selection
- Day (DD): 1–31
- Month (MM): 1–12
- Century digits (CC): 15–30
- Year digits (YY): 0–99
- Generates a 4×4 magic square
- Calculates the magic constant
- Responsive and animated user interface
- Simple and interactive design

## 🧮 How It Works

The application uses four components of a birth date:

| Component | Description | Range |
|---|---|---|
| DD | Day | 1–31 |
| MM | Month | 1–12 |
| CC | Century digits | 15–30 |
| YY | Year digits | 0–99 |

The magic constant is calculated by adding these four values:

```text
Magic Constant = DD + MM + CC + YY
```

The application then uses the project's traditional Birthday Magic Square formula to arrange the values into a 4×4 grid.

## 🛠️ Technology Stack

- **Python** – Core programming language
- **Django** – Web framework
- **HTML5** – Page structure
- **CSS3** – Styling and animations

## 📸 Screenshots

<!-- Add your project screenshots here -->
<p align="center">
  <img src="screenshots/magic_sq_ss.png" width="800" alt="Desktop View">
  <img src="screenshots/magic_sq_ss-1.png" width="800" alt="Desktop View">
</p>
<!-- Example:
![Home Page](screenshots/home.png)
![Generated Magic Square](screenshots/magic-square.png)
-->

## 🚀 Getting Started

Follow these steps to run the project locally.

### Prerequisites

- Python 3.12 or later
- pip

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/msaini45954-png/Birthday-Magic-Square.git

cd Birthday-Magic-Square
```

**2. Create and activate a virtual environment**

Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**3. Install Django**

```bash
python -m pip install Django==6.0.1
```

**4. Start the development server**

```bash
python manage.py runserver
```

**5. Open the application**

Visit:

http://127.0.0.1:8000/

## 💻 Usage

1. Select the day (DD) from the dropdown.
2. Select the month (MM).
3. Select the century digits (CC).
4. Select the year digits (YY).
5. Click the **Generate** button.
6. View your generated 4×4 Magic Square and its magic constant.

## 📁 Project Structure

```text
Birthday-Magic-Square/
├── LICENSE
├── README.md
├── manage.py
├── screenshots/
├── static/
│   └── css/
│       └── style.css
├── templates/
│   └── base.html
├── MagicSquare/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── square/
    ├── migrations/
    │   └── __init__.py
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── tests.py
    ├── urls.py
    └── views.py
```

## 🧪 Running Tests

Run the following command to execute the project's Django tests:

```bash
python manage.py test
```

## 📝 Development Notes

- The Django development server is intended for local development only.
- Configure `SECRET_KEY`, `DEBUG`, and `ALLOWED_HOSTS` appropriately before deploying the application.
- The application uses the selected date components to generate the square; the input does not necessarily need to represent an actual calendar date.

## 📄 License

This project is licensed under the [MIT License](LICENSE).

## 👨‍💻 Author

**Mohit Saini**

- GitHub: [msaini45954-png](https://github.com/msaini45954-png)
- LinkedIn: [Mohit Saini](https://www.linkedin.com/in/mohit-saini-a11804367/)

---
