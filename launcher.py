import subprocess
import webbrowser
import time
import os
import sys
import threading

# Get project root directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def start_backend():
    """
    Start the FastAPI backend using Python bundled inside the EXE.
    """
    try:
        subprocess.Popen(
            ["python", "backend/main.py"],
            cwd=BASE_DIR,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
    except Exception as e:
        print("Backend error:", e)


def start_frontend():
    """
    Start Streamlit frontend.
    """
    try:
        subprocess.Popen(
            ["python", "-m", "streamlit", "run", "streamlit_app/app.py", 
             "--server.port", "3000", "--server.headless", "false"],
            cwd=BASE_DIR,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
    except Exception as e:
        print("Frontend error:", e)


def main():
    print("\n=====================================")
    print("     Starting Mwalimu AI System…     ")
    print("=====================================\n")

    # Start backend in background
    backend_thread = threading.Thread(target=start_backend)
    backend_thread.daemon = True
    backend_thread.start()

    print("Launching Backend (FastAPI)…")
    time.sleep(3)

    # Start frontend in background
    frontend_thread = threading.Thread(target=start_frontend)
    frontend_thread.daemon = True
    frontend_thread.start()

    print("Launching Frontend (Streamlit)…")
    time.sleep(5)

    # Open browser
    try:
        webbrowser.open("http://localhost:3000")
    except:
        pass

    print("\n=====================================")
    print(" MwalimuAI Started Successfully!")
    print(" Backend:   http://localhost:8000")
    print(" Frontend:  http://localhost:3000")
    print("=====================================\n")

    # Prevent EXE from closing
    while True:
        time.sleep(1)


if __name__ == "__main__":
    # Ensure stdin doesn't crash EXE
    try:
        sys.stdin = open(os.devnull)
    except:
        pass

    main()
