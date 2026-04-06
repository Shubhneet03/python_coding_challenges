raw_reading = [" 23.5  ", "low", " 45", "HIGH ", "30.2 "]
clean_floats = []

for item in raw_reading:
    cleaned = item.strip().lower()

    try:
        value = float(cleaned)
        clean_floats.append(value)
    except ValueError:
        print(f"Cleaned Numerical Data: {clean_floats}")