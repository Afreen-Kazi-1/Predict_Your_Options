# 📈 Options Price Predictor

An interactive **Options Pricing and Risk Analysis Tool** built in Python.  
This project demonstrates the use of **quantitative finance models** for option valuation, scenario analysis, and risk measurement.

---

## 🔹 Features
- **Pricing Models**
  - Black-Scholes (European options)
  - Binomial Tree (American & European options)
  - Monte Carlo Simulation (Asian options)

- **Greeks Calculation**
  - Delta, Gamma, Vega, Theta, Rho

- **Scenario Analysis & Charts**
  - Option price vs Stock price
  - Option price vs Volatility
  - Option price vs Time to expiry
  - Payoff diagrams

- **User Interface**
  - Built with **Tkinter** (Python GUI toolkit)
  - Scrollable, modern UI
  - Interactive graph plotting with Matplotlib

---

## 🔹 Tech Stack
- **Python**
- **Tkinter** – GUI
- **Matplotlib** – Charts & visualization
- **NumPy / SciPy** – Numerical computations

---

## Key Points
- Implemented pricing of **European, American, and Asian options**
- Incorporated market factors: **interest rate, dividend yield, volatility**
- Integrated real-world financial context:
  - **NSE (National Stock Exchange) / BSE (Bombay Stock Exchange)**
  - Benchmarks: **Nifty 50, Sensex**

---

## 🔹 Installation & Setup
```bash
# Clone the repository
git clone https://github.com/yourusername/options-price-predictor.git
cd options-price-predictor
```

# Install dependencies
``` bash
pip install -r requirements.txt
```

# Run the app
```bash
python main.py
```