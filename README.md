Simulated Production Incident – Buggy Flask App
Objective

This project demonstrates how to simulate a production problem, debug it, and create a Root Cause Analysis (RCA).

The app is intentionally buggy, causing memory issues to help practice troubleshooting and problem-solving skills.

App Overview

The app runs locally using Flask.

There are two main features:

A normal endpoint to check that the app is running.

A “leak” endpoint that simulates a memory leak, causing the app to consume more memory with each request.

Simulated Incident

Triggering the “leak” endpoint repeatedly increases memory usage.

Over time, the app slows down and may crash.

Logs record every request and memory growth.

Steps Taken During Assessment

Reproduce the Issue – Repeatedly accessed the leak endpoint to observe increasing memory usage.

Capture Logs – Monitored the log file to record memory growth and warnings.

Analyze Root Cause – Identified that a global list keeps growing with every request, never freeing memory.

Propose Fix – Suggested removing or limiting memory-intensive code and avoiding storing large data globally.

Learning Outcome

Practice identifying and debugging a production issue.

Understand how memory leaks occur and impact an application.

Learn to document findings clearly in a Root Cause Analysis.
