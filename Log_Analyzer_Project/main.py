info_count = 0
warning_count = 0
error_count = 0

print("===== SECURITY LOG ANALYZER =====\n")

with open(r"C:\Users\ADMIN\OneDrive\Attachments\Desktop\Log_Analyzer_Project\sample_log.txt", "r") as file:

    for line in file:

        if "INFO" in line:
            info_count += 1

        elif "WARNING" in line:
            warning_count += 1

        elif "ERROR" in line:
            error_count += 1
            print("ALERT:", line.strip())

print("\n===== LOG ANALYSIS REPORT =====")
print("INFO Logs:", info_count)
print("WARNING Logs:", warning_count)
print("ERROR Logs:", error_count)