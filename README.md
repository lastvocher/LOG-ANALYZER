# Simple Log Analyzer
#### Video Demo:  https://youtu.be/Kt4q_147ZnY?feature=shared
#### Description:

This is a Python-based command-line tool designed for use in a cybersecurity and IT environment. The tool reads and analyzes security log files, storing the data in a structured database to quickly identify potential threats, such as brute-force attacks. The purpose of this tool is to automate a crucial task for a Security Operations Center (SOC) analyst by providing a simple and efficient way to analyze log data.

Key Features
Log Ingestion: Reads and parses log entries from a plain text file with a consistent, predefined format.

Data Storage: Stores all parsed log data in a local SQLite database (logs.db) for efficient querying.

Suspicious Activity Detection: Analyzes the database for patterns indicative of a brute-force attack (repeated failed login attempts from a single IP address).

Command-Line Interface (CLI): Provides a clean, user-friendly interface using argparse to run the tool's functions.

Formatted Reports: Generates a clear, easy-to-read report of all detected suspicious activities.

How to Use
To use this tool, you must have Python 3 and the sqlite3 module installed.

1. Loading Logs
To load a log file into the database, use the --load argument followed by the name of the log file.

python log_analyzer.py --load security.log

This command will:

Create a new SQLite database file named logs.db (if one does not already exist).

Parse every line of security.log and insert the data as new records in the database.

2. Checking for Suspicious Activity
To check the logs for suspicious activity, use the --check argument.

python log_analyzer.py --check

This command will:

Query the logs.db database.

Identify IP addresses with more than a predefined number of failed login attempts.

Print a clean, formatted report of all suspicious IPs.

Project Structure
The project folder should contain the following files:

log_analyzer.py: The main Python script containing all the program's logic.

security.log: A sample log file that the tool will read and analyze.

logs.db: The SQLite database file, which is created automatically when the --load command is run.

README.md: This documentation file.

Challenges and Learning
The primary challenge in this project was creating a robust regular expression to accurately parse every line of the log file, especially when dealing with the various data types (timestamps, IPs, and messages).

Regular Expressions (re): The project required a deep dive into re to create a single pattern that could handle all log entries.

Database Integration (sqlite3): Learning to seamlessly integrate a Python script with an SQLite database was a key learning experience, particularly in correctly structuring SQL commands for data insertion and querying.

Argument Handling (argparse): Designing a clean and intuitive command-line interface was a new skill that proved to be a valuable part of the project.

This project was a great way to apply the fundamental concepts of CS50x to a practical and highly relevant cybersecurity problem.
