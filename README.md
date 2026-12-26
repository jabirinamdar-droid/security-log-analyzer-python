# Security Log Analyzer (`security-log-analyzer-python`)

A Python-based SOC log triage script that parses system/security logs, categorizes event severity (`INFO`, `WARNING`, `ERROR`), and raises immediate alerts for anomalous entries.

---

## Problem Statement
High-volume system and application logs contain a mix of routine informational noise and critical security or failure events. Manually skimming logs slows down L1 SOC incident triage and risks missing critical error patterns.

## Solution
This project automates log categorization and anomaly alerting:
- Reads target log files (`sample_log.txt`) and classifies every entry by severity (`INFO`, `WARNING`, `ERROR`).
- Immediately surfaces `ALERT: <log_line>` notices for critical `ERROR` events during scan execution.
- Outputs a concise **`===== LOG ANALYSIS REPORT =====`** summarizing event counts for fast L1 analyst review.

---

## MITRE ATT&CK Alignment
| Focus Area | Related MITRE ATT&CK Concepts | How This Tool Supports SOC Triage |
| :--- | :--- | :--- |
| **Log Anomaly Monitoring** | **T1110** (Brute Force) / **T1078** (Valid Accounts) / **T1499** (Endpoint DoS error spikes) | Aggregates warning/error spikes and highlights actionable error entries for faster L1 escalation. |

---

## Project Structure & Tech Stack
- **Language:** Python 3 (`Log_Analyzer_Project/main.py`)
- **Sample Data:** `Log_Analyzer_Project/sample_log.txt`
- **Note:** Update the input path in `main.py` to match your local `sample_log.txt` path before running.

---

## Screenshots

### Log Analysis Report & Error Alert Detection
![Log Analysis Report](Log_Analyzer_Project/Screenshots/SS4_Log_Analysis_Report.png)
![Error Alert Detection](Log_Analyzer_Project/Screenshots/SS5_Error_Alert_Detection.png)

### Final Output & Project Structure
![Final Output](Log_Analyzer_Project/Screenshots/SS5_Final_Output.png)
![Project Structure](Log_Analyzer_Project/Screenshots/SS1_Project_Structure.png)

---

## Author
**Jabir Nasir Inamdar**  
T.Y. B.Sc. Cyber & Digital Science | MAEER's MIT ACSC, Pune  
[LinkedIn](https://linkedin.com/in/jabir-inamdar-40239a281) | [GitHub](https://github.com/jabirinamdar-droid)
