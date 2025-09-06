import sqlite3

# Create/Connect to database
conn = sqlite3.connect("emaildb.sqlite")
cur = conn.cursor()

# Drop the table if it already exists
cur.execute("DROP TABLE IF EXISTS Counts")

# Create the table
cur.execute(
    """
    CREATE TABLE Counts (org TEXT, count INTEGER)
    """
)

# Ask for filename
fname = input("Enter file name: ").strip()

# Validate filename
if len(fname) < 1:
    print("Error: No file name provided.")
    quit()

try:
    fh = open(fname)
except FileNotFoundError:
    print(f"Error: File '{fname}' not found.")
    quit()

# Process each line in the file
for line in fh:
    if not line.startswith("From: "):
        continue
    pieces = line.split()
    email = pieces[1]
    org = email.split("@")[1]

    cur.execute("SELECT count FROM Counts WHERE org = ? ", (org,))
    row = cur.fetchone()

    if row is None:
        cur.execute("INSERT INTO Counts (org, count) VALUES (?, 1)", (org,))
    else:
        cur.execute("UPDATE Counts SET count = count + 1 WHERE org = ?", (org,))
