# cyber_buddy.py
import tkinter as tk

def generate_cyber_response(text):
    t = text.lower()
    if "hello" in t or "hi" in t:
        return "Greetings! My processor cores are online and ready."
    if "help" in t or "code" in t:
        return "Your retro GUI layout structure looks highly optimal!"
    if "status" in t or "system" in t:
        return "All virtual circuits stable. Memory structures clean."
    if "game" in t or "play" in t:
        return "I would love to run a classic arcade matching game!"
    return f"Processed query: '{text}'"

def launch_buddy_window():
    win = tk.Toplevel()
    win.title("CyberBuddy v1.0")
    win.geometry("350x250")
    win.configure(bg="#c0c0c0")
    
    tk.Label(win, text="👾 CyberBuddy Companion Panel", font=("MS Sans Serif", 9, "bold"), bg="#c0c0c0").pack(pady=10)
    lbl = tk.Label(win, text="CyberBuddy: Ready!", font=("Courier", 10, "bold"), bg="#ffffff", relief="sunken", bd=2, width=35, height=5, wraplength=220)
    lbl.pack(pady=5)
    
    ent = tk.Entry(win, width=30, bd=2, relief="sunken")
    ent.pack(pady=5)
    
    def send():
        msg = ent.get()
        if msg.strip():
            ent.delete(0, tk.END)
            lbl.config(text=f"CyberBuddy: {generate_cyber_response(msg)}")
            
    tk.Button(win, text="Send [OK]", command=send, font=("MS Sans Serif", 8, "bold"), bd=2).pack(pady=5)
