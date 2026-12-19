# AskMyCSV AI

Upload a CSV, check its data quality, and ask questions about the results in plain English.

AskMyCSV AI uses **Pandas** to calculate statistics, **Streamlit** to display them, and **Google Gemini** to explain them.

## Table of Contents

- [Features](#features)
- [Quick Start](#quick-start)
- [Try It with a Sample Dataset](#try-it-with-a-sample-dataset)
- [How It Works](#how-it-works)
- [Project Structure](#project-structure)
- [Limitations and Privacy](#limitations-and-privacy)
- [Roadmap](#roadmap)
- [Author](#author)

## Features

- **Preview** the uploaded table: row count, column names, and data types.
- **Check data quality**: missing values, repeated rows, and distinct values per column.
- **Summarize numerically**: mean, median, minimum, maximum, and more.
- **Ask Gemini** to explain the statistics or suggest what to investigate next.

## Quick Start

### Prerequisites

- Python 3.9 or later
- pip
- A [Gemini API key](https://aistudio.google.com/apikey) (needed for AI answers)

### 1. Get the code

Clone or download this repository, then open its folder in a terminal.

### 2. Install dependencies

**Windows (PowerShell):**

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

**macOS / Linux:**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

### 3. Configure Gemini

Create a file named `.env` next to `st.py` and add your key:

```env
GEMINI_API_KEY=your_api_key_here
```

> **Important:** Add `.env` and `.venv/` to `.gitignore`. Never commit your real API key.

### 4. Run the app

**Windows:**

```powershell
.\.venv\Scripts\python.exe -m streamlit run st.py
```

**macOS / Linux:**

```bash
.venv/bin/python -m streamlit run st.py
```

Open the local URL shown in the terminal, upload your CSV, and enter a question.

## Try It with a Sample Dataset

Save the following as `students.csv` and upload it to the app:

```csv
Name,Marks
Raj,90
Aman,80
Priya,
Rohan,70
```

Then ask:

> What is the average score, and how many scores were recorded?

**Expected answer:** an average of **80** across **3** recorded scores.

The file has four rows, but Pandas excludes Priya's missing score when calculating the mean. You can verify this in the statistical summary by checking `count` and `mean` for the `Marks` column.

## How It Works

1. **Upload:** `st.py` reads the CSV into a Pandas DataFrame.
2. **Analyze:** Pandas computes row counts, data types, missing values, duplicates, distinct values, and numerical summaries.
3. **Display:** Streamlit shows the results in the browser.
4. **Ask:** `Trying_gemi.py` builds a prompt from the dataset summary and your question, then requests an answer from Gemini.

## Project Structure

| File | Role |
| --- | --- |
| `st.py` | Handles file uploads, creates the Pandas DataFrame, and displays the analysis. |
| `Trying_gemi.py` | Builds the prompt from the dataset summary and user question, then requests an answer from Gemini. |
| `requirements.txt` | Lists the Python packages needed to run the app. |
| `.env` | Stores your Gemini API key (create this yourself; do not commit it). |

## Limitations and Privacy

### Limitations

- Gemini receives a **summary** of the data and your question, not the full table.
- A summary can show the highest score, but it usually cannot tell you *who* earned it.
- Questions that require filtering individual rows or grouping records need additional Pandas calculations.
- Always verify important answers against the displayed statistics.

### Privacy

Column names, summary values, and questions can contain sensitive information, and they are sent to Google. Use public or synthetic datasets for demos, and only send information you are authorized to share.

## Roadmap

- [ ] Let users request charts in plain English.
- [ ] Add validated Pandas operations for filters and grouped calculations.
- [ ] Export analysis results as a downloadable report.

## Author

**Raj Yadav**