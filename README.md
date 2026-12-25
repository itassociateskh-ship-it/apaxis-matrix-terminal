# APAXIS HOSPITALS — Matrix Green Terminal Animation

A small Python terminal animation with a Matrix-style green rain intro and an APAXIS HOSPITALS ASCII logo.

## Requirements
- Python 3.8 or newer
- Internet connection for the one-line GitHub launch command
- No third-party Python packages

## Test locally

```bash
python apaxis.py
```

On Windows, if `python` is not recognized, try:

```powershell
py apaxis.py
```

Press `Ctrl+C` to stop the animation.

## Publish on GitHub (free)

1. Sign in to https://github.com/
2. Create a **public** repository named `apaxis-matrix-terminal`.
3. Upload `apaxis.py` and `README.md` to the repository root.
4. Commit the files to the `main` branch.
5. Replace `YOUR-USERNAME` below with your GitHub username.

## Run from any computer with curl + Python

### Windows CMD / PowerShell

```powershell
curl.exe -fsSL https://raw.githubusercontent.com/YOUR-USERNAME/apaxis-matrix-terminal/main/apaxis.py | python -
```

### Linux / macOS

```bash
curl -fsSL https://raw.githubusercontent.com/YOUR-USERNAME/apaxis-matrix-terminal/main/apaxis.py | python3 -
```

This downloads the Python script from GitHub and runs it locally. Python is required on the computer running the command. The repository must be public for this simple no-authentication command.

## Important hosting note

GitHub Pages serves static files; it does not run a persistent Python process or stream timed terminal frames. This project uses GitHub's free raw-file hosting for the script, while Python creates the animation in the user's terminal.

## Customize
Edit the `LOGO` list in `apaxis.py` to change the ASCII logo. Edit `matrix_rain(5)` to change the rain duration (in seconds).
