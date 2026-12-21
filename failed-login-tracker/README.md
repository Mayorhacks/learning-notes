# Failed Login Tracker

A small Python program that reads a list of login attempts, counts the failed
logins for each user, and flags users who reach a limit.

## How to run

```
python3 failed_login_tracker.py
```

## Example output

```
Failed attempts:
ade: 3
chidi: 1
bola: 1
ALERT: ade has 3 or more failed attempts
```

## How it works

- `countFailures()` loops through the attempts and counts failures per user in a dictionary.
- `findSuspicious()` returns the users whose failures reach the limit.
- `displayReport()` prints the counts and an alert for each flagged user.

## What I practised

Functions with return values, dictionaries and `.get()`, looping over pairs,
building a list with `.append()`, and splitting a program into small functions.

## What I would improve

- Read the attempts from a log file instead of a hard-coded list
- Make the limit a command-line argument with `sys.argv`

## Note

The data is made up for practice.
