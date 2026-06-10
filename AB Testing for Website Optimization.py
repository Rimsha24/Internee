import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import tkinter as tk
from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import scipy.stats as stats

# =====================================================================
# DATA LAYER MATRIX (Google Analytics Simulation for Internee.pk)
# =====================================================================
ab_test_data = {
    "Metrics": ["Total_Visitors", "Total_Signups_Conversions", "Bounced_Users"],
    "Version_A_Control": [1200, 180, 420],   
    "Version_B_Variant": [1250, 245, 310]    
}
df_ab = pd.DataFrame(ab_test_data)

class ABTestingDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Internee.pk - A/B Testing Optimization Suite")
        self.root.geometry("1100x650")
        self.root.configure(bg="#f8f9fa")
        
        # Header Panel
        control_panel = tk.Frame(self.root, bg="#1abc9c", bd=1, relief=tk.RAISED)
        control_panel.pack(side=tk.TOP, fill=tk.X, padx=10, pady=10)
        
        tk.Label(
            control_panel, 
            text="Internee.pk Conversion & UX Experimentation Engine", 
            font=("Arial", 14, "bold"), fg="white", bg="#1abc9c"
        ).pack(side=tk.LEFT, padx=15, pady=12)
        
        self.btn_calc = tk.Button(
            control_panel, text="📊 Run Statistical Test", 
            font=("Arial", 10, "bold"), bg="#34495e", fg="white",
            command=self.calculate_and_plot
        )
        self.btn_calc.pack(side=tk.RIGHT, padx=20, pady=12)
        
        # Display Area
        self.main_frame = tk.Frame(self.root, bg="white", bd=1, relief=tk.SUNKEN)
        self.main_frame.pack(side=tk.BOTTOM, fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.canvas = None
        self.text_box = None
        self.calculate_and_plot()

    def calculate_and_plot(self):
        if self.canvas: self.canvas.get_tk_widget().destroy()
        if self.text_box: self.text_box.destroy()
        plt.close('all')

        visitors_a, visitors_b = 1200, 1250
        conversions_a, conversions_b = 180, 245
        bounces_a, bounces_b = 420, 310
        
        conv_rate_a = (conversions_a / visitors_a) * 100
        conv_rate_b = (conversions_b / visitors_b) * 100
        bounce_rate_a = (bounces_a / visitors_a) * 100
        bounce_rate_b = (bounces_b / visitors_b) * 100
        
        conversions_matrix = np.array([[conversions_a, visitors_a - conversions_a], 
                                      [conversions_b, visitors_b - conversions_b]])
        chi2, p_value, _, _ = stats.chi2_contingency(conversions_matrix)
        confidence_interval = (1 - p_value) * 100

        sns.set_theme(style="whitegrid")
        fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
        
        plot_df = pd.DataFrame({
            "Homepage_Version": ["Version A (Control)", "Version B (Variant)", "Version A (Control)", "Version B (Variant)"],
            "Metric_Percentage": [conv_rate_a, conv_rate_b, bounce_rate_a, bounce_rate_b],
            "Metric_Type": ["Conversion Rate (%)", "Conversion Rate (%)", "Bounce Rate (%)", "Bounce Rate (%)"]
        })
        
        sns.barplot(data=plot_df, x="Metric_Type", y="Metric_Percentage", hue="Homepage_Version", palette="Set2", ax=axes[0])
        axes[0].set_title("UX Conversion Metrics vs Bounce Distributions", weight='bold', fontsize=11)
        axes[0].set_ylabel("Percentage (%)")
        
        lift_conversion = ((conv_rate_b - conv_rate_a) / conv_rate_a) * 100
        lift_df = pd.DataFrame({
            "Metric": ["Conversion Uplift", "Bounce Rate Drop"],
            "Change_Percentage": [lift_conversion, (bounce_rate_b - bounce_rate_a)]
        })
        sns.barplot(data=lift_df, x="Metric", y="Change_Percentage", palette=["#2ecc71", "#e74c3c"], ax=axes[1])
        axes[1].axhline(0, color="black", linestyle="-", linewidth=1)
        axes[1].set_title("Growth Rate Shift Index (%)", weight='bold', fontsize=11)
        
        plt.tight_layout()

        self.canvas = FigureCanvasTkAgg(fig, master=self.main_frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)
        
        self.text_box = tk.Text(self.main_frame, height=5, bg="#2c3e50", fg="white", font=("Consolas", 10), bd=4)
        self.text_box.pack(side=tk.BOTTOM, fill=tk.X, padx=10, pady=5)
        
        status_verdict = "SUCCESS: STATISTICALLY SIGNIFICANT WINNER" if p_value < 0.05 else "INSIGNIFICANT TREND"
        insights_log = (
            f" * Version A (Control) CR: {conv_rate_a:.2f}% | Bounce Rate: {bounce_rate_a:.2f}%\n"
            f" * Version B (Variant) CR: {conv_rate_b:.2f}% | Bounce Rate: {bounce_rate_b:.2f}%\n"
            f" * Net Conversion Lift: +{lift_conversion:.2f}% | P-Value: {p_value:.5f}\n"
            f" * EXPERIMENT VERDICT: [{status_verdict}] (Confidence: {confidence_interval:.2f}%)\n"
        )
        self.text_box.insert(tk.END, insights_log)
        self.text_box.config(state=tk.DISABLED)

if __name__ == "__main__":
    window_root = tk.Tk()
    app = ABTestingDashboard(window_root)
    window_root.mainloop()