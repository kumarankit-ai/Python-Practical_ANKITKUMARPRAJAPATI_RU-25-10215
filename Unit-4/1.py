# Ankit Kumar Prajapati
# ERP - RU-25-10215

from collections import Counter

# Create a sample server log file
log_data = [
    "INFO: Server started successfully",
    "WARNING: High memory usage detected",
    "ERROR: Database connection failed",
    "INFO: User logged in",
    "ERROR: File not found",
    "INFO: Request processed",
    "WARNING: Slow response time",
    "ERROR: Database connection failed"
]

with open("server.log", "w") as file:
    for line in log_data:
        file.write(line + "\n")

# Read the log file
with open("server.log", "r") as file:
    logs = file.readlines()

info_count = 0
warning_count = 0
error_count = 0
all_words = []

for line in logs:
    if "INFO" in line:
        info_count += 1
    elif "WARNING" in line:
        warning_count += 1
    elif "ERROR" in line:
        error_count += 1

    all_words.extend(line.split())

# Count frequent words
word_count = Counter(all_words)

print("--- Server Log Analysis ---")
print("Total Log Entries:", len(logs))
print("INFO Entries:", info_count)
print("WARNING Entries:", warning_count)
print("ERROR Entries:", error_count)

print("\nMost Common Words:")
for word, count in word_count.most_common(5):
    print(word, ":", count)

# Generate report
with open("report.txt", "w") as file:
    file.write("SERVER LOG ANALYSIS REPORT\n")
    file.write("--------------------------\n")
    file.write(f"Total Entries: {len(logs)}\n")
    file.write(f"INFO: {info_count}\n")
    file.write(f"WARNING: {warning_count}\n")
    file.write(f"ERROR: {error_count}\n")

# Append audit information
with open("audit.txt", "a") as file:
    file.write("Log analysis completed successfully.\n")

print("\nReport saved in report.txt")
print("Audit information saved in audit.txt")