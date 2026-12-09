import pandas as pd
def analyze_speed(file_path, limit):
    dt = pd.read_csv(file_path)
    result = dt[dt["speed"] > limit]
    return {
        "max_speed": float(dt["speed"].max()),
        "average_speed": float(dt["speed"].mean()),
        "overspeed_count": len(result),
        "overspeed_times": result["time"].tolist()
    }
a = analyze_speed("vehicle.csv", 100)
print(a)