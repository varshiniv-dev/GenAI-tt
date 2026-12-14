<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=venom&height=200&color=0:171126,50:352052,100:7956A8&text=GENAI%20LAB&fontColor=F3E9FF&fontSize=55&fontAlignY=45&desc=Python%20%7C%20Data%20%7C%20Flask%20%7C%20Generative%20AI%20%7C%20Creative%20Design&descAlignY=68&descSize=14&animation=fadeIn" />

<br/>

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=15&duration=3000&pause=1000&color=C9A7FF&center=true&vCenter=true&width=650&lines=Learning+Python+by+building;Exploring+data+and+web+development;Experimenting+with+local+LLMs;Turning+ideas+into+small+projects" />

<br/><br/>

<img src="https://img.shields.io/badge/Python-Learning-9D7CD8?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/Flask-Web%20Development-BB9AF7?style=for-the-badge&logo=flask&logoColor=white" />
<img src="https://img.shields.io/badge/Generative%20AI-Experiments-7654A5?style=for-the-badge" />
<img src="https://img.shields.io/badge/Canva-Creative%20Design-352052?style=for-the-badge&logo=canva&logoColor=white" />

</div>

---

## ✦ About This Repository

**GenAI-tt (GenAI Lab)** is a personal learning workspace containing Python practice, data-analysis exercises, Flask applications, local Generative AI experiments, and creative design assignments.

The repository has grown through hands-on practice: from Python fundamentals and working with datasets to building browser-based applications, experimenting with locally hosted language models, and documenting AI-assisted design work.

It is a collection of learning activities and small projects rather than one single application.

## 🧭 What's Inside

| Area | What you'll find |
|---|---|
| Python Fundamentals | Beginner exercises, assignments, input/output, conditions, loops and problem-solving |
| Data Analysis | CSV handling and introductory Pandas, NumPy and Matplotlib practice |
| Flask | A small web application that displays CSV data |
| Generative AI | Command-line experiments using Ollama and locally hosted language models |
| StoryForge AI | A Flask-based web app that generates short stories through the local Ollama API |
| Canva Design Assignments | Ten graphic-design outputs, assignment documentation and Gemini prompt-file placeholders |

---

## 🗂️ Repository Structure

```text
GenAI-tt/
│
├── ai/
│   ├── 1/
│   │   └── 1.py
│   ├── 1.py ... 11.py
│   ├── requirements.txt
│   └── learning documents (.docx)
│
├── canva assignment/
│   ├── README.md
│   ├── designs/
│   │   ├── birthday-poster.png
│   │   ├── save-environment.png
│   │   ├── visiting-card1.png
│   │   ├── visiting-card2.png
│   │   ├── college-invitation.png
│   │   ├── instagram-post.png
│   │   ├── restaurant-menu.png
│   │   ├── certificate.png
│   │   ├── ppt-cover'.png
│   │   ├── product-advertisement.png
│   │   └── weekly-timetable.png
│   └── gemini-prompts/
│       └── 01–10 assignment prompt files
│
├── flask/
│   └── flask_data_display/
│       ├── app.py
│       ├── data.csv
│       ├── templates/
│       │   └── index.html
│       └── site/
│           ├── index.html
│           ├── styles.css
│           ├── app.js
│           ├── data.csv
│           └── README.md
│
├── storyforge-ai/
│   ├── app.py
│   ├── ollama_service.py
│   ├── requirements.txt
│   ├── README.md
│   ├── templates/
│   ├── static/
│   └── tests/
│
├── assignment1.py
├── day01.py
├── day02.py
├── data.csv
└── README.md
```

The virtual environment and editor configuration are local development artifacts and are not part of the intended source-code structure.

---

## 🐍 01. Python Programming

The root-level Python files and exercises in `ai/` document practice with Python syntax and basic programming concepts.

### Topics explored

- Variables, data types and type conversion.
- Input and output.
- Arithmetic and basic mathematical operations.
- Conditional statements.
- Loops and nested loops.
- Pattern printing.
- Lists and simple calculations.
- Introductory problem-solving exercises.

**Related files:** `assignment1.py`, `day01.py`, `day02.py`, and scripts in `ai/`.

---

## 📊 02. Data Analysis & Numerical Computing

Introductory exercises explore how Python can be used to read, inspect, manipulate and visualize structured data.

| Library | Purpose |
|---|---|
| Pandas | Reading and analysing tabular data |
| NumPy | Numerical operations and arrays |
| Matplotlib | Creating basic data visualizations |

### Concepts practised

- Reading CSV files and exploring DataFrames.
- Selecting, filtering and sorting data.
- Checking missing values and descriptive statistics.
- Creating, indexing, slicing and reshaping NumPy arrays.
- Basic plots such as line charts, bar charts and histograms.

**Related files:** `assignment1.py`, `day02.py`, and `data.csv`.

---

## 🌐 03. Flask — Dataset Display

**Location:** `flask/flask_data_display/`

A small Flask application that reads a CSV file with Pandas and renders the records as an HTML table using a Jinja template.

### Run locally

From the repository root:

```bash
cd flask/flask_data_display
python -m pip install flask pandas
python app.py
```

Open the local address printed by Flask in your browser.

### Static People Directory

The `site/` folder contains a separate browser-based interface built with HTML, CSS and JavaScript. It includes:

- Dataset summary cards.
- Search and city filtering.
- Column sorting.
- CSV download.

Open `flask/flask_data_display/site/index.html` in a browser to try the static version. See its own README for GitHub Pages publishing instructions.

---

## 🤖 04. Generative AI Experiments with Ollama

**Location:** `ai/`

This folder contains small command-line experiments that send prompts to locally running language models through the Ollama Python library.

### Experiments

| File | Experiment |
|---|---|
| `1.py` | AI story generation using a local Ollama model |
| `2.py` | Question answering |
| `3.py` | Email generation |
| `4.py` | Multiple-choice quiz generation |
| `5.py` | Language translation |
| `6.py` | Python code generation |
| `7.py` | Interactive terminal chatbot |
| `8.py` | Product description generation |
| `9.py` | Resume summary generation |
| `10.py` | Social media post generation |
| `11.py` | Comparing responses from two local models |

The additional `ai/1/1.py` script is another story-generation experiment with local Ollama availability checks.

### Requirements

- Python.
- [Ollama](https://ollama.com/) installed and running locally.
- The Ollama model used by the script installed on your machine.
- The Python package listed in `ai/requirements.txt`.

### Set up and run

From the repository root:

```bash
ollama pull llama3.2
python -m pip install -r ai/requirements.txt
python ai/2.py
```

Run another experiment by replacing `2.py` with the desired script name.

**Note:** These scripts use a locally running Ollama service. Model availability and resource requirements depend on the model selected. Some experiments may use a different model, such as `qwen2.5:3b`.

The `ai/` folder also contains two introductory Word documents about Large Language Models and Ollama.

---

## ✍️ 05. StoryForge AI — Local Story Generator

**Location:** `storyforge-ai/`

StoryForge AI is a browser-based short-story generator built with Flask and Ollama. Users provide a character, location and theme, choose an installed local model, and generate a story.

### Highlights

- Flask-powered web interface.
- Local model discovery through the Ollama API.
- Ollama server availability checks.
- Story generation with input validation.
- Copying and downloading generated stories.
- Automated tests using Flask's test client and mocked Ollama responses.

### Run locally

Install Ollama and download a model:

```bash
ollama pull llama3.2
```

Then, from the project folder:

```bash
cd storyforge-ai
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies and start the app:

```bash
python -m pip install -r requirements.txt
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000).

### Run tests

```bash
python -m unittest discover -s tests -v
```

See [storyforge-ai/README.md](storyforge-ai/README.md) for the detailed setup guide.

---

## 🎨 06. Canva Design Assignments

**Location:** `canva assignment/`

A set of ten graphic-design assignments created in Canva. The exported designs are stored in `designs/`, with a separate folder for the corresponding Gemini prompt documents.

| No. | Assignment | Design file |
|---|---|---|
| 01 | Birthday Poster | `birthday-poster.png` |
| 02 | Save Environment Poster | `save-environment.png` |
| 03 | Personal Visiting Card | `visiting-card1.png`, `visiting-card2.png` |
| 04 | College Event Invitation | `college-invitation.png` |
| 05 | Instagram Social Media Post | `instagram-post.png` |
| 06 | Restaurant Menu | `restaurant-menu.png` |
| 07 | Certificate Design | `certificate.png` |
| 08 | PowerPoint Cover Slide | `ppt-cover'.png` |
| 09 | Product Advertisement | `product-advertisement.png` |
| 10 | Student Weekly Timetable | `weekly-timetable.png` |

**Tools:** Canva, Google Gemini, Visual Studio Code, Git and GitHub.

The `gemini-prompts/` directory contains one Markdown file for each assignment. These files are intended to document the prompts used to develop the design concepts. Add the final prompt text to each file so the prompt documentation is complete.

See [canva assignment/README.md](canva%20assignment/README.md) for the assignment overview.

---

## 🧰 Tools & Technologies

- **Language:** Python
- **Data:** Pandas, NumPy, Matplotlib
- **Web:** Flask, HTML, CSS, JavaScript
- **Local AI:** Ollama and locally hosted language models
- **Creative design:** Canva and Google Gemini
- **Development:** Visual Studio Code, Git and GitHub

## 📚 Learning Goals

Through these exercises and projects, I am practising:

- Writing and understanding Python programs.
- Working with structured data and visualizations.
- Building simple web applications.
- Connecting Python applications to local AI models.
- Writing prompts for practical Generative AI use cases.
- Exploring user-interface design and visual communication.
- Organizing, documenting and version-controlling projects.

## 🔭 What's Next

- Add more structured Python and data-analysis exercises.
- Expand Flask applications and experiment with APIs.
- Explore additional local language models and prompt patterns.
- Improve and extend the StoryForge AI application.
- Complete the Gemini prompt documentation for the Canva assignments.
- Build more practical projects that combine software development and AI.

---

## 👩‍💻 Author

**Varshini V**  
Computer Science & Engineering Student

- GitHub: [@varshiniv-dev](https://github.com/varshiniv-dev)
- LinkedIn: [Varshini V](https://www.linkedin.com/in/varshini-v-cs)
- Portfolio: [Portfolio Website](https://varshiniv-dev.github.io/portfolio/)

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:7956A8,50:352052,100:171126&height=100&section=footer" />

*Learning by experimenting. Growing by building.*

</div>