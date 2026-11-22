# FRC Scouting DB

A simple scouting tool for FRC matches. It stores match data in a PostgreSQL database.

## Setup

```
docker compose up -d              # starts a local Postgres server
pip install -r requirements.txt
python scout.py
```

To use a different Postgres server, set the `DATABASE_URL` environment variable.

## Features

- Add a match (team, auto/teleop points, endgame, notes)
- Show all matches
- Look up one team's matches and totals
- Rank teams by average points
