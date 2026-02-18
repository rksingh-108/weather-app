# 🌤️ Weather Info App

A Flask web application that shows real-time weather information for any city in the world using the OpenWeatherMap API.

---

## 📸 Preview

Search any city and instantly see:
- 🌡️ Temperature & Feels Like
- 💧 Humidity
- 💨 Wind Speed
- 🌥️ Weather condition with icon

---

## ⚙️ Features

- Real-time weather data from OpenWeatherMap API
- Clean, modern UI with glassmorphism design
- Handles errors gracefully — invalid city, no internet, empty input
- Fully responsive — works on mobile and desktop
- Built with pure Flask + Jinja2 templates (no frontend framework)

---

## 🚀 How to Run

**Step 1 — Clone the repository:**
```bash
git clone https://github.com/rksingh-108/weather-app.git
cd weather-app
```

**Step 2 — Create a virtual environment:**
```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

# On Mac/Linux:
source venv/bin/activate
```

**Step 3 — Install dependencies:**
```bash
pip install -r requirements.txt
```

**Step 4 — Get a free API key:**
- Go to [openweathermap.org](https://openweathermap.org)
- Sign up for a free account
- Go to API Keys section and copy your key

**Step 5 — Add your API key:**
- Open `app.py`
- Replace `"your_api_key_here"` with your actual API key

**Step 6 — Run the app:**
```bash
python app.py
```

**Step 7 — Open in browser:**
```
http://127.0.0.1:5000
```

---

## 🛠️ Built With

- Python 3
- Flask
- Requests
- OpenWeatherMap API
- HTML & CSS (Glassmorphism UI)

---

## 📁 Project Structure

```
weather-app/
│
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
└── templates/
    └── index.html      # Frontend template (Jinja2)
```

---

## 👨‍💻 Author

**Ritikesh Kumar Singh**  
GitHub: [@rksingh-108](https://github.com/rksingh-108)  
LinkedIn: [Ritikesh Kumar Singh](https://linkedin.com/in/ritikesh-kumar-singh)
