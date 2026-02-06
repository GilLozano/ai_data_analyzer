import pandas as pd
import os
from ia_engine import analyze_data_summary
from report_gen import generate_pdf_report  # Import your new module

def run_full_analysis(csv_path):
    print("🚀 Launching Business Intelligence System...")

    # Safety check: Does the file exist?
    if not os.path.exists(csv_path):
        print(f"❌ Error: The file '{csv_path}' does not exist. Run data_gen.py first.")
        return

    try:
        # 1. Load and process data
        print(f"📊 Loading data from: {csv_path}")
        df = pd.read_csv(csv_path)

        # Get key statistics (Mean, Max, Min, etc.)
        statistical_summary = df.describe().to_string()

        # 2. Artificial Intelligence
        print("🧠 Querying AI engine for insights...")
        ai_analysis = analyze_data_summary(statistical_summary)

        # 3. Output results
        print("\n--- Generated Analysis ---")
        print(ai_analysis)

        # 4. Generate deliverable (PDF)
        print("\n📄 Generating formal PDF report...")
        generate_pdf_report(ai_analysis)

        print("\n✅ Process completed. Check the /reports folder.")

    except Exception as e:
        print(f"⚠️ Critical error in workflow: {e}")

if __name__ == "__main__":
    # Use the standard project path
    target_file = os.path.join("data", "sales.csv")
    run_full_analysis(target_file)