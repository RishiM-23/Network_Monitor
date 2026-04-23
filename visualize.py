import pandas as pd # Ensure 'pip install pandas' is done

def show_report():
    try:
        df = pd.read_csv("telemetry_logs.csv")
        print("\n" + "="*30)
        print("  NETWORK EVENT MONITORING REPORT")
        print("="*30)
        print(f"Total High-CPU Events: {len(df)}")
        print("\nAlert Distribution:")
        print(df['Node_ID'].value_counts())
        print("\nMax CPU Recorded per Node:")
        print(df.groupby('Node_ID')['CPU_Value'].max())
        print("="*30)
    except FileNotFoundError:
        print("❌ No log file found. Run nodes to generate data.")

if __name__ == "__main__":
    show_report()