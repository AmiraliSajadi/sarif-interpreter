# sarif-interpreter

sarif-interpreter is a lightweight Python library to parse SARIF results from tools like Semgrep and CodeQL into tidy pandas DataFrames.

It’s especially useful when you want to analyze SARIF outputs at scale, filtering by severity, exporting to CSV/Excel, or doing further analysis on sarif files.

Because tools like CodeQL and Semgrep each structure their SARIF a little differently, this library normalizes the most important fields and gives you a consistent interface to work with. Future tools can be added easily.

## Installation
```bash
pip install sarif-interpreter
```

or for local development:
```bash
git clone https://github.com/yourname/sarif-interpreter.git
cd sarif-interpreter
pip install -e .
```

## Usage
```python
from sarif_interpreter import parse_semgrep_sarif, parse_codeql_sarif

# Parse Semgrep results
semgrep_df = parse_semgrep_sarif("semgrep_results.sarif")
print(semgrep_df.head())

# Parse CodeQL results
codeql_df = parse_codeql_sarif("codeql_results.sarif")
print(codeql_df.head())

# Export
semgrep_df.to_csv("semgrep_findings.csv", index=False)
codeql_df.to_excel("codeql_findings.xlsx", index=False)
```

Both functions return a pandas Dataframe with columns like:
- file
- rule_id
- name
- line_range
- message
- shortDescription
- fullDescription
- precision
- ...
