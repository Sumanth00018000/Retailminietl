# Retail Mini ETL

A beginner-friendly Python project for data ETL (Extract, Transform, Load) operations.

## Project Structure

```
Retailminietl/
├── src/              # Source code
├── tests/            # Test files
├── data/
│   ├── raw/          # Raw data files
│   └── processed/    # Processed data files
├── db/               # Database files
├── docs/             # Documentation
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

## Quick Start

### 1. Create Virtual Environment

```bash
python -m venv .venv
```

### 2. Activate Virtual Environment

**On Windows:**
```bash
.venv\Scripts\activate
```

**On macOS/Linux:**
```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Tests

```bash
pytest
```

### 5. Run Script

Create a Python script in the `src/` folder and run:

```bash
python -m src.your_script
```

## Getting Started

1. Add your Python scripts to the `src/` folder
2. Add test files to the `tests/` folder (name them `test_*.py`)
3. Place raw data in `data/raw/`
4. Store processed data in `data/processed/`
5. Add any database files to `db/`

## Development Tips

- Always activate your virtual environment before working
- Run tests frequently with `pytest`
- Keep raw data separate from processed data
- Use `src/__init__.py` to make the src folder a Python package for imports

## Deactivate Virtual Environment

When you're done, deactivate the virtual environment:

```bash
deactivate
```
