# Ghana Healthcare Dashboard for Policy Makers

A web-based healthcare dashboard built with Python (Flask) and JavaScript that visualizes public health data to support evidence-based policy decisions across Ghana’s regions.

## Features

### Summary Statistics

- Total active disease cases across all regions
- Total deaths and recovery rates
- Hospital bed availability and occupancy rates
- Active health alerts count

### Interactive Charts

- Disease cases breakdown by type (Doughnut chart)
- Total cases by region (Bar chart)
- Vaccination coverage by region and vaccine type (Bar chart)
- Cases vs Deaths vs Recovered by disease (Grouped bar chart)

### Hospital Capacity Monitor

- Real-time bed occupancy rates for major hospitals
- Visual occupancy bars with color-coded alerts
- Available beds tracking across all facilities

### Health Alerts System

- Color-coded alerts by severity (High, Medium, Low)
- Outbreak alerts, capacity warnings, and vaccination coverage alerts
- Region-specific alert tracking

## How to Run

1. Install Python 3 on your computer
1. Install Flask:
   pip install flask
1. Navigate to this folder in your terminal
1. Run the application:
   python app.py
1. Open your browser and go to:
   <http://127.0.0.1:5000>

## Technologies Used

- Python 3
- Flask (web framework)
- SQLite3 (database)
- HTML5 and CSS3
- JavaScript
- Chart.js (data visualization)

## Project Structure

- app.py - Main Flask application and API endpoints
- templates/dashboard.html - Frontend dashboard interface
- healthcare.db - SQLite database (created automatically on first run)

## Data

The dashboard uses simulated health data for Ghana’s regions including Greater Accra, Ashanti, Northern, Western, and Eastern regions. In a production environment this would connect to real health data APIs from the Ghana Health Service or WHO.

## Research Context

This project was built as part of research into Health Informatics and digital health solutions for Sub-Saharan Africa. It demonstrates how technology can support evidence-based health policy decisions in low-resource settings.

## Author

Emmanuel Owusu Adu
Computer Science Graduate | Health Informatics Researcher
Interests: Health Informatics, Information Systems, Information Science
<https://www.linkedin.com/in/emmanuel-owusu-adu-037084341>