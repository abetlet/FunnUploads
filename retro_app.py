# retro_app.py
import os, time, threading, tempfile, shutil
import tkinter as tk
from tkinter import filedialog, messagebox
import cyber_buddy
import arcade_room
import winsound

class OmniPackApp:
    def __init__(self, root):
        self.root = root
        self.root.title("TaskBlaster Suite v1.0")
        self.root.geometry("550x450")
        self.root.configure(bg="#008080")
        self.is_playing = False
        self.track = "No File Loaded"
        
        self.status = tk.Label(root, text=" System Status: Ready", bd=1, relief="sunken", anchor="w", bg="#c0c0c0", font=("MS Sans Serif", 8))
        self.status.pack(side="bottom", fill="x")
        
        self.f_menu = tk.Frame(root, relief="raised", bd=3, bg="#c0c0c0")
        self.f_tp = tk.Frame(root, relief="raised", bd=3, bg="#c0c0c0")
        self.f_sw = tk.Frame(root, relief="raised", bd=3, bg="#c0c0c0")
        self.f_sc = tk.Frame(root, relief="raised", bd=3, bg="#c0c0c0")
        
        self.init_menu(); self.init_tp(); self.init_sw(); self.init_sc()
        self.go(self.f_menu)

    def go(self, f):
        for frame in [self.f_menu, self.f_tp, self.f_sw, self.f_sc]: frame.pack_forget()
        f.pack(expand=True, fill="both", padx=10, pady=10)

    def init_menu(self):
        tk.Label(self.f_menu, text="--- TASKBLASTER SUITE CONTROL PANEL ---", font=("MS Sans Serif", 11, "bold"), bg="#c0c0c0").pack(pady=15)
        g = tk.Frame(self.f_menu, bg="#c0c0c0"); g.pack(pady=10)
        
        tk.Button(g, text="📝 TextPad 98", width=16, height=2, bd=3, font=("MS Sans Serif", 9, "bold"), command=lambda: self.go(self.f_tp)).grid(row=0, column=0, padx=10, pady=10)
        tk.Button(g, text="📻 SonicWave", width=16, height=2, bd=3, font=("MS Sans Serif", 9, "bold"), command=lambda: self.go(self.f_sw)).grid(row=0, column=1, padx=10, pady=10)
        tk.Button(g, text="👾 CyberBuddy", width=16, height=2, bd=3, font=("MS Sans Serif", 9, "bold"), command=cyber_buddy.launch_buddy_window).grid(row=1, column=0, padx=10, pady=10)
        tk.Button(g, text="🚧 SysClean", width=16, height=2, bd=3, font=("MS Sans Serif", 9, "bold"), command=lambda: self.go(self.f_sc)).grid(row=1, column=1, padx=10, pady=10)
        tk.Button(g, text="🕹️ Arcade Room", width=16, height=2, bd=3, font=("MS Sans Serif", 9, "bold"), command=arcade_room.launch_arcade).grid(row=2, column=0, columnspan=2, pady=10)
        
        tk.Button(self.f_menu, text="Exit", width=12, bd=3, command=self.root.quit).pack(side="bottom", pady=15)

    def init_tp(self):
        tk.Label(self.f_tp, text="TextPad 98 - File Editor", font=("MS Sans Serif", 9, "bold"), bg="#c0c0c0").pack(anchor="w", padx=10, pady=5)
        bar = tk.Frame(self.f_tp, bg="#c0c0c0"); bar.pack(fill="x", padx=10)
        tk.Button(bar, text="Import...", command=self.tp_load).pack(side="left", padx=2)
        tk.Button(bar, text="Save As...", command=self.tp_save).pack(side="left", padx=2)
        self.tp_box = tk.Text(self.f_tp, font=("Courier", 10), bg="#ffffff", relief="sunken", bd=2, height=12)
        self.tp_box.pack(fill="both", expand=True, padx=10, pady=5)
        tk.Button(self.f_tp, text="< Menu", command=lambda: self.go(self.f_menu)).pack(side="bottom", anchor="e", padx=10, pady=5)

    def tp_load(self):
        p = filedialog.askopenfilename(filetypes=[("Texts", "*.btxt"), ("All", "*.*")])
        if p:
            with open(p, "r", encoding="utf-8") as f:
                self.tp_box.delete("1.0", tk.END); self.tp_box.insert("1.0", f.read())

    def tp_save(self):
        p = filedialog.asksaveasfilename(defaultextension=".btxt")
        if p:
            with open(p, "w", encoding="utf-8") as f: f.write(self.tp_box.get("1.0", tk.END))
            messagebox.showinfo("Success", "File saved.")

    def init_sw(self):
        tk.Label(self.f_sw, text="SonicWave Audio Deck", font=("MS Sans Serif", 9, "bold"), bg="#c0c0c0").pack(pady=5)
        self.sw_lbl = tk.Label(self.f_sw, text="[ TRACK STOPPED ]\nNo File Loaded", font=("Courier", 11, "bold"), bg="#000000", fg="#00ff00", relief="sunken", bd=3, width=38, height=4)
        self.sw_lbl.pack(pady=10)
        ctrl = tk.Frame(self.f_sw, bg="#c0c0c0"); ctrl.pack()
        tk.Button(ctrl, text="▶ PLAY", command=self.sw_play).pack(side="left", padx=4)
        tk.Button(ctrl, text="■ STOP", command=self.sw_stop).pack(side="left", padx=4)
        tk.Button(self.f_sw, text="Import Track...", command=self.sw_load).pack(pady=5)
        tk.Button(self.f_sw, text="< Menu", command=lambda: [self.sw_stop(), self.go(self.f_menu)]).pack(side="bottom", anchor="e", padx=10, pady=5)

    def sw_load(self):
        p = filedialog.askopenfilename(filetypes=[("Audio", "*.mp3 *.wav *.txt"), ("All", "*.*")])
        if p: self.track = os.path.basename(p); self.sw_lbl.config(text=f"[ READY ]\n{self.track}")

    def sw_play(self):
        if not self.is_playing and self.track != "No File Loaded":
            self.is_playing = True
            threading.Thread(target=self.audio_synth_worker, daemon=True).start()
            self.anim(0)

    def sw_stop(self):
        self.is_playing = False; self.sw_lbl.config(text=f"[ TRACK STOPPED ]\n{self.track}")

    def audio_synth_worker(self):
        # Added a 4-note classic chiptune scale loop
        pitches = [261, 329, 392, 523]
        idx = 0
        while self.is_playing:
            try:
                winsound.Beep(pitches[idx % len(pitches)], 180)
                idx += 1
                time.sleep(0.05)
            except:
                break

    def anim(self, s):
        if not self.is_playing: return
        bars = ["█▄ ▄█ █▄ ▄█", "▄█ █▄ ▄█ █▄", "██ ██ ██ ██"]
        self.sw_lbl.config(text=f"[ PLAYING ]\n{bars[s % 3]}\n{self.track}")
        self.root.after(250, lambda: self.anim(s + 1))

    def init_sc(self):
        tk.Label(self.f_sc, text="SysClean System Purge", font=("MS Sans Serif", 9, "bold"), bg="#c0c0c0").pack(pady=5)
        self.sc_lbl = tk.Label(self.f_sc, text="Ready to clean redundant target records.", bg="#c0c0c0")
        self.sc_lbl.pack(pady=10)
        self.pb = tk.Frame(self.f_sc, relief="sunken", bd=2, bg="#808080", height=18, width=260)
        self.pb.pack(pady=5); self.pb.pack_propagate(False)
        self.bar = tk.Frame(self.pb, bg="#000080", width=0); self.bar.pack(side="left", fill="y")
        self.btn = tk.Button(self.f_sc, text="Run Optimization", command=self.sc_run, font=("MS Sans Serif", 9, "bold"))
        self.btn.pack(pady=5)
        tk.Button(self.f_sc, text="< Menu", command=lambda: self.go(self.f_menu)).pack(side="bottom", anchor="e", padx=10, pady=5)

    def sc_run(self):
        self.btn.config(state="disabled")
        threading.Thread(target=self.sc_work, daemon=True).start()

    def sc_work(self):
        t = tempfile.gettempdir()
        try: items = os.listdir(t)
        except: items = []
        freed = 0
        for i in range(1, 11):
            time.sleep(0.08)
            chunk = items[(i-1)*len(items)//10 : i*len(items)//10] if items else []
            for item in chunk:
                try:
                    p = os.path.join(t, item)
                    if os.path.isfile(p): freed += os.path.getsize(p); os.unlink(p)
                except: pass
            w = int((i / 10) * 260)
            self.root.after(0, lambda width=w, pct=i*10: [self.bar.config(width=width), self.sc_lbl.config(text=f"Purging cache files... {pct}%")])
        mb = round(freed / (1024*1024), 2)
        self.root.after(0, lambda: [messagebox.showinfo("Wizard Complete", f"Successfully cleared {mb} MB of disk space!"), self.btn.config(state="normal"), self.bar.config(width=0), self.sc_lbl.config(text="Ready to clean redundant target records.")])

if __name__ == "__main__":
    app_root = tk.Tk()
    app = OmniPackApp(app_root)
    app_root.mainloop()
