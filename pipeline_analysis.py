raw_reading = [" 23.5  ", "low", " 45", "HIGH ", "30.2 "]
clean_floats = []

for item in raw_reading:
    cleaned = item.strip().lower()

    try:
        value = float(cleaned)
        clean_floats.append(value)
    except ValueError:
        print(f"Cleaned Numerical Data: {clean_floats}")






    # Challenge 2: The Trend Analyzer
stock_data = {
    "2024-01-01": 150.0,
    "2024-01-02": 158.0,
    "2024-01-03": 142.0,
    "2024-01-04": 151.0,
    "2024-01-05": 165.0
}

def analyze_trends(prices):
    total_price = 0
    for price in prices.values():
        total_price += price
    
    avg_price = total_price / len(prices)
    volatility_report = []

    for date, price in prices.items():
        # Calculate percent difference
        if price >= avg_price * 1.05:
            volatility_report.append((date, "High Volatility (Upward)"))
        elif price <= avg_price * 0.95:
            volatility_report.append((date, "High Volatility (Downward)"))
        else:
            volatility_report.append((date, "Stable"))
            
    return avg_price, volatility_report

average, report = analyze_trends(stock_data)
print(f"Average Price: {average}")
print(f"Volatility Report: {report}")