# Security Log Analyzer Using Python

## Overview

This project is a simple Security Log Analyzer developed in Python. It reads log files, identifies different log levels, and generates alerts for error events.

## Features

- Log File Reading
- INFO Log Counting
- WARNING Log Counting
- ERROR Log Counting
- Alert Generation for Error Logs
- Security Log Analysis Report

## Technologies Used

- Python
- File Handling

## Project Structure

Security_Log_Analyzer

├── main.py

├── sample_log.txt

├── README.md

└── ScreenShots

## Sample Log File

2026-06-21 10:15:20 INFO User login successful

2026-06-21 10:16:45 ERROR Failed login attempt

2026-06-21 10:17:10 INFO User logout

2026-06-21 10:18:10 WARNING Suspicious activity detected

2026-06-21 10:20:50 ERROR Database connection failed

2026-06-21 10:22:30 INFO File uploaded

## Sample Output

===== SECURITY LOG ANALYZER =====

ALERT: 2026-06-21 10:16:45 ERROR Failed login attempt

ALERT: 2026-06-21 10:20:50 ERROR Database connection failed

===== LOG ANALYSIS REPORT =====

INFO Logs: 3

WARNING Logs: 1

ERROR Logs: 2

## Screenshots

- Project Structure
- Sample Log File
- Source Code
- Log Analysis Report
- Error Alert Detection
- Final Output

## Author

Jabir Inamdar

Cyber Security Student