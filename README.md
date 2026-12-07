# Job Feed Starter – Beep Engineering Hiring Task

## Overview

A small Python job feed that cleans, normalizes, deduplicates and filters 325 fictional job posts from `data/jobs.json`.

This project extends the original starter repository with a FastAPI-based search API for the Backend Engineering hiring task.

## Technology Stack

- Python 3.10
- FastAPI
- Uvicorn
- Pytest
- JSON

## Bugs Fixed

- Fixed case-insensitive city alias normalization.
- Corrected minimum experience extraction from experience ranges.
- Fixed duplicate detection involving case differences and URL tracking parameters.

See `ISSUE.md` for the original reported issues.

## Features

- City-based filtering
- Case-insensitive job title search
- City alias normalization
- Fresher eligibility filtering
- Newest-first sorting
- Interactive Swagger API documentation

## Installation

Install the required dependencies:

    python -m pip install -r requirements.txt

## Run the Application

    python -m uvicorn jobfeed.api:app --reload

Local server: http://127.0.0.1:8000

Swagger documentation: http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Application status |
| GET | /jobs | Search and filter jobs |

## Query Parameters

| Parameter | Default | Description |
|---|---|---|
| city | None | Filter by city |
| q | None | Search by job title |
| fresher_only | true | Filter jobs accepting 0–1 years of minimum experience |

## Example Requests

    GET /jobs
    GET /jobs?city=Pune&q=analyst
    GET /jobs?city=Bangalore
    GET /jobs?fresher_only=false

## Run Tests

    python -m pytest -q

## Test Results

- Original tests: 3 passed
- Additional search tests: 8 passed
- Total: 11 passed
- Failed: 0

## Known Limitations

- URL deduplication removes all query parameters, including potentially meaningful parameters.
- The application uses a static JSON dataset.
- The API has been tested locally.

## Author

Jay Patil

Submitted for the Beep Engineering Hiring Task – Backend Track.