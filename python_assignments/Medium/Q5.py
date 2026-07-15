def analyze_weather(readings):
    if not readings:
        return 0.0, None, None
    avg_temp = sum(readings) / len(readings)
    max_temp = max(readings)
    min_temp = min(readings)
    return avg_temp, max_temp, min_temp

if __name__ == "__main__":
    input_str = input("Enter temperature readings (separated by spaces): ")
    temperature_readings = [float(x) for x in input_str.split()]
    
    avg, highest, lowest = analyze_weather(temperature_readings)
    print(f"Average Temperature: {avg:.1f}")
    print(f"Highest Temperature: {highest}")
    print(f"Lowest Temperature: {lowest}")

