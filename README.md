<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=venom&height=200&color=0:171126,50:352052,100:7956A8&text=GENAI%20LAB&fontColor=F3E9FF&fontSize=55&fontAlignY=45&desc=Learning%20Python%20%7C%20Exploring%20Data%20%7C%20Experimenting%20with%20AI&descAlignY=68&descSize=14&animation=fadeIn" />

<br/>

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=15&duration=3000&pause=1000&color=C9A7FF&center=true&vCenter=true&width=600&lines=From+Python+Fundamentals+to+Generative+AI;Exploring+Data+with+Pandas+%26+NumPy;Building+with+Flask;Experimenting+with+Local+LLMs" />

<br/><br/>

<img src="https://img.shields.io/badge/Python-Learning-9D7CD8?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/Generative%20AI-Experiments-BB9AF7?style=for-the-badge&logo=openai&logoColor=white" />
<img src="https://img.shields.io/badge/Ollama-Local%20LLMs-7654A5?style=for-the-badge" />
<img src="https://img.shields.io/badge/Status-Learning%20%26%20Practice-352052?style=for-the-badge" />

</div>

---

## ✦ About This Repository

Welcome to **GenAI-tt** — a collection of programming exercises, practical experiments, data-analysis activities, and beginner-friendly Generative AI explorations.

This repository documents a learning journey across different areas of Python development, starting with programming fundamentals and gradually exploring data handling, visualization, web development, and locally running AI models.

Rather than being one standalone application, this repository brings together smaller exercises and experiments developed while learning and practising different technologies.

### ✨ What You'll Find Here

- Python programming fundamentals and assignments.
- Data manipulation and exploration using Pandas.
- Numerical computing with NumPy.
- Data visualization using Matplotlib.
- Basic web applications using Flask.
- Experiments with locally running Large Language Models.
- Beginner-friendly Generative AI applications using Ollama.

---

## 🗂️ Repository Structure

```text
GenAI-tt/
│
├── ai/
│   ├── 1.py
│   ├── 2.py
│   ├── 3.py
│   ├── 4.py
│   ├── requirements.txt
│   ├── LLM_Simple_Explanation_and_Beginner_Examples.docx
│   └── Ollama_Introduction_to_Local_Generative_AI.docx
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
│           └── data.csv
│
├── assignment1.py
├── day01.py
├── day02.py
├── data.csv
└── requirements.txt (to be added)
```

---

## 🐍 01. Python Programming

The initial exercises focus on understanding Python syntax and developing programming fundamentals.

### Topics Covered

- Variables and data types.
- User input and output.
- Type conversion.
- Arithmetic operations.
- Conditional statements.
- Loops and nested loops.
- Pattern printing.
- Lists and basic calculations.
- Finding greatest and smallest values.
- Number swapping.
- Basic mathematical programs.

**Files:**
- `day01.py`
- `assignment1.py`

---

## 📊 02. Data Analysis & Numerical Computing

Exploring how Python can be used to read, manipulate, understand, and visualize structured data.

### Libraries

| Library | Purpose |
|---|---|
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computing and arrays |
| Matplotlib | Data visualization |

### Concepts Practised

**Pandas**
- Reading CSV files.
- Exploring DataFrames.
- Selecting columns.
- Filtering records.
- Sorting datasets.
- Identifying missing values.
- Generating descriptive statistics.

**NumPy**
- Creating arrays.
- Array indexing and slicing.
- Iterating through arrays.
- Concatenating arrays.
- Splitting arrays.
- Reshaping arrays.
- Finding elements using conditions.

**Matplotlib**
- Line plots.
- Bar charts.
- Histograms.
- Visualizing numerical distributions.

**Files:**
- `assignment1.py`
- `day02.py`
- `data.csv`

---

## 🌐 03. Flask — Dataset Display

A small Flask application that reads a CSV dataset using Pandas and displays its contents through an HTML page.

### How It Works

1. Flask handles the incoming browser request.
2. Pandas reads the CSV dataset.
3. The DataFrame is converted into an HTML table.
4. Flask renders the table using a Jinja template.

### Technologies

`Python` `Flask` `Pandas` `HTML` `Bootstrap`

**Location:** `flask/flask_data_display/`

### Run the Application

Navigate to the Flask project:

```bash
cd flask/flask_data_display
```

Install the required packages:

```bash
pip install flask pandas
```

Start the application:

```bash
python app.py
```

Open the local development address displayed by Flask in your browser.

### Additional Interface Experiment

The `site/` directory contains a separate static **People Directory** interface built using:

- HTML
- CSS
- JavaScript

Its features include:

- Dataset summary cards.
- Search functionality.
- City-based filtering.
- Column sorting.
- CSV download.

Open `site/index.html` in a browser to explore the static interface.

---

## 🤖 04. Generative AI Experiments

This section explores beginner-friendly applications of Large Language Models using **Ollama**.

The experiments use locally running models to generate responses based on user-provided prompts.

### Experiments

| File | Experiment | Description |
|---|---|---|
| `1.py` | AI Story Generator | Generates a short story from a character, location and theme |
| `2.py` | AI Question Answering | Accepts a question and generates an AI response |
| `3.py` | AI Email Generator | Creates a professional email from a given purpose |
| `4.py` | AI Quiz Generator | Generates five multiple-choice questions on a selected topic |

### Technologies

- Python
- Ollama
- Local Large Language Models
- Prompt Engineering
- JSON-based model communication

### Getting Started

Install [Ollama](https://ollama.com/) and make sure its local service is running.

Download the model used by the experiments:

```bash
ollama pull llama3.2
```

Install the Python package:

```bash
pip install -r ai/requirements.txt
```

Run an experiment from the repository root:

```bash
python ai/2.py
```

Other experiments:

```bash
python ai/1.py
python ai/3.py
python ai/4.py
```

**Note:** These experiments require Ollama and the selected model to be available locally. The first experiment also includes its own local-service availability checks.

---

## 🧠 Concepts I'm Exploring

This repository provides a foundation for exploring:

- Python programming and problem-solving.
- Data analysis and data visualization.
- Working with structured datasets.
- Web application development.
- Large Language Models (LLMs).
- Prompt engineering.
- Running AI models locally.
- Building small AI-powered utilities.

---

## 📚 Learning Resources

The `ai/` directory also contains introductory learning documents:

- `LLM_Simple_Explanation_and_Beginner_Examples.docx`
- `Ollama_Introduction_to_Local_Generative_AI.docx`

These resources accompany the practical experiments and provide additional introductory material.

---

## 🔭 Future Exploration

Some directions for extending this learning workspace:

- More structured Python exercises.
- Additional Pandas and NumPy projects.
- Interactive data dashboards.
- More Flask applications and REST API experiments.
- Exploring different locally hosted LLMs.
- Building practical AI-powered applications.
- Experimenting with Retrieval-Augmented Generation (RAG).

---

## 👩‍💻 Author

**Varshini V**  
Computer Science & Engineering Undergraduate

- GitHub: [@varshiniv-dev](https://github.com/varshiniv-dev)
- LinkedIn: [Varshini V](https://www.linkedin.com/in/varshini-v-cs)
- Portfolio: [varshiniv.dev](https://varshiniv.dev)

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:7956A8,50:352052,100:171126&height=100&section=footer" />

*Learning by experimenting. Growing by building.*

</div>
