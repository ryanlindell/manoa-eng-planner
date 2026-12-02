# Mānoa Engineering Planner

The planner uses checked-in course and degree data to help plan engineering coursework at UH Mānoa.

From the repository root, start a local server with Python 3:

```powershell
python -m http.server 8000 --bind 127.0.0.1
```

- Open **http://127.0.0.1:8000/web/** for the degree planner.
- Open **http://127.0.0.1:8000/visualizer/** to explore prerequisite graphs.
- Open **http://127.0.0.1:8000/visualizer/analysis.html** to compare catalogs and browse STAR offerings.

Install the Python dependencies and run the tests from the repository root:

```powershell
python -m pip install -r requirements.txt
python -m pytest tests
```

The course parser tests include small HTML fixtures. Local catalog captures in `pages/`, when present, also go through the parser's coverage and required-field checks.
