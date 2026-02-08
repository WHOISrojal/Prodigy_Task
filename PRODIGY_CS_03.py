from datetime import datetime
from getpass import getpass

LOG_FILE = "keystrokes_app_only.log"

def log_line(line: str) -> None:
    ts = datetime.now().isoformat(timespec="seconds")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{ts}] {line}\n")

def main():
    print("=== In-app Keystroke Logger (Permission-based) ===")
    print("This only logs what you type into THIS program (not system-wide).")
    print("Type /quit to exit.\n")

    while True:
        # Using input() logs visible text; use getpass() if you want hidden input for demos.
        typed = input("Type here: ")
        if typed.strip() == "/quit":
            log_line("User exited.")
            print("Goodbye.")
            break

        log_line(f"Typed: {typed}")

if __name__ == "__main__":
    main()
