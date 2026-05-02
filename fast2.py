import tkinter as tk
from tkinter import ttk
import speedtest
import threading

# --- CONFIGURATION & THEMING ---
USER_NAME = "NYOH LEOANRD"  # Update this with your name
BG_PRIMARY = "#121212"        # Deep Black
BG_SECONDARY = "#1E1E1E"      # Off-Black
ACCENT = "#00ADB5"           # Cyan/Teal
TEXT_MAIN = "#EEEEEE"        # White-ish
FONT_HEADER = ("Inter", 16, "bold")
FONT_DATA = ("JetBrains Mono", 12)

class SpeedTestApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Network Diagnostics Protocol")
        self.root.geometry("450x550")
        self.root.configure(bg=BG_PRIMARY)
        
        self.setup_ui()

    def setup_ui(self):
        # Header / Name Label
        header_frame = tk.Frame(self.root, bg=BG_SECONDARY, pady=20)
        header_frame.pack(fill="x")
        
        tk.Label(header_frame, text=f"OPERATOR: {USER_NAME.upper()}", 
                 bg=BG_SECONDARY, fg=ACCENT, font=("JetBrains Mono", 10)).pack()
        tk.Label(header_frame, text="NETWORK THROUGHPUT ANALYSIS", 
                 bg=BG_SECONDARY, fg=TEXT_MAIN, font=FONT_HEADER).pack()

        # Results Container
        self.results_frame = tk.Frame(self.root, bg=BG_PRIMARY, pady=30)
        self.results_frame.pack()

        self.down_label = self.create_data_row("DOWNLOAD", "0.00 Mbps")
        self.up_label = self.create_data_row("UPLOAD", "0.00 Mbps")
        self.ping_label = self.create_data_row("LATENCY", "0.00 ms")

        # Status & Progress
        self.status_var = tk.StringVar(value="System Ready")
        self.status_label = tk.Label(self.root, textvariable=self.status_var, 
                                     bg=BG_PRIMARY, fg=ACCENT, font=("Inter", 9))
        self.status_label.pack(pady=10)

        # Action Button
        self.run_btn = tk.Button(self.root, text="INITIALIZE TEST", 
                                 command=self.start_test_thread,
                                 bg=ACCENT, fg=BG_PRIMARY, font=("Inter", 12, "bold"),
                                 activebackground=TEXT_MAIN, relief="flat",
                                 padx=20, pady=10, cursor="hand2")
        self.run_btn.pack(pady=20)

    def create_data_row(self, label_text, value_text):
        frame = tk.Frame(self.results_frame, bg=BG_PRIMARY, pady=10)
        frame.pack(fill="x")
        
        tk.Label(frame, text=label_text, bg=BG_PRIMARY, fg="#888888", 
                 font=("Inter", 10, "bold")).pack()
        val_label = tk.Label(frame, text=value_text, bg=BG_PRIMARY, 
                             fg=TEXT_MAIN, font=("JetBrains Mono", 24))
        val_label.pack()
        return val_label

    def start_test_thread(self):
        """Spawns a background thread to prevent UI freezing."""
        self.run_btn.config(state="disabled", text="TESTING...")
        self.status_var.set("Establishing Server Connection...")
        thread = threading.Thread(target=self.run_speed_test, daemon=True)
        thread.start()

    def run_speed_test(self):
        try:
            st = speedtest.Speedtest()
            st.get_best_server()
            
            self.status_var.set("Measuring Inbound Throughput...")
            d_speed = st.download() / 1_000_000
            self.down_label.config(text=f"{d_speed:.2f} Mbps")
            
            self.status_var.set("Measuring Outbound Throughput...")
            u_speed = st.upload() / 1_000_000
            self.up_label.config(text=f"{u_speed:.2f} Mbps")
            
            results = st.results.dict()
            self.ping_label.config(text=f"{results['ping']:.2f} ms")
            
            self.status_var.set("Test Sequence Complete")
        except Exception as e:
            self.status_var.set(f"Fault Detected: {str(e)[:30]}...")
        finally:
            self.run_btn.config(state="normal", text="RE-RUN TEST")

if __name__ == "__main__":
    root = tk.Tk()
    app = SpeedTestApp(root)
    root.mainloop()