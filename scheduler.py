import schedule
import time
from main import run_pipeline

def job():
    print("Running scheduled pipeline...")
    run_pipeline()

# run every 1 minute
schedule.every(1).minutes.do(job)

print("Scheduler started...")

while True:
    schedule.run_pending()
    time.sleep(1)