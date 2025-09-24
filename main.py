import tkinter as tk
from tkinter import ttk
from calculations import black_scholes, option_greeks, binomial_tree
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

# ---- Functions ----
def calculate():
    try:
        S = float(entry_S.get())
        K = float(entry_K.get())
        T = float(entry_T.get())/365
        r = float(entry_r.get())/100
        sigma = float(entry_sigma.get())/100
        q = float(entry_q.get())/100
        option_type = var_option.get()
        model_type = var_model.get()

        if model_type == "European":
            price = black_scholes(S, K, T, r, sigma, q, option_type)
        else:  # American
            price = binomial_tree(S, K, T, r, sigma, q, option_type, steps=200)

        greeks = option_greeks(S, K, T, r, sigma, q, option_type)

        result_text = f"{model_type} {option_type.capitalize()} Price: {price:.2f}\n"
        result_text += "\n".join([f"{k}: {v:.4f}" for k,v in greeks.items()])
        label_result.config(text=result_text)
    except Exception as e:
        label_result.config(text=f"Error: {e}")

def plot_price_vs_stock():
    try:
        K = float(entry_K.get())
        T = float(entry_T.get())/365
        r = float(entry_r.get())/100
        sigma = float(entry_sigma.get())/100
        q = float(entry_q.get())/100
        option_type = var_option.get()
        model_type = var_model.get()

        S_values = np.linspace(0.5*K, 1.5*K, 100)
        if model_type == "European":
            prices = [black_scholes(S, K, T, r, sigma, q, option_type) for S in S_values]
        else:
            prices = [binomial_tree(S, K, T, r, sigma, q, option_type, steps=200) for S in S_values]

        ax.clear()
        ax.plot(S_values, prices, label=f"{model_type} {option_type.capitalize()} Price", color="blue")
        ax.set_xlabel("Stock Price (S)")
        ax.set_ylabel("Option Price")
        ax.set_title(f"{model_type} {option_type.capitalize()} Option Price vs Stock Price")
        ax.legend()
        ax.grid(True)
        canvas.draw()
    except:
        label_result.config(text="Error in plotting")

def scenario_analysis():
    try:
        S = float(entry_S.get())
        K = float(entry_K.get())
        T = float(entry_T.get())/365
        r = float(entry_r.get())/100
        q = float(entry_q.get())/100
        sigma = float(entry_sigma.get())/100
        option_type = var_option.get()
        model_type = var_model.get()

        volatilities = np.linspace(0.05, 0.5, 20)
        if model_type == "European":
            prices_vol = [black_scholes(S, K, T, r, v, q, option_type) for v in volatilities]
        else:
            prices_vol = [binomial_tree(S, K, T, r, v, q, option_type, steps=200) for v in volatilities]

        strikes = np.linspace(0.8*K, 1.2*K, 20)
        if model_type == "European":
            prices_strike = [black_scholes(S, K_i, T, r, sigma, q, option_type) for K_i in strikes]
        else:
            prices_strike = [binomial_tree(S, K_i, T, r, sigma, q, option_type, steps=200) for K_i in strikes]

        fig.clf()
        ax1 = fig.add_subplot(211)
        ax1.plot(volatilities*100, prices_vol, color="green", marker="o")
        ax1.set_xlabel("Volatility (%)")
        ax1.set_ylabel("Option Price")
        ax1.set_title(f"{model_type} {option_type.capitalize()} - Price vs Volatility")
        ax1.grid(True)

        ax2 = fig.add_subplot(212)
        ax2.plot(strikes, prices_strike, color="purple", marker="x")
        ax2.set_xlabel("Strike Price (K)")
        ax2.set_ylabel("Option Price")
        ax2.set_title(f"{model_type} {option_type.capitalize()} - Price vs Strike Price")
        ax2.grid(True)

        fig.tight_layout()
        canvas.draw()
    except Exception as e:
        label_result.config(text=f"Error in scenario analysis: {e}")

# ---- UI Setup ----
root = tk.Tk()
root.title("Options Price Predictor")
root.geometry("950x900")
root.configure(bg="#f0f4f7")

# ---- Scrollable Frame ----
main_canvas = tk.Canvas(root, bg="#f0f4f7")
scrollbar = tk.Scrollbar(root, orient="vertical", command=main_canvas.yview)
scroll_frame = tk.Frame(main_canvas, bg="#f0f4f7")

scroll_frame.bind(
    "<Configure>",
    lambda e: main_canvas.configure(
        scrollregion=main_canvas.bbox("all")
    )
)

main_canvas.create_window((0, 0), window=scroll_frame, anchor="n")  # center vertically
main_canvas.configure(yscrollcommand=scrollbar.set)

main_canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# ---- Widgets inside scrollable frame ----
header = tk.Label(scroll_frame, text="📈 Predict Your Options", font=("Helvetica", 28, "bold"), bg="#f0f4f7", fg="#2c3e50")
header.pack(pady=20, anchor="center")

frame_inputs = tk.Frame(scroll_frame, bg="#f0f4f7")
frame_inputs.pack(pady=10, anchor="center")

labels = ["Stock Price (S)", "Strike Price (K)", "Time to Expiry (days)",
          "Risk-free Rate (%)", "Volatility (%)", "Dividend Yield (%)"]

entries = []
for i, text in enumerate(labels):
    tk.Label(frame_inputs, text=text, font=("Helvetica", 12), bg="#f0f4f7").grid(row=i, column=0, padx=10, pady=8, sticky="e")
    e = tk.Entry(frame_inputs, font=("Helvetica", 12), justify="center")
    e.grid(row=i, column=1, padx=10, pady=8)
    entries.append(e)

entry_S, entry_K, entry_T, entry_r, entry_sigma, entry_q = entries

# Option type
var_option = tk.StringVar(value="call")
tk.Radiobutton(frame_inputs, text="Call", variable=var_option, value="call", bg="#f0f4f7", font=("Helvetica", 12)).grid(row=6, column=0, pady=5, columnspan=2, sticky="w")
tk.Radiobutton(frame_inputs, text="Put", variable=var_option, value="put", bg="#f0f4f7", font=("Helvetica", 12)).grid(row=6, column=1, pady=5, sticky="e")

# Model type
var_model = tk.StringVar(value="European")
tk.Label(frame_inputs, text="Option Style:", font=("Helvetica", 12), bg="#f0f4f7").grid(row=7, column=0, pady=5, sticky="e")
ttk.Combobox(frame_inputs, textvariable=var_model, values=["European", "American"], font=("Helvetica", 12), state="readonly", justify="center").grid(row=7, column=1, pady=5)

# Buttons
frame_buttons = tk.Frame(scroll_frame, bg="#f0f4f7")
frame_buttons.pack(pady=15, anchor="center")

tk.Button(frame_buttons, text="Calculate", command=calculate, font=("Helvetica", 12), bg="#3498db", fg="white", padx=10, pady=5).grid(row=0, column=0, padx=15)
tk.Button(frame_buttons, text="Show Graph", command=plot_price_vs_stock, font=("Helvetica", 12), bg="#2ecc71", fg="white", padx=10, pady=5).grid(row=0, column=1, padx=15)
tk.Button(frame_buttons, text="Scenario Analysis", command=scenario_analysis, font=("Helvetica", 12), bg="#e67e22", fg="white", padx=10, pady=5).grid(row=0, column=2, padx=15)

# Results
label_result = tk.Label(scroll_frame, text="", font=("Helvetica", 12), bg="#f0f4f7", justify="center")
label_result.pack(pady=15, anchor="center")

# Matplotlib figure
fig, ax = plt.subplots(figsize=(7, 5), dpi=100)
canvas = FigureCanvasTkAgg(fig, master=scroll_frame)
canvas.get_tk_widget().pack(pady=20, fill="both", expand=True, anchor="center")

root.mainloop()
