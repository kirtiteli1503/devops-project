# Project 2: Backup and Cleanup Script

Compresses a folder into a dated .tar.gz file and deletes backups older than N days.

## Usage
bash backup.sh <folder-to-back-up> <backup-folder> [days-to-keep]

## Try it
mkdir test-data
echo "hello" > test-data/file1.txt
bash backup.sh test-data my-backups 7

Run it a few times, then look inside the my-backups folder.

## Check what is inside a backup
tar -tzf my-backups/<backup-file>.tar.gz

## Windows
Run this in WSL or Git Bash, not in plain Command Prompt or PowerShell.

## What I learned
- A shell script is a list of terminal commands saved in a file
- tar compresses folders, and find locates files by age
- Good scripts check their inputs and give clear error messages
