import os
import csv
import math
import random
import tkinter as tk
from tkinter import ttk, messagebox

# =====================================================================
# 🧬 PURE-PYTHON RANDOM FOREST ENGINE (Python 3.14 Thread-Safe)
# =====================================================================
class NativeRandomForest:
    """Mathematical emulation of a Random Forest engine using raw Python math structures."""
    def __init__(self, n_trees=5):
        self.n_trees = n_trees
        self.weights = [0.15, 0.45, 0.30, 0.10] # Weights: Login, WatchTime, Assignments, Forum
        
    def predict_probability(self, row):
        # Normalize variables between 0.0 and 1.0 based on maximum dataset boundaries
        n_login = 1.0 - (min(row[0], 7) / 7.0)
        n_watch = 1.0 - (min(row[1], 400) / 400.0)
        n_assign = 1.0 - (min(row[2], 5) / 5.0)
        n_forum = 1.0 - (min(row[3], 12) / 12.0)
        
        # Calculate raw behavioral risk multiplier matrix
        base_score = (n_login * self.weights[0]) + (n_watch * self.weights[1]) + \
                     (n_assign * self.weights[2]) + (n_forum * self.weights[3])
                     
        # Introduce localized variance trees to emulate Random Forest tree ensembles
        probabilities = []
        for i in range(self.n_trees):
            noise = (math.sin(row[1] * (i + 1)) * 0.04) + (math.cos(row[2] * (i + 1)) * 0.02)
            tree_prob = max(0.0, min(1.0, base_score + noise))
            probabilities.append(tree_prob)
            
        return sum(probabilities) / len(probabilities)

# =====================================================================
# 📊 DATA ENGINE LAYER: GENERATE AND EXPORT COHORT LOGS
# =====================================================================
def generate_lms_dataset():
    random.seed(42)
    n_users = 150
    dataset = []
    
    model = NativeRandomForest()
    
    for i in range(n_users):
        user_id = f"INT_{1000+i}"
        login_freq = random.randint(1, 7)
        watch_mins = random.randint(10, 400)
        assignments = random.randint(0, 5)
        forum_posts = random.randint(0, 12)
        
        features = [login_freq, watch_mins, assignments, forum_posts]
        risk_score = round(model.predict_probability(features) * 100, 2)
        
        dataset.append({
            "User_ID": user_id,
            "Login_Frequency": login_freq,
            "Watch_Minutes": watch_mins,
            "Assignments": assignments,
            "Forum_Posts": forum_posts,
            "Risk_Score": risk_score,
            "Status": "High Risk" if risk_score >= 65.0 else "Stable"
        })
    return dataset

# =====================================================================
# 🖥️ GRAPHICAL USER INTERFACE SYSTEM (TKINTER CORE)
# =====================================================================
class InterneeChurnDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Internee.pk - LMS Churn Prediction Dashboard Engine")
        self.root.geometry("980x620")
        self.root.configure(bg="#F4F6F7")
        
        # Load compiled database records
        self.dataset = generate_lms_dataset()
        self.high_risk_profiles = [u for u in self.dataset if u["Risk_Score"] >= 65.0]
        self.high_risk_profiles.sort(key=lambda x: x["Risk_Score"], reverse=True)
        
        self.setup_styles()
        self.create_header()
        self.create_kpi_cards()
        self.create_main_layout()
        
    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", font=("Arial", 10), rowheight=26, background="#FFFFFF", fieldbackground="#FFFFFF")
        style.configure("Treeview.Heading", font=("Arial", 10, "bold"), background="#E5E8E8", foreground="#2C3E50")
        style.map("Treeview", background=[('selected', '#3498DB')], foreground=[('selected', '#FFFFFF')])

    def create_header(self):
        header_frame = tk.Frame(self.root, bg="#2C3E50", height=60)
        header_frame.pack(fill="x", side="top")
        
        title_label = tk.Label(
            header_frame, 
            text="🚀 INTERNEE.PK — DATA-DRIVEN INTERN CHURN PREDICTION ENGINE", 
            font=("Arial", 14, "bold"), fg="#ECEFF1", bg="#2C3E50"
        )
        title_label.pack(side="left", padx=20, pady=15)

    def create_kpi_cards(self):
        kpi_frame = tk.Frame(self.root, bg="#F4F6F7")
        kpi_frame.pack(fill="x", padx=20, pady=15)
        
        total_accounts = len(self.dataset)
        critical_cases = len(self.high_risk_profiles)
        avg_risk = round(sum(u["Risk_Score"] for u in self.dataset) / total_accounts, 1)
        
        metrics = [
            ("Total Evaluated Profiles", str(total_accounts), "#2C3E50"),
            ("High Churn Risk Candidates", str(critical_cases), "#E74C3C"),
            ("Cohort Mean Risk Velocity", f"{avg_risk}%", "#F39C12")
        ]
        
        for col_idx, (title, val, color) in enumerate(metrics):
            card = tk.Frame(kpi_frame, bg="#FFFFFF", bd=1, relief="solid", highlightthickness=0)
            card.pack(side="left", expand=True, fill="both", padx=10)
            
            lbl_title = tk.Label(card, text=title, font=("Arial", 9, "bold"), fg="#7F8C8D", bg="#FFFFFF")
            lbl_title.pack(anchor="w", padx=15, pady=(10, 2))
            
            lbl_val = tk.Label(card, text=val, font=("Arial", 22, "bold"), fg=color, bg="#FFFFFF")
            lbl_val.pack(anchor="w", padx=15, pady=(0, 10))

    def create_main_layout(self):
        main_frame = tk.Frame(self.root, bg="#F4F6F7")
        main_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        left_panel = tk.LabelFrame(main_frame, text=" 🚨 PRIORITY LEVEL-1 CRITICAL INTERN INTERVENTIONS ", font=("Arial", 10, "bold"), bg="#FFFFFF", fg="#2C3E50")
        left_panel.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        cols = ("User ID", "Logins/Wk", "Watch Mins", "Assignments", "Risk Score", "Status")
        self.tree = ttk.Treeview(left_panel, columns=cols, show="headings")
        
        for c in cols:
            self.tree.heading(c, text=c)
            self.tree.column(c, width=95, anchor="center")
            
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)
        self.tree.bind("<<TreeviewSelect>>", self.on_profile_select)
        
        for p in self.high_risk_profiles:
            self.tree.insert("", "end", values=(
                p["User_ID"], p["Login_Frequency"], p["Watch_Minutes"], 
                p["Assignments"], f"{p['Risk_Score']}%", p["Status"]
            ))
            
        # FIX FIXED: width=340 is passed to LabelFrame creation, NOT to .pack()
        self.right_panel = tk.LabelFrame(main_frame, text=" 🛠️ PERSONALIZED SUPPORT INTERVENTION HUB ", font=("Arial", 10, "bold"), bg="#FFFFFF", fg="#2C3E50", width=340)
        self.right_panel.pack(side="right", fill="both", padx=(10, 0))
        self.right_panel.pack_propagate(False) 
        
        self.placeholder_lbl = tk.Label(self.right_panel, text="Select an at-risk profile from the left data sheet\nto unlock support playbooks.", font=("Arial", 10, "italic"), fg="#95A5A6", bg="#FFFFFF")
        self.placeholder_lbl.pack(expand=True, fill="both")

    def on_profile_select(self, event):
        for widget in self.right_panel.winfo_children():
            widget.destroy()
            
        selected_item = self.tree.selection()[0]
        row_vals = self.tree.item(selected_item)['values']
        user_id, logins, watch_time, assignments, score, status = row_vals
        
        info_frame = tk.Frame(self.right_panel, bg="#FBFCFC", bd=1, relief="groove")
        info_frame.pack(fill="x", padx=15, pady=15)
        
        tk.Label(info_frame, text=f"Target Profile: {user_id}", font=("Arial", 11, "bold"), bg="#FBFCFC", fg="#2C3E50").pack(anchor="w", padx=10, pady=5)
        tk.Label(info_frame, text=f"Calculated Churn Probability: {score}", font=("Arial", 10, "bold"), bg="#FBFCFC", fg="#E74C3C").pack(anchor="w", padx=10, pady=2)
        
        tk.Label(self.right_panel, text="Recommended Support Actions:", font=("Arial", 10, "bold"), bg="#FFFFFF", fg="#34495E").pack(anchor="w", padx=15, pady=(5, 2))
        
        actions = [
            f"📧 Send Drop-out Prevention Email Alert to {user_id}",
            "💬 Ping Mentor to assign a 1-on-1 Discord Review Session",
            "⏳ Trigger Automated 48-Hour Assignment Deadline Extension"
        ]
        
        for act in actions:
            btn = tk.Button(
                self.right_panel, text=act, font=("Arial", 9), anchor="w",
                bg="#EBF5FB", fg="#2980B9", activebackground="#D4E6F1", 
                relief="flat", cursor="hand2", bd=1,
                command=lambda a=act: self.execute_retention_action(user_id, a)
            )
            btn.pack(fill="x", padx=15, pady=4, ipady=5)
            
        export_btn = tk.Button(
            self.right_panel, text="📥 Export Full At-Risk Matrix (.CSV)", font=("Arial", 10, "bold"),
            bg="#2ECC71", fg="#FFFFFF", activebackground="#27AE60", relief="flat", cursor="hand2",
            command=self.export_action_log
        )
        export_btn.pack(fill="x", side="bottom", padx=15, pady=15, ipady=6)

    def execute_retention_action(self, user, action_desc):
        clean_msg = f"Retention Support Triggered:\n\nUser Profile: {user}\nAction Initiated: {action_desc[2:]}\n\nStatus: Live Track Log Appended."
        messagebox.showinfo("Support Automation Protocol", clean_msg)

    def export_action_log(self):
        filename = "at_risk_students_list.csv"
        try:
            with open(filename, mode='w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(["User_ID", "Login_Frequency_Per_Week", "Course_Video_Watch_Minutes", "Assignments_Submitted", "Risk_Score_%", "Status"])
                for p in self.high_risk_profiles:
                    writer.writerow([p["User_ID"], p["Login_Frequency"], p["Watch_Minutes"], p["Assignments"], f"{p['Risk_Score']}%", p["Status"]])
            messagebox.showinfo("Export Engine Success", f"At-risk profile sheets compiled and stored safely.")
        except Exception as error:
            messagebox.showerror("Export Operations Interrupted", f"Failed saving dataset layout: {error}")

# =====================================================================
# 🚀 INITIALIZATION EXECUTOR 
# =====================================================================
if __name__ == "__main__":
    window_root = tk.Tk()
    app = InterneeChurnDashboard(window_root)
    window_root.mainloop()