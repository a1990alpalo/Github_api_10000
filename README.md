# GitHub Repository API Project

A Python application that uses the GitHub REST API to retrieve and display information about popular Python repositories. The program searches for repositories with more than 10,000 stars and orders the results from highest to lowest star count.

## Author

Alberto Medina

## Project Description

This project demonstrates how Python can communicate with a web API, convert a JSON response into Python data structures, and extract selected information from nested dictionaries and lists.

The program sends a request to GitHub’s repository search endpoint and displays information about each repository returned on the first page of results.

The displayed information includes:

* Repository name
* Owner’s GitHub username
* Number of stars
* Repository URL
* Creation date
* Most recent update date
* Repository description

## Concepts Practiced

This project applies the following Python and API concepts:

* Importing and using the Requests library
* Sending HTTP GET requests
* Defining API query parameters
* Sending request headers
* Checking HTTP status codes
* Handling unsuccessful responses with `raise_for_status()`
* Converting JSON responses into Python dictionaries
* Accessing nested dictionaries and lists
* Inspecting API response keys
* Iterating through repository results
* Handling missing descriptions with `.get()`
* Displaying Unicode characters with UTF-8 encoding
* Managing project dependencies with a virtual environment

## API Request

The program sends a request to GitHub’s repository search endpoint:

```text
https://api.github.com/search/repositories
```

The search uses the following parameters:

```python
params = {
    "q": "language:python stars:>10000",
    "sort": "stars",
    "order": "desc",
}
```

These parameters instruct GitHub to:

1. Search for repositories whose primary language is Python.
2. Include repositories with more than 10,000 stars.
3. Sort the repositories by star count.
4. Return the results in descending order, from most to least starred.

## Project Structure

```text
github_api_project/
├── .gitignore
├── README.md
├── python_repos.py
└── requirements.txt
```

## Requirements

* Python 3.14 or later
* Requests

The project environment also includes Plotly and pytest for future visualization and testing work.

## Installation

Clone the repository and move into the project directory:

```bash
git clone <repository-url>
cd github_api_project
```

Activate your preferred Python virtual environment and install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Program

Run the application from the project directory:

```bash
python python_repos.py
```

A successful request begins with output similar to:

```text
Status code: 200
Total repositories: 988
Complete results: True
Repositories returned: 30
```

The exact repository count, star counts, update dates, and results may change because the program retrieves live data from GitHub.

## API Response Structure

The main JSON response contains the following top-level keys:

```text
total_count
incomplete_results
items
```

The `items` value contains a list of repository dictionaries. Each dictionary provides fields such as:

```text
name
owner
stargazers_count
html_url
created_at
updated_at
description
```

The program loops through these repository dictionaries and displays selected information in a human-readable format.

## Error Handling

The program uses:

```python
response.raise_for_status()
```

This raises an exception if GitHub returns an unsuccessful HTTP response.

It also provides a default message when a repository does not have a description:

```python
repo_dict.get("description") or "No description available"
```

UTF-8 output is enabled so the program can display international characters and symbols contained in repository descriptions.

## Future Improvements

Future versions of the project may include:

* An interactive Plotly bar chart
* Repository names linked to their GitHub pages
* Custom hover information
* Pagination for retrieving more than 30 repositories
* Automated tests with pytest
* Additional filters for language, stars, forks, and creation date

## Acknowledgments

This project was created while studying Chapter 17, “Working with APIs,” and applies API, JSON-processing, and data-visualization concepts using live information from GitHub.
