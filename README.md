# 🪞 Smart Mirror

A Python-based Smart Mirror dashboard that transforms a regular display into a minimal, interactive information interface.

The project brings together useful everyday information — including the current time, date, weather and daily tasks — in one place. It is being developed as a foundation for a physical smart mirror using a display and a two-way mirror.

## 🖥️ Demo

A preview of the Smart Mirror dashboard will be added here.

<!-- Add a screenshot of the running application here -->
<!-- ![Smart Mirror Dashboard](screenshots/smart-mirror-preview.png) -->

## ✨ Features

- **Live Clock:** Displays the current time with automatic updates.
- **Date Display:** Shows the current day and date.
- **Weather Updates:** Fetches weather information for Delhi using the Open-Meteo API.
- **To-Do List:** Add and manage daily tasks directly from the dashboard.
- **Task Management:** Mark tasks as completed.
- **Task Persistence:** Stores tasks locally using JSON so they remain available when the application is reopened.
- **Minimal Dashboard:** Features a dark interface designed with smart mirror displays in mind.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Tkinter | Graphical user interface |
| JSON | Local task storage |
| Open-Meteo API | Weather data |

## 📁 Project Structure

```text
Smart-Mirror/
│
├── main.py       # Main dashboard and application logic
├── weather.py    # Weather data retrieval
├── tasks.json    # Local task storage
└── README.md     # Project documentation
```

## ⚙️ Getting Started

### Prerequisites

- Python 3.9 or above
- Git
- Visual Studio Code (optional)

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/manshitachaudhary-pixel/Smart-Mirror.git
```

**2. Navigate to the project directory**

```bash
cd Smart-Mirror
```

**3. Run the application**

```bash
python3 main.py
```

## 🔮 Future Improvements

- Raspberry Pi integration.
- Physical two-way mirror display setup.
- Additional dashboard customisation.
- Integration with more smart home features.

## 👩‍💻 Developer

**Manshita Chaudhary**

Computer Science Undergraduate | Aspiring Data Scientist

[GitHub Profile](https://github.com/manshitachaudhary-pixel)

---

*Built with Python, curiosity, and a little creativity. ✨*
