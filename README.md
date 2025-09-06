# Email Domain Counter 📧

This project reads a mailbox file (e.g., [`mbox.txt`](./mbox.txt)) and counts the number of email messages per organization (domain).  
The results are stored in a SQLite database (`emaildb.sqlite`) and the top 10 organizations are displayed.

## How It Works
1. Reads each line in the mailbox file.
2. Extracts the email domain (organization) from lines starting with `"From: "`.
3. Stores counts in a SQLite database.
4. Displays the top 10 organizations.

## Example Usage
```bash
python emaildb.py
```
## Example Output
```bash
iupui.edu 536
umich.edu 491
indiana.edu 178
caret.cam.ac.uk 157
uct.ac.za 132
...
```
## Requirements
1. Python 3.x
2. SQLite3 (comes pre-installed with Python, no extra installation needed)

## Notes
- A sample mailbox file [`mbox.txt`](./mbox.txt) is included in this repository for quick testing.  
- More sample mailbox files can be downloaded from [py4e.com/code3](https://www.py4e.com/code3/mbox.txt) or from open-source mail archives such as [Apache Mail Archives](https://mail-archives.apache.org/).  
- You can also create your own mailbox file:
  1. Open any text editor.  
  2. Paste a few lines that start with `From: ` followed by an email address, eg:  
     ```
     From: alice@example.com
     From: bob@umich.edu
     From: carol@iupui.edu
     ```
  3. Save the file as `mbox.txt` (or any filename you prefer).  
  4. Run the program and enter this filename when prompted.  
- Using Your Own Emails
You can also export your own mailbox in `.mbox` format and use it with this program:
    - **Gmail** → Export via [Google Takeout](https://takeout.google.com/).  
    - **Apple Mail** → Right-click a mailbox → *Export Mailbox*.  
    - **Thunderbird** → Use ImportExportTools NG add-on to export as `.mbox`.  
    - **Other clients** → Many provide `.mbox` export or allow conversion.

    Be careful: your mailbox may contain private data. For learning or testing, we recommend using the included [`mbox.txt`](./mbox.txt) or sample files from [py4e.com/code3](https://www.py4e.com/code3/mbox.txt).