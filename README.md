# Server Inventory and Health Reporting Tool

## Overview

A Python-based automation tool that analyses server inventory data, identifies high CPU utilisation and missing ownership tags, and generates a structured CSV report.

## Features

- Loads server inventory data from a JSON file.
- Counts total, running and stopped servers.
- Identifies servers with CPU utilisation of 80% or higher.
- Detects servers with missing owner tags.
- Generates a CSV inventory report.
- Handles missing files and invalid JSON data.

## Technologies Used

- Python 3
- Linux (Ubuntu)
- JSON
- CSV
- Git and GitHub

## Project Structure

- `inventory.py` — Main Python application.
- `servers.json` — Sample server inventory data.
- `report.csv` — Generated inventory report.

## Usage

Run the following command from the project directory:

`python3 inventory.py`

## Sample Output

- Total servers: 7
- Running servers: 5
- Stopped servers: 2
- High CPU servers: web-01, cache-01
- Missing owner tags: web-03, cache-01

## Future Improvements

- Integration with cloud provider APIs.
- Configurable CPU utilisation thresholds.
- Automated alert notifications.
- Server data validation.
- Scheduled report generation.

## Author

Abubakr Lawal