README — Simulated Production Incident Flask App

Project Purpose

This project is a small Flask application created to simulate a production incident.

It contains a memory leak to help practice debugging, monitoring, and Root Cause Analysis (RCA).

App Features

An endpoint /leak that deliberately consumes memory on each request.

A health check endpoint / that returns a simple "App is running normally" message.

Logs requests and memory usage for analysis.

Requirements

Python 3.12 or compatible version.

Flask library installed via pip.

Optional: memory profiler for detailed memory monitoring.

Setup Instructions

Clone the repository to your local machine.

Navigate to the project folder.

Create a Python virtual environment.

Activate the virtual environment.

Install dependencies using pip.

Run the application using Python.

How to Run the App

Start the Flask app.

Visit http://127.0.0.1:5000/ for the health check.

Visit http://127.0.0.1:5000/leak to trigger the memory leak.

Steps to Reproduce the Incident

Start the Flask app.

Access the /leak endpoint multiple times via browser or curl.

Observe memory usage increasing using a system monitor or command-line tools.

Optionally, repeat requests until the app slows down or crashes.

Root Cause

The /leak endpoint appends large objects to a global list for every request.

The list is never cleared, causing unbounded memory growth.

This eventually leads to application slowdown or system memory exhaustion.

Proposed Fix

Remove or limit the global memory allocation.

Add proper error handling for real exceptions (like invalid input or database timeouts).

Avoid keeping large objects in global variables.

Optionally, clear memory after each request or use bounded storage.

Preventive Measures

Monitor memory usage using tools like top, htop, or Prometheus/Grafana.

Avoid using debug mode in production.

Use automated tests and stress tests before deploying new features.

Limit global mutable state to prevent similar memory leaks.

Project Structure

app.py → Main Flask application.

requirements.txt → List of Python dependencies.

.gitignore → Files and folders excluded from Git.

README.md → Project description and instructions.

Important Notes

This project is for learning and simulation purposes only.

The /leak endpoint should never be used in a production environment.
