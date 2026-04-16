import logging
from src.extract import fetch_data
from src.transform import transform_data
from src.load import load_data

logging.basicConfig(level=logging.INFO)

def run_pipeline():
    logging.info("Starting pipeline")

    data = fetch_data()
    logging.info("Data extracted")

    df = transform_data(data)
    logging.info("Data transformed")

    load_data(df)
    logging.info("Data loaded into DB")

    print("Pipeline executed successfully")

if __name__ == "__main__":
    run_pipeline()