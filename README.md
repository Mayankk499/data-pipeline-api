# Mini Data Pipeline + API

## Overview

Built an end-to-end data pipeline that extracts data from an external API, transforms it, stores it in a MySQL database, and serves it via a REST API.

## Tech Stack

* Python
* Pandas
* MySQL
* Flask
* Schedule

## Features

* Extract data from API
* Transform and clean data
* Store raw data (JSON)
* Store processed data (CSV + MySQL)
* REST API with filtering
* Scheduled pipeline execution
* Environment-based configuration (.env)

## Project Structure

```
project/
│── data/
│── src/
│── main.py
│── scheduler.py
│── requirements.txt
│── .env
```

## How to Run

### 1. Install dependencies

pip install -r requirements.txt

### 2. Run pipeline

python main.py

### 3. Run API

python src/api.py

### 4. Run scheduler (optional)

python scheduler.py

## API Endpoints

### Get all posts

GET /posts

### Filter by user_id

GET /posts?user_id=1

## Sample Output

JSON response with user_id, post_id, and title.

## Future Improvements

* PostgreSQL integration
* Docker containerization
* Airflow scheduling
