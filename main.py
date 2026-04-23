from app.processor import process_leads
from app.storage import save_to_csv

def main():
    df = process_leads()
    save_to_csv(df)
    print("Done processing leads")

if __name__ == "__main__":
    main()
