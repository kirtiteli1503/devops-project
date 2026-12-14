# Project 3: Cron Automation

Runs the backup script from project 2 automatically every night, with no one typing anything.

## How it works
Cron is a Linux scheduler. A cron line has five time fields followed by a command:

minute  hour  day-of-month  month  day-of-week  command
0       2     *             *      *            (run at 2:00 AM every day)

The output is saved to a log file with `>> file 2>&1`, which is the only way to see what an unattended job did.

## How I tested it
1. Set the schedule to every minute (* * * * *)
2. Waited a few minutes and checked ~/cron-backups and ~/backup-cron.log
3. Saw one new backup file per minute, so the automation worked
4. Changed the schedule to nightly (0 2 * * *) and removed the test files

## Problems I solved
- Cron did not run in WSL until I started it: sudo service cron start
- Windows added hidden carriage-return characters to the script. Fixed with: sed -i 's/\r$//' backup.sh

## Limitation
Cron in WSL only runs while the laptop is on and WSL is open. On a real server (such as AWS EC2) it runs 24/7.

## What I learned
- Reading and writing cron schedules
- Running scripts unattended and checking their logs
- Debugging Windows vs Linux line-ending problems
