````
# Triage CSV

A Python command-line tool for automated support ticket
validation, prioritization, and reporting.

## Overview

Triage CSV addresses a common operational problem:
determining which support requests should be handled first,
while identifying invalid and duplicate records.

The application processes structured CSV data and generates
an ordered queue of support tickets and a processing report.

## Features

- CSV file reading and data validation.
- Data normalization.
- Duplicate ticket detection.
- Priority calculation based on impact and urgency.
- Sorting by priority score and ticket ID.
- Counting accepted, duplicate, and invalid records.
- Automated text report generation.

## Priority model

Impact and urgency are restricted to integer values from
1 to 3.

The priority score is defined as:

$$
f(i,u) = i \cdot u
$$

The resulting scores are classified into four categories:

| Score | Priority | Output label |
|---|---|---|
| 1, 2 | Low | Baja |
| 3, 4 | Medium | Media |
| 6 | High | Alta |
| 9 | Critical | Crítica |

This model provides a simple, deterministic prioritization
rule that can be adapted to different business requirements.

## Design decisions

- **Validation:** invalid records are discarded and reported
  without interrupting the processing of subsequent records.
- **Deduplication:** a set tracks previously accepted ticket
  IDs, preserving the first valid occurrence of each ID.
- **Sorting:** lexicographic ordering of `(-score, id)`
  ensures descending priority scores and ascending IDs
  when scores are equal.
- **Consistency:** each processed record is classified as
  accepted, duplicate, or invalid.

## Getting started

**Requirements:** Python 3.10 or later.

No external dependencies are required.

Run the application from the repository directory:

```bash
python triage.py
```

The application reads `sample.csv` and generates `informe.txt`.

## Input format

The input CSV must contain the following columns:

```csv
id,descripcion,impacto,urgencia
T01,Email access issue,2,3
T02,System outage,3,3
```

The application uses Spanish labels and validation messages.

## Testing

Run the automated test suite:

```bash
python -m unittest -v
```

The tests cover:

- All nine combinations of valid impact and urgency values.
- Invalid argument types and out-of-range values.
- Duplicate detection and data normalization.
- Sorting and tie-breaking.
- Invalid records and empty inputs.

The nine valid input combinations correspond to the
Cartesian product of the impact and urgency domains.

## Technology stack

| Tool | Purpose |
|---|---|
| Python | Application logic |
| csv | Structured data parsing |
| collections.Counter | Record counting |
| pathlib | File path management |
| unittest | Automated testing |
| Git and GitHub | Version control |

## Limitations

- Processing is limited to one CSV file per execution.
- Ticket data is not stored persistently.
- The priority model treats impact and urgency symmetrically.
- Duplicate detection is limited to the current batch.

```
## Development process

This project was developed as a practical exercise in
Python programming, software engineering fundamentals,
and business process automation.

The initial scaffold and test suite were generated with
ChatGPT. I implemented the priority calculation and batch
processing incrementally, using ChatGPT for conceptual
explanations, implementation guidance, code review,
and debugging.
```