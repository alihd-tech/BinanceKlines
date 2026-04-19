import requests
from sqlalchemy.orm import Session
from database import get_db

def fetch_data_bulk(
    db: Session,
    url_template: str,
    model: Base,
    interval: str,
):
    """
    Generic function to fetch data from Binance endpoints and save it to the database.
    Args:
        db: SQLAlchemy Session object
        url_template: API URL with placeholders for the interval
        model: SQLAlchemy model to save data
        interval: Interval string (e.g., "1m", "5m", "15m", etc.)
    """
    # Format the API URL with the interval
    url = url_template.format(interval=interval)
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database for the specified model
        existing_open_times = {
            record.open_time
            for record in db.query(model.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            model(
                open_time=entry[0],
                open_price=float(entry[1]),
                high_price=float(entry[2]),
                low_price=float(entry[3]),
                close_price=float(entry[4]),
                close_time=entry[6],
            )
            for entry in data
            if entry[0] not in existing_open_times
        ]

        # Bulk insert new records
        if new_records:
            db.bulk_save_objects(new_records)
            db.commit()
