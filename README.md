# Multi-User Telegram Broadcast Bot

**Credits:** @knightwarriorfam  
**Owner:** @charliespringfam  

## Description

A fully modular multi-user Telegram broadcast bot. Each authorized user logs in with their own number + OTP + password. Broadcasts go only to GCs/channels added by the user. Inspired by Autofilter, Forward, and Music bot repos.

## Features

- Multi-user authentication with OTP & 2FA
- Only authorized users can broadcast
- Broadcast text, media, video, links, commands, forwarded messages
- Broadcasts only to admin-added GCs/channels
- Start/stop per-user broadcasts
- Owner panel: `/auth`, `/deauth`, `/broadcasts`, `/stopall`
- Inline buttons UI for authorized/unauthorized users
- Logging every broadcast (user, GC, timestamp)
- Anti-flood & interval enforcement
- Fully modular and production-ready

## Commands

### User Commands
- `/start` – Show welcome and buttons
- `/addgcs <gc_id>` – Add a GC/channel for broadcast
- `/listgcs` – List added GCs
- `/removegc <gc_id>` – Remove a GC
- `/broadcast <interval_seconds> <message/media>` – Start broadcast
- `/stop` – Stop user’s broadcast

### Owner Commands
- `/auth <user_id>` – Authorize user
- `/deauth <user_id>` – Remove user authorization
- `/stopall` – Stop all broadcasts
- `/broadcasts` – View active broadcasts

## Setup

1. Clone repo
2. Install dependencies:

```bash
pip install -r requirements.txt