# Import necessary modules
import argparse  # Used for handling command-line arguments
import re        # Used for regular expressions to parse log entries
import sqlite3   # Used for interacting with the SQLite database


def get_db_connection():
    """
    Establishes a connection to the SQLite database and returns the connection and cursor objects.
    This function makes the code more modular by separating database logic.
    """
    conn = sqlite3.connect('logs.db')
    c = conn.cursor()
    return conn, c


def load_logs(file_path):
    """
    Reads, parses, and loads log entries from a file into the database.
    """
    print(f"Loading logs from {file_path}...")
    try:
        with open(file_path, 'r') as file:
            logs = []

            # Regex pattern to match the log file's structure.
            regex_pattern = r'\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\] (\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}) (\w+) (.*)'

            for line in file:
                match = re.search(regex_pattern, line)
                if match:
                    log_entry = {
                        'timestamp': match.group(1),
                        'ip': match.group(2),
                        'event_type': match.group(3),
                        'message': match.group(4)
                    }
                    logs.append(log_entry)

        print(f"Successfully parsed {len(logs)} log entries.")

    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
        return

    # Connect to the database using the modular function.
    conn, c = get_db_connection()

    # Create the 'logs' table if it doesn't already exist.
    c.execute("""CREATE TABLE IF NOT EXISTS logs(
                timestamp TEXT,
                ip TEXT,
                event_type TEXT,
                message TEXT
                )""")

    # Insert all the parsed log entries into the database.
    c.executemany("INSERT INTO logs VALUES (?, ?, ?, ?)",
                  [(log['timestamp'], log['ip'], log['event_type'], log['message']) for log in logs])

    # Commit the changes and close the connection.
    conn.commit()
    conn.close()
    print("Log entries have been successfully loaded and saved to 'logs.db'.")


def check_for_suspicious_activity():
    """
    Checks the database for suspicious activity and prints a report.
    """
    print("Checking for suspicious activity...")

    # Connect to the database using the modular function.
    conn, c = get_db_connection()

    # SQL query to find IP addresses with more than 3 failed login attempts.
    c.execute("SELECT ip, COUNT(*) FROM logs WHERE event_type = 'FAILED_LOGIN' GROUP BY ip HAVING COUNT(*) > 3")
    suspicious_ips = c.fetchall()

    # Close the connection after fetching the results.
    conn.close()

    if suspicious_ips:
        print("\n--- SUSPICIOUS ACTIVITY REPORT ---")
        print("-------------------------------------")

        # Loop through the list of suspicious IPs and print a formatted alert for each.
        for ip, count in suspicious_ips:
            report_block = f"""| IP Address: {ip:<20}
| Failed Login Attempts: {count:<10}
-------------------------------------"""
            print(report_block)

        # Print a final summary of the report.
        print(f"\nTotal suspicious IPs found: {len(suspicious_ips)}")
    else:
        print("\nNo suspicious activity found.")


def main():
    """
    Main function to handle command-line arguments and run the program's logic.
    """
    # Create an ArgumentParser object.
    parser = argparse.ArgumentParser(
        description="A tool to analyze security logs for suspicious activity.")

    # Define the '--load' argument with a file path as its value.
    parser.add_argument(
        '-l', '--load', metavar='FILE', help='Loads the logs from the specified file into the database.')

    # Define the '--check' argument as a simple flag.
    parser.add_argument('-c', '--check', action='store_true', help='Checks the logs for suspicious activity.')

    # Parse the command-line arguments.
    args = parser.parse_args()

    # Conditional logic to call the appropriate functions based on user input.
    if args.load:
        load_logs(args.load)
    elif args.check:
        check_for_suspicious_activity()
    else:
        parser.print_help()


# Standard boilerplate to run the main function.
if __name__ == "__main__":
    main()
