import csv
from datetime import date as Date
import matplotlib.pyplot as plt
with open("GOOG.csv", newline="") as file:
    reader = csv.reader(file)
    header = next(reader)

    prices = []
    for row in reader:
        date = row[0]
        open_price = float(row[1])
        prices.append((date, open_price))

prices.reverse()

def average_10_days(prices, i):
    if i == 0:
        return prices[0][1]

    start = max(0, i - 10)
    total = 0
    for j in range(start, i):
        total += prices[j][1]

    return total / (i - start) 

def portfolio_value(prices, percent, initial_cash, start_index=0):
    cash = initial_cash
    shares = 0
    threshold = percent / 100

    values = []
    for i in range(start_index, len(prices)):
        price = prices[i][1]
        average = average_10_days(prices, i)

        if price < average * (1 - threshold):
            shares_to_buy = int(cash / price)
            cash -= shares_to_buy * price
            shares += shares_to_buy

        elif price > average * (1 + threshold):
            cash += shares * price
            shares = 0

        values.append(cash + shares * price)
    return values
    
def backtest(prices, percent, initial_cash):
    values = portfolio_value(prices, percent, initial_cash)
    return values[-1]

def optimize_threshold(prices, initial_cash):
    best_percent = 0.1
    best_value = backtest(prices, best_percent, initial_cash)

    for step in range(2, 101):
        percent = step / 10
        final_value = backtest(prices, percent, initial_cash)

        if final_value > best_value:
            best_percent = percent
            best_value = final_value

    return best_percent, best_value

def buy_and_hold_values(prices, initial_cash):
    first_price = prices[0][1]
    shares = int(initial_cash / first_price)
    cash_left = initial_cash - shares * first_price

    values = []
    for date, price in prices:
        values.append(cash_left + shares * price)

    return values

def buy_and_hold(prices, initial_cash):
    return buy_and_hold_values(prices, initial_cash)[-1]

def max_drawdown(values):
    peak = values[0]
    worst_drop = 0

    for value in values:
        peak = max(peak, value)
        drop = (peak - value) / peak
        worst_drop = max(worst_drop, drop)

    return worst_drop * 100

initial_cash = 10000

daily_values = portfolio_value(prices, 1, initial_cash)
final_value = daily_values[-1]
annual_return = (final_value / initial_cash - 1) * 100
drawdown = max_drawdown(daily_values)

hold_values = buy_and_hold_values(prices, initial_cash)
hold_value = hold_values[-1]
annual_hold_return = (hold_value / initial_cash - 1) * 100

best_percent, best_value = optimize_threshold(prices, initial_cash)
best_return = (best_value / initial_cash - 1) * 100

# Select a threshold using January-June, then test it in July-December.
split = 0
while prices[split][0] < "2016-07-01":
    split += 1

training_prices = prices[:split]
chosen_percent, _ = optimize_threshold(training_prices, initial_cash)

test_values = portfolio_value(prices, chosen_percent, initial_cash, start_index=split)
test_hold_value = buy_and_hold(prices[split:], initial_cash)

test_return = (test_values[-1] / initial_cash - 1) * 100
test_hold_return = (test_hold_value / initial_cash - 1) * 100

print(f"Full year | AVG10 (1%): ${final_value:,.2f} | "
      f"Return: {annual_return:.2f}% | Max drawdown: {drawdown:.2f}%")

print(f"Full year | Buy and hold: ${hold_value:,.2f} | "
      f"Return: {annual_hold_return:.2f}%")

print(f"Full-year search | Best threshold: {best_percent:.1f}% | "
      f"In-sample return: {best_return:.2f}%")

print(f"July-Dec test | Threshold selected in Jan-Jun: {chosen_percent:.1f}% | "
      f"Strategy: {test_return:.2f}% | Buy and hold: {test_hold_return:.2f}%")

# 6. Plot and save the full-year comparison.
dates = [Date.fromisoformat(row[0]) for row in prices]

plt.figure(figsize=(9, 5))
plt.plot(dates, daily_values, label="AVG10 strategy (1% threshold)")
plt.plot(dates, hold_values, label="Buy and hold")
plt.title("GOOG portfolio value in 2016")
plt.ylabel("Portfolio value (USD)")
plt.legend()
plt.grid(alpha=0.25)
plt.tight_layout()
plt.savefig("equity_curve.png", dpi=150)
plt.show()