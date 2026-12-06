import io
import pandas as pd

csv_data = """Year ended February,Revenue
2022,61344
2023,65322
2024,68187 
2025,69916
2026,73712
"""

def calculate_revenue_growth_from_string(raw_csv: str) -> pd.DataFrame:
    df = pd.read_csv(io.StringIO(raw_csv))

    # Sort chronologically before computing period-over-period growth
    df = df.sort_values("Year ended February").reset_index(drop=True)

    # Calculate year-over-year revenue growth %
    df["YoY_Growth_%"] = (df["Revenue"].pct_change() * 100).round(2)

    return df

if __name__ == "__main__":
    result = calculate_revenue_growth_from_string(csv_data)
    print(result.to_string(index=False))
