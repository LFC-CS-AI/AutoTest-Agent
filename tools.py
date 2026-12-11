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

def analyze_acceleration(file_path, limit):
    dt = pd.read_csv(file_path)
    result = dt[dt["acceleration"] > limit]
    return {
        "max_acceleration": float(dt["acceleration"].max()),
        "average_acceleration": float(dt["acceleration"].mean()),
        "overlimit_count": len(result),
        "overlimit_times": result["time"].tolist()
    }