from math import log, sqrt, exp
from scipy.stats import norm

def black_scholes(S, K, T, r, sigma, q=0, option_type="call"):
    """
    S: Stock price
    K: Strike price
    T: Time to expiry in years
    r: Risk-free rate (decimal)
    sigma: Volatility (decimal)
    q: Dividend yield (decimal)
    option_type: "call" or "put"
    """
    d1 = (log(S/K) + (r - q + 0.5*sigma**2)*T) / (sigma*sqrt(T))
    d2 = d1 - sigma*sqrt(T)
    
    if option_type == "call":
        price = S*exp(-q*T)*norm.cdf(d1) - K*exp(-r*T)*norm.cdf(d2)
    else:  # put
        price = K*exp(-r*T)*norm.cdf(-d2) - S*exp(-q*T)*norm.cdf(-d1)
    return price

def option_greeks(S, K, T, r, sigma, q=0, option_type="call"):
    """
    Returns a dictionary of Greeks for a given option
    """
    from math import exp, sqrt, log
    from scipy.stats import norm

    d1 = (log(S/K) + (r - q + 0.5*sigma**2)*T) / (sigma*sqrt(T))
    d2 = d1 - sigma*sqrt(T)

    greeks = {}
    if option_type == "call":
        greeks['Delta'] = exp(-q*T)*norm.cdf(d1)
        greeks['Gamma'] = exp(-q*T)*norm.pdf(d1)/(S*sigma*sqrt(T))
        greeks['Theta'] = (-S*norm.pdf(d1)*sigma*exp(-q*T)/(2*sqrt(T))
                           - r*K*exp(-r*T)*norm.cdf(d2) + q*S*norm.cdf(d1)*exp(-q*T))
        greeks['Vega'] = S*sqrt(T)*norm.pdf(d1)*exp(-q*T)
        greeks['Rho'] = K*T*exp(-r*T)*norm.cdf(d2)
    else:  # put
        greeks['Delta'] = -exp(-q*T)*norm.cdf(-d1)
        greeks['Gamma'] = exp(-q*T)*norm.pdf(d1)/(S*sigma*sqrt(T))
        greeks['Theta'] = (-S*norm.pdf(d1)*sigma*exp(-q*T)/(2*sqrt(T))
                           + r*K*exp(-r*T)*norm.cdf(-d2) - q*S*norm.cdf(-d1)*exp(-q*T))
        greeks['Vega'] = S*sqrt(T)*norm.pdf(d1)*exp(-q*T)
        greeks['Rho'] = -K*T*exp(-r*T)*norm.cdf(-d2)

    return greeks

import math
import numpy as np
from scipy.stats import norm

# Black-Scholes formula
def black_scholes(S, K, T, r, sigma, q, option_type="call"):
    d1 = (math.log(S / K) + (r - q + 0.5 * sigma**2) * T) / (sigma * math.sqrt(T))
    d2 = d1 - sigma * math.sqrt(T)

    if option_type == "call":
        price = (S * math.exp(-q * T) * norm.cdf(d1)) - (K * math.exp(-r * T) * norm.cdf(d2))
    else:  # put
        price = (K * math.exp(-r * T) * norm.cdf(-d2)) - (S * math.exp(-q * T) * norm.cdf(-d1))
    return price

# Greeks
def option_greeks(S, K, T, r, sigma, q, option_type="call"):
    d1 = (math.log(S / K) + (r - q + 0.5 * sigma**2) * T) / (sigma * math.sqrt(T))
    d2 = d1 - sigma * math.sqrt(T)

    delta = norm.cdf(d1) if option_type == "call" else -norm.cdf(-d1)
    gamma = norm.pdf(d1) / (S * sigma * math.sqrt(T))
    vega = S * math.exp(-q * T) * norm.pdf(d1) * math.sqrt(T) / 100
    theta_call = -(S * sigma * math.exp(-q * T) * norm.pdf(d1)) / (2 * math.sqrt(T)) - r * K * math.exp(-r * T) * norm.cdf(d2)
    theta_put = -(S * sigma * math.exp(-q * T) * norm.pdf(d1)) / (2 * math.sqrt(T)) + r * K * math.exp(-r * T) * norm.cdf(-d2)
    theta = theta_call if option_type == "call" else theta_put
    theta = theta / 365  # per day

    rho_call = K * T * math.exp(-r * T) * norm.cdf(d2) / 100
    rho_put = -K * T * math.exp(-r * T) * norm.cdf(-d2) / 100
    rho = rho_call if option_type == "call" else rho_put

    return {
        "Delta": delta,
        "Gamma": gamma,
        "Vega": vega,
        "Theta": theta,
        "Rho": rho
    }

# Binomial Tree method
def binomial_tree(S, K, T, r, sigma, q, option_type="call", steps=100):
    dt = T / steps
    u = math.exp(sigma * math.sqrt(dt))    # up factor
    d = 1 / u                              # down factor
    p = (math.exp((r - q) * dt) - d) / (u - d)  # risk-neutral probability
    disc = math.exp(-r * dt)               # discount factor

    # Initialize asset prices at maturity
    ST = np.array([S * (u**j) * (d**(steps - j)) for j in range(steps + 1)])

    # Payoffs at maturity
    if option_type == "call":
        option_values = np.maximum(ST - K, 0)
    else:  # put
        option_values = np.maximum(K - ST, 0)

    # Step backwards through tree
    for i in range(steps - 1, -1, -1):
        option_values = disc * (p * option_values[1:i+2] + (1 - p) * option_values[0:i+1])

    return option_values[0]
