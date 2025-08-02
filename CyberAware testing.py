import tkinter as tk
from tkinter import messagebox
import random
import time
import threading

# Define the list of cybersecurity attacks
cyber_attacks = [
    {
        "name": "Phishing Email Detected",
        "description": "A suspicious email has arrived with an unknown link.",
        "options": [("Click the link", "bad"), ("Report to IT", "good"), ("Ignore it", "neutral")],
        # one option is optimal, one does minimal to no damage and one does extensive damage, if not destroying the computer's files or systems
        "attack_type": "phishing"
    },
    {
        "name": "Ransomware Attack",
        "description": "Your files are being encrypted by ransomware.",
        "options": [("Pay the ransom", "neutral"), ("Shut down computer", "good"), ("Wait and see", "bad")],
        "attack_type": "ransomware"
    },
    {
        "name": "Fake Software Update",
        "description": "A pop-up offers a free performance boost update.",
        "options": [("Install the update", "bad"), ("Check the official website", "good"), ("Ignore the pop-up", "neutral")],
        "attack_type": "fake_update"
    },
    {
        "name": "Public Wi-Fi Interception",
        "description": "You are about to log into a bank account on public Wi-Fi.",
        "options": [("Use a VPN", "good"), ("Log in anyway", "bad"), ("Use mobile hotspot", "neutral")],
        "attack_type": "wifi"
    },
    {
        "name": "Infected USB Inserted",
        "description": "An unknown USB device has been plugged in.",
        "options": [("Open files immediately", "bad"), ("Run antivirus scan", "good"), ("Eject USB safely", "neutral")],
        "attack_type": "usb"
    },
    {
        "name": "Social Engineering Phone Call",
        "description": "Someone claiming to be IT support asks for your password.",
        "options": [("Give password", "bad"), ("Hang up and report", "good"), ("Say you’ll call back later", "neutral")],
        "attack_type": "social_call"
    },
    {
        "name": "Malicious Browser Extension",
        "description": "A browser extension requests access to all your data.",
        "options": [("Install it", "bad"), ("Review its permissions", "neutral"), ("Check developer source", "good")],
        "attack_type": "extension"
    },
    {
        "name": "Brute Force Login Attempt",
        "description": "Multiple failed login attempts detected.",
        "options": [("Enable MFA", "good"), ("Change password to something easy", "bad"), ("Ignore it", "neutral")],
        "attack_type": "brute_force"
    },
    {
        "name": "Credential Stuffing Detected",
        "description": "Hackers are using leaked passwords to log into accounts.",
        "options": [("Use same password on all sites", "bad"), ("Enable MFA", "good"), ("Logout from all devices", "neutral")],
        "attack_type": "credential_stuffing"
    },
    {
        "name": "Zero-Day Exploit Found",
        "description": "A major exploit in your software is announced.",
        "options": [("Wait for it to be patched", "bad"), ("Immediately update system", "good"), ("Disable network", "neutral")],
        "attack_type": "zero_day"
    },
    {
        "name": "Man-in-the-Middle Attack",
        "description": "Your encrypted traffic is being intercepted.",
        "options": [("Keep using the connection", "bad"), ("Verify certificates", "neutral"), ("Disconnect and use VPN", "good")],
        "attack_type": "mitm"
    },
    {
        "name": "Unsecured Cloud Storage",
        "description": "Sensitive files are publicly accessible online.",
        "options": [("Remove public link", "good"), ("Ignore it", "bad"), ("Rename the file", "neutral")],
        "attack_type": "cloud"
    },
    {
        "name": "DNS Spoofing Detected",
        "description": "You're being redirected to a fake version of a website.",
        "options": [("Clear DNS cache", "good"), ("Continue browsing", "bad"), ("Use another browser", "neutral")],
        "attack_type": "dns_spoofing"
    },
    {
        "name": "SQL Injection",
        "description": "Hackers try to inject malicious SQL through a form.",
        "options": [("Sanitize input", "good"), ("Ignore it", "bad"), ("Disable form", "neutral")],
        "attack_type": "sql"
    }
]

# Main class to control the cybersecurity game
class CyberGame:
    def __init__(self, root):
        # Set up the main window
        self.root = root
        self.root.title("Cybersecurity Defense Game")
        self.root.geometry("700x600")
        self.reset_game()

    def reset_game(self):
        # Reset score, timer, and UI
        self.attack_index = 0
        self.score = 0
        self.timer_seconds = 10
        self.timer_running = False
        self.start_time = None

        for widget in self.root.winfo_children():
            widget.destroy()

        # Simulated computer screen using a frame
        self.screen_frame = tk.Frame(self.root, bg="black", bd=5, relief="sunken")
        self.screen_frame.pack(padx=20, pady=20, fill="both", expand=True)

        # Score label
        self.score_label = tk.Label(self.screen_frame, text=f"Score: {self.score}", font=("Courier", 14, "bold"), bg="black", fg="white")
        self.score_label.pack(pady=5)

        # Timer label
        self.timer_label = tk.Label(self.screen_frame, text="Time Left: 10s", font=("Courier", 14, "bold"), bg="black", fg="red")
        self.timer_label.pack(pady=5)

        # Title of attack
        self.title_label = tk.Label(self.screen_frame, text="", font=("Courier", 18, "bold"), bg="black", fg="cyan")
        self.title_label.pack(pady=10)

        # Attack description
        self.description_label = tk.Label(self.screen_frame, text="", wraplength=600, font=("Courier", 12), bg="black", fg="white")
        self.description_label.pack(pady=10)

        # Canvas for animations
        self.animation_frame = tk.Canvas(self.screen_frame, width=400, height=180, bg="gray10", highlightthickness=0)
        self.animation_frame.pack(pady=15)

        # Buttons for player actions
        self.buttons = []
        for i in range(3):
            btn = tk.Button(self.screen_frame, text="", width=60, font=("Courier", 11), command=lambda i=i: self.choose_option(i))
            btn.pack(pady=5)
            self.buttons.append(btn)

        self.next_attack()

    def update_timer(self):
        # Run countdown timer
        while self.timer_running and self.timer_seconds > 0:
            time.sleep(1)
            self.timer_seconds -= 1
            self.timer_label.config(text=f"Time Left: {self.timer_seconds}s")

        # Handle when time runs out
        if self.timer_running and self.timer_seconds == 0:
            self.timer_running = False
            self.handle_timeout()

    def handle_timeout(self):
        # Disable options and show timeout feedback
        for btn in self.buttons:
            btn.config(state="disabled")
        self.animation_frame.delete("all")
        self.animation_frame.create_text(200, 90, text="⏰ TIME'S UP!", font=("Courier", 16), fill="orange")
        self.show_score_feedback("timeout", 0)
        time.sleep(1.5)
        self.attack_index += 1
        self.next_attack()

    def start_timer(self):
        # Start countdown in a new thread
        self.timer_seconds = 10
        self.timer_running = True
        self.timer_label.config(text="Time Left: 10s", fg="red")
        threading.Thread(target=self.update_timer, daemon=True).start()
        self.start_time = time.time()

    def next_attack(self):
        # End game if all attacks are used
        if self.attack_index >= len(cyber_attacks):
            self.show_restart_menu()
            return

        # Select and show next attack
        attack = random.choice(cyber_attacks)
        self.title_label.config(text=attack["name"])
        self.description_label.config(text=attack["description"])

        # Set up options;
        for i, (text, _) in enumerate(attack["options"]):
            self.buttons[i].config(text=text, state="normal")

        # Animate threat
        self.animation_frame.delete("all")
        self.animation_frame.create_text(200, 90, text="🛑 THREAT DETECTED 🛑", font=("Courier", 14), fill="yellow")

        threading.Thread(target=self.animate_attack, args=(attack["attack_type"],), daemon=True).start()
        self.current_attack = attack
        self.start_timer()

    def choose_option(self, index):
        # Stop the timer
        if not self.timer_running:
            return
        self.timer_running = False
        elapsed = time.time() - self.start_time
        attack = self.current_attack
        _, result = attack["options"][index]

        for btn in self.buttons:
            btn.config(state="disabled")

        # Handle wrong answer
        if result == "bad":
            threading.Thread(target=self.game_over_animation, daemon=True).start()
            return

        # Calculate score
        if result == "good":
            earned = max(0, 40 - int(elapsed) * 2)
        elif result == "neutral":
            earned = 15
        else:
            earned = 0

        self.score += earned
        self.score_label.config(text=f"Score: {self.score}")
        threading.Thread(target=self.animate_result, args=(result, earned), daemon=True).start()

    def animate_attack(self, attack_type):
        # Simulate attack animation
        self.animation_frame.delete("all")
        self.animation_frame.create_text(200, 90, text=f"⚠️ {attack_type.upper()} ⚠️", fill="cyan", font=("Courier", 14))
        time.sleep(1)
        self.animation_frame.delete("all")
        self.animation_frame.create_text(200, 90, text="🖥️", font=("Courier", 40), fill="white")

    def animate_result(self, result, points):
        # Show reaction to player's action
        colors = {"good": "green", "neutral": "orange"}
        for _ in range(2):
            self.animation_frame.config(bg=colors.get(result, "gray"))
            time.sleep(0.3)
            self.animation_frame.config(bg="gray10")
            time.sleep(0.3)
        self.show_score_feedback(result, points)
        time.sleep(1.5)
        self.attack_index += 1
        self.next_attack()

    def show_score_feedback(self, result, points):
        # Show how many points were earned
        self.animation_frame.delete("all")
        self.animation_frame.create_text(200, 90, text=f"{points} pts", font=("Courier", 18), fill="white")
        self.score_label.config(text=f"Score: {self.score}")

    def game_over_animation(self):
        # Show GAME OVER animation
        self.animation_frame.delete("all")
        self.animation_frame.config(bg="darkred")
        self.animation_frame.create_text(200, 90, text="💀 SYSTEM FAILURE 💀", font=("Courier", 16), fill="white")
        self.timer_label.config(text="GAME OVER", fg="white")
        time.sleep(2)
        self.animation_frame.delete("all")
        self.animation_frame.create_rectangle(0, 0, 400, 180, fill="red")
        self.animation_frame.create_text(200, 90, text="YOUR COMPUTER\nIS COOKED!", font=("Courier", 18, "bold"), fill="black")
        time.sleep(3)
        self.show_restart_menu()

    def show_restart_menu(self):
        # Restart or Exit options
        for widget in self.root.winfo_children():
            widget.destroy()

        screen = tk.Frame(self.root, bg="black")
        screen.pack(expand=True, fill="both")

        tk.Label(screen, text="Game Over", font=("Courier", 24, "bold"), fg="red", bg="black").pack(pady=20)
        tk.Label(screen, text=f"Final Score: {self.score}", font=("Courier", 18), fg="white", bg="black").pack(pady=10)

        tk.Button(screen, text="Play Again", font=("Courier", 14), command=self.reset_game).pack(pady=10)
        tk.Button(screen, text="Exit", font=("Courier", 14), command=self.root.quit).pack(pady=10)

# Run the game
root = tk.Tk()
game = CyberGame(root)
root.mainloop()
