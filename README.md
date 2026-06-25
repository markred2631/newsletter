# Local email testing

This project uses Mailpit as a local SMTP server and inbox viewer for testing email delivery and HTML rendering.

## 1. Start Mailpit

If you installed Mailpit with Homebrew, run:

```bash
mailpit
```

Mailpit will start:
- SMTP server on `127.0.0.1:1025`
- Web UI on `http://127.0.0.1:8025`

Open the inbox UI in your browser:

```text
http://127.0.0.1:8025
```

## 2. Install Python dependencies

The newsletter data model uses Pydantic for validation and serialization.

```bash
python3 -m pip install -r requirements.txt
```

## 3. Run the Python email script

This repository contains `main.py`, which sends a test HTML email to the local Mailpit SMTP server.

Run:

```bash
python3 main.py
```

If everything works, you should see:

```text
Email sent successfully.
```

## 4. View the email

After running the script, open Mailpit in your browser:

```text
http://127.0.0.1:8025
```

You should see the test message there.

## Notes

`main.py` is configured to use:
- SMTP host: `127.0.0.1`
- SMTP port: `1025`

No username, password, TLS, or SSL is required for local Mailpit testing.

## Optional: run Mailpit in background

Start Mailpit as a background service:

```bash
brew services start mailpit
```

Stop it later with:

```bash
brew services stop mailpit
```
