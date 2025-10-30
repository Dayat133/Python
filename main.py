import os
import time
import random
import sys
import qrcode
from datetime import datetime

# ─────────────────────────────
#  YATZX MULTITOOLS TERMINAL
# ─────────────────────────────
def loading_animation(text="Starting Tools"):
    for i in range(3):
        sys.stdout.write(f"\r{text}{'.' * (i + 1)} ")
        sys.stdout.flush()
        time.sleep(0.4)
    print("\n")

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def header():
    print("─" * 40)
    print(" 🔥  YATZX MULTITOOLS TERMINAL 🔥 ")
    print("─" * 40)

# ─────────────────────────────
#  TOOLS FUNCTIONS
# ─────────────────────────────
def show_time():
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"⏰ Current Time: {now}")

def random_quote():
    quotes = [
        "Stay hungry, stay foolish.",
        "Code is like humor. When you have to explain it, it’s bad.",
        "Talk is cheap. Show me the code.",
        "Dream big. Code bigger.",
        "Keep learning, keep growing."
    ]
    print(f"💬 Quote: {random.choice(quotes)}")

def generate_qr():
    text = input("Enter text or link to generate QR: ")
    qr = qrcode.make(text)
    qr.save("qrcode.png")
    print("✅ QR Code saved as 'qrcode.png'")

def rename_files():
    folder = input("Enter folder path: ")
    prefix = input("Enter new file prefix: ")
    try:
        files = os.listdir(folder)
        for i, file in enumerate(files):
            ext = os.path.splitext(file)[1]
            new_name = f"{prefix}_{i+1}{ext}"
            os.rename(os.path.join(folder, file), os.path.join(folder, new_name))
        print("✅ Files renamed successfully.")
    except Exception as e:
        print(f"⚠️ Error: {e}")

def animate_text():
    text = input("Enter text to animate: ")
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.08)
    print()

# ─────────────────────────────
#  MENU SYSTEM
# ─────────────────────────────
def main_menu():
    while True:
        clear()
        header()
        print("1️⃣  Show Current Time")
        print("2️⃣  Random Quote")
        print("3️⃣  Generate QR Code")
        print("4️⃣  Rename Files in Folder")
        print("5️⃣  Animate Text")
        print("0️⃣  Exit")
        print("─" * 40)
        choice = input("Select option: ")

        if choice == "1":
            loading_animation("Loading Time")
            show_time()
        elif choice == "2":
            loading_animation("Loading Quote")
            random_quote()
        elif choice == "3":
            loading_animation("Generating QR")
            generate_qr()
        elif choice == "4":
            loading_animation("Preparing Rename")
            rename_files()
        elif choice == "5":
            animate_text()
        elif choice == "0":
            print("👋 Goodbye!")
            time.sleep(1)
            break
        else:
            print("⚠️ Invalid choice!")

        input("\nPress Enter to continue...")

# ─────────────────────────────
#  RUN PROGRAM
# ─────────────────────────────
if __name__ == "__main__":
    main_menu()
