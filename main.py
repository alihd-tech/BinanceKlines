from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from apscheduler.schedulers.background import BackgroundScheduler
from models import (
    Base,
    BitcoinOneMinuteBasicPrice,
    BitcoinOneMinuteIndexPrice,
    BitcoinOneMinuteMarkPrice,
    BitcoinOneMinutePremiumPrice, BitcoinThreeMinuteBasicPrice, BitcoinThreeMinutePremiumPrice, BitcoinFiveMinutePremiumPrice,
    BitcoinFifteenMinutePremiumPrice, BitcoinThirtyMinutePremiumPrice, BitcoinOneHourPremiumPrice,
    BitcoinThirtyMinuteMarkPrice, BitcoinFifteenMinuteMarkPrice, BitcoinFiveMinuteMarkPrice,
    BitcoinThreeMinuteMarkPrice, BitcoinThreeMinuteIndexPrice, BitcoinFiveMinuteIndexPrice, BitcoinFiveMinuteBasicPrice,
    BitcoinFifteenMinuteBasicPrice, BitcoinThirtyMinuteBasicPrice, BitcoinOneHourIndexPrice,
    BitcoinThirtyMinuteIndexPrice, BitcoinFifteenMinuteIndexPrice, BitcoinOneHourMarkPrice, BitcoinOneHourBasicPrice,
    BitcoinSixHourPremiumPrice, BitcoinFourHourPremiumPrice, BitcoinTwelveHourPremiumPrice, BitcoinTwelveHourMarkPrice,
    BitcoinSixHourMarkPrice, BitcoinFourHourMarkPrice, BitcoinFourHourIndexPrice, BitcoinSixHourIndexPrice,
    BitcoinTwelveHourIndexPrice, BitcoinFourHourBasicPrice, BitcoinSixHourBasicPrice, BitcoinTwelveHourBasicPrice,
    BitcoinOneDayPremiumPrice, BitcoinOneDayMarkPrice, BitcoinOneDayIndexPrice, BitcoinOneDayBasicPrice,
)
from database import engine, SessionLocal
import requests

# Initialize FastAPI app
app = FastAPI()

# Create database tables
Base.metadata.create_all(bind=engine)

# Dependency for DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Define the API URL templates
BASIC_PRICE_URL = "https://testnet.binancefuture.com/fapi/v1/klines?symbol=BTCUSDT&interval={interval}"
INDEX_PRICE_URL = "https://testnet.binancefuture.com/fapi/v1/indexPriceKlines?pair=ETHBTC&interval={interval}"
MARK_PRICE_URL = "https://testnet.binancefuture.com/fapi/v1/markPriceKlines?symbol=BTCUSDT&interval={interval}"
PREMIUM_PRICE_URL = "https://testnet.binancefuture.com/fapi/v1/premiumIndexKlines?symbol=BTCUSDT&interval={interval}"

MODEL_MAPPING = {
    "basic": {
        "1m": BitcoinOneMinuteBasicPrice,
        "3m": BitcoinThreeMinuteBasicPrice,
        "5m": BitcoinFiveMinuteBasicPrice,
        "15m": BitcoinFifteenMinuteBasicPrice,
        "30m": BitcoinThirtyMinuteBasicPrice,
        "1h": BitcoinOneHourBasicPrice,
        "4h": BitcoinFourHourBasicPrice,
        "6h": BitcoinSixHourBasicPrice,
        "12h": BitcoinTwelveHourBasicPrice,
        "1d": BitcoinOneDayBasicPrice
    },
    "index": {
        "1m": BitcoinOneMinuteIndexPrice,
        "3m": BitcoinThreeMinuteIndexPrice,
        "5m": BitcoinFiveMinuteIndexPrice,
        "15m": BitcoinFifteenMinuteIndexPrice,
        "30m": BitcoinThirtyMinuteIndexPrice,
        "1h": BitcoinOneHourIndexPrice,
        "4h": BitcoinFourHourIndexPrice,
        "6h": BitcoinSixHourIndexPrice,
        "12h": BitcoinTwelveHourIndexPrice,
        "1d": BitcoinOneDayIndexPrice
    },
    "mark": {
        "1m": BitcoinOneMinuteMarkPrice,
        "3m": BitcoinThreeMinuteMarkPrice,
        "5m": BitcoinFiveMinuteMarkPrice,
        "15m": BitcoinFifteenMinuteMarkPrice,
        "30m": BitcoinThirtyMinuteMarkPrice,
        "1h": BitcoinOneHourMarkPrice,
        "4h": BitcoinFourHourMarkPrice,
        "6h": BitcoinSixHourMarkPrice,
        "12h": BitcoinTwelveHourMarkPrice,
        "1d": BitcoinOneDayMarkPrice
    },
    "premium": {
        "1m": BitcoinOneMinutePremiumPrice,
        "3m": BitcoinThreeMinutePremiumPrice,
        "5m": BitcoinFiveMinutePremiumPrice,
        "15m": BitcoinFifteenMinutePremiumPrice,
        "30m": BitcoinThirtyMinutePremiumPrice,
        "1h": BitcoinOneHourPremiumPrice,
        "4h": BitcoinFourHourPremiumPrice,
        "6h": BitcoinSixHourPremiumPrice,
        "12h": BitcoinTwelveHourPremiumPrice,
        "1d": BitcoinOneDayPremiumPrice
    },
}

def fetch_one_minute_basic_price_bulk(db: Session):
    url = BASIC_PRICE_URL.format(interval='1m')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinOneMinuteBasicPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinOneMinuteBasicPrice(
                open_time=entry[0],
                open_price=float(entry[1]),
                high_price=float(entry[2]),
                low_price=float(entry[3]),
                close_price=float(entry[4]),
                volume=float(entry[5]),
                close_time=entry[6],
                quote_asset_volume=float(entry[7]),
                number_of_trades=int(entry[8]),
                taker_buy_base_asset_volume=float(entry[9]),
                taker_buy_quote_asset_volume=float(entry[10]),
                raw=float(entry[11]),
            )
            for entry in data
            if entry[0] not in existing_open_times
        ]

        # Bulk insert
        if new_records:
            db.bulk_save_objects(new_records)
            db.commit()

def fetch_three_minute_basic_price_bulk(db: Session):
    url = BASIC_PRICE_URL.format(interval='3m')
    response_three = requests.get(url)
    if response_three.status_code == 200:
        data = response_three.json()

        # Get all open_time values from the database
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinThreeMinuteBasicPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinThreeMinuteBasicPrice(
                open_time=entry[0],
                open_price=float(entry[1]),
                high_price=float(entry[2]),
                low_price=float(entry[3]),
                close_price=float(entry[4]),
                volume=float(entry[5]),
                close_time=entry[6],
                quote_asset_volume=float(entry[7]),
                number_of_trades=int(entry[8]),
                taker_buy_base_asset_volume=float(entry[9]),
                taker_buy_quote_asset_volume=float(entry[10]),
                raw=float(entry[11]),
            )
            for entry in data
            if entry[0] not in existing_open_times
        ]

        # Bulk insert
        if new_records:
            db.bulk_save_objects(new_records)
            db.commit()

def fetch_five_minute_basic_price_bulk(db: Session):
    url = BASIC_PRICE_URL.format(interval='5m')
    response_five = requests.get(url)
    if response_five.status_code == 200:
        data = response_five.json()

        # Get all open_time values from the database
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinFiveMinuteBasicPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinFiveMinuteBasicPrice(
                open_time=entry[0],
                open_price=float(entry[1]),
                high_price=float(entry[2]),
                low_price=float(entry[3]),
                close_price=float(entry[4]),
                volume=float(entry[5]),
                close_time=entry[6],
                quote_asset_volume=float(entry[7]),
                number_of_trades=int(entry[8]),
                taker_buy_base_asset_volume=float(entry[9]),
                taker_buy_quote_asset_volume=float(entry[10]),
                raw=float(entry[11]),
            )
            for entry in data
            if entry[0] not in existing_open_times
        ]

        # Bulk insert
        if new_records:
            db.bulk_save_objects(new_records)
            db.commit()

def fetch_fifteen_minute_basic_price_bulk(db: Session):
    url = BASIC_PRICE_URL.format(interval='15m')
    response_fifteen = requests.get(url)
    if response_fifteen.status_code == 200:
        data = response_fifteen.json()

        # Get all open_time values from the database
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinFifteenMinuteBasicPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinFifteenMinuteBasicPrice(
                open_time=entry[0],
                open_price=float(entry[1]),
                high_price=float(entry[2]),
                low_price=float(entry[3]),
                close_price=float(entry[4]),
                volume=float(entry[5]),
                close_time=entry[6],
                quote_asset_volume=float(entry[7]),
                number_of_trades=int(entry[8]),
                taker_buy_base_asset_volume=float(entry[9]),
                taker_buy_quote_asset_volume=float(entry[10]),
                raw=float(entry[11]),
            )
            for entry in data
            if entry[0] not in existing_open_times
        ]

        # Bulk insert
        if new_records:
            db.bulk_save_objects(new_records)
            db.commit()

def fetch_thirty_minute_basic_price_bulk(db: Session):
    url = BASIC_PRICE_URL.format(interval='30m')
    response_thirty = requests.get(url)
    if response_thirty.status_code == 200:
        data = response_thirty.json()

        # Get all open_time values from the database
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinThirtyMinuteBasicPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinThirtyMinuteBasicPrice(
                open_time=entry[0],
                open_price=float(entry[1]),
                high_price=float(entry[2]),
                low_price=float(entry[3]),
                close_price=float(entry[4]),
                volume=float(entry[5]),
                close_time=entry[6],
                quote_asset_volume=float(entry[7]),
                number_of_trades=int(entry[8]),
                taker_buy_base_asset_volume=float(entry[9]),
                taker_buy_quote_asset_volume=float(entry[10]),
                raw=float(entry[11]),
            )
            for entry in data
            if entry[0] not in existing_open_times
        ]

        # Bulk insert
        if new_records:
            db.bulk_save_objects(new_records)
            db.commit()

def fetch_one_hour_basic_price_bulk(db: Session):
    url = BASIC_PRICE_URL.format(interval='1h')
    response_hourly = requests.get(url)
    if response_hourly.status_code == 200:
        data = response_hourly.json()

        # Get all open_time values from the database
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinOneHourBasicPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinOneHourBasicPrice(
                open_time=entry[0],
                open_price=float(entry[1]),
                high_price=float(entry[2]),
                low_price=float(entry[3]),
                close_price=float(entry[4]),
                volume=float(entry[5]),
                close_time=entry[6],
                quote_asset_volume=float(entry[7]),
                number_of_trades=int(entry[8]),
                taker_buy_base_asset_volume=float(entry[9]),
                taker_buy_quote_asset_volume=float(entry[10]),
                raw=float(entry[11]),
            )
            for entry in data
            if entry[0] not in existing_open_times
        ]

        # Bulk insert
        if new_records:
            db.bulk_save_objects(new_records)
            db.commit()

def fetch_four_hour_basic_price_bulk(db: Session):
    url = BASIC_PRICE_URL.format(interval='4h')
    response_four = requests.get(url)
    if response_four.status_code == 200:
        data = response_four.json()

        # Get all open_time values from the database
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinFourHourBasicPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinFourHourBasicPrice(
                open_time=entry[0],
                open_price=float(entry[1]),
                high_price=float(entry[2]),
                low_price=float(entry[3]),
                close_price=float(entry[4]),
                volume=float(entry[5]),
                close_time=entry[6],
                quote_asset_volume=float(entry[7]),
                number_of_trades=int(entry[8]),
                taker_buy_base_asset_volume=float(entry[9]),
                taker_buy_quote_asset_volume=float(entry[10]),
                raw=float(entry[11]),
            )
            for entry in data
            if entry[0] not in existing_open_times
        ]

        # Bulk insert
        if new_records:
            db.bulk_save_objects(new_records)
            db.commit()

def fetch_six_hour_basic_price_bulk(db: Session):
    url = BASIC_PRICE_URL.format(interval='6h')
    response_six = requests.get(url)
    if response_six.status_code == 200:
        data = response_six.json()

        # Get all open_time values from the database
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinSixHourBasicPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinSixHourBasicPrice(
                open_time=entry[0],
                open_price=float(entry[1]),
                high_price=float(entry[2]),
                low_price=float(entry[3]),
                close_price=float(entry[4]),
                volume=float(entry[5]),
                close_time=entry[6],
                quote_asset_volume=float(entry[7]),
                number_of_trades=int(entry[8]),
                taker_buy_base_asset_volume=float(entry[9]),
                taker_buy_quote_asset_volume=float(entry[10]),
                raw=float(entry[11]),
            )
            for entry in data
            if entry[0] not in existing_open_times
        ]

        # Bulk insert
        if new_records:
            db.bulk_save_objects(new_records)
            db.commit()

def fetch_twelve_hour_basic_price_bulk(db: Session):
    url = BASIC_PRICE_URL.format(interval='12h')
    response_twelve = requests.get(url)
    if response_twelve.status_code == 200:
        data = response_twelve.json()

        # Get all open_time values from the database
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinTwelveHourBasicPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinTwelveHourBasicPrice(
                open_time=entry[0],
                open_price=float(entry[1]),
                high_price=float(entry[2]),
                low_price=float(entry[3]),
                close_price=float(entry[4]),
                volume=float(entry[5]),
                close_time=entry[6],
                quote_asset_volume=float(entry[7]),
                number_of_trades=int(entry[8]),
                taker_buy_base_asset_volume=float(entry[9]),
                taker_buy_quote_asset_volume=float(entry[10]),
                raw=float(entry[11]),
            )
            for entry in data
            if entry[0] not in existing_open_times
        ]

        # Bulk insert
        if new_records:
            db.bulk_save_objects(new_records)
            db.commit()

def fetch_one_day_basic_price_bulk(db: Session):
    url = BASIC_PRICE_URL.format(interval='1d')
    response_one_day = requests.get(url)
    if response_one_day.status_code == 200:
        data = response_one_day.json()

        # Get all open_time values from the database
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinOneDayBasicPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinOneDayBasicPrice(
                open_time=entry[0],
                open_price=float(entry[1]),
                high_price=float(entry[2]),
                low_price=float(entry[3]),
                close_price=float(entry[4]),
                volume=float(entry[5]),
                close_time=entry[6],
                quote_asset_volume=float(entry[7]),
                number_of_trades=int(entry[8]),
                taker_buy_base_asset_volume=float(entry[9]),
                taker_buy_quote_asset_volume=float(entry[10]),
                raw=float(entry[11]),
            )
            for entry in data
            if entry[0] not in existing_open_times
        ]

        # Bulk insert
        if new_records:
            db.bulk_save_objects(new_records)
            db.commit()

def fetch_one_minute_index_price_bulk(db: Session):
    url = INDEX_PRICE_URL.format(interval= '1m')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinOneMinuteIndexPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinOneMinuteIndexPrice(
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

        # Bulk insert
        if new_records:
            db.bulk_save_objects(new_records)
            db.commit()

def fetch_three_minute_index_price_bulk(db: Session):
    url = INDEX_PRICE_URL.format(interval= '3m')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinThreeMinuteIndexPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinThreeMinuteIndexPrice(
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

        # Bulk insert
        if new_records:
            db.bulk_save_objects(new_records)
            db.commit()

def fetch_five_minute_index_price_bulk(db: Session):
    url = INDEX_PRICE_URL.format(interval= '5m')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinFiveMinuteIndexPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinFiveMinuteIndexPrice(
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

        # Bulk insert
        if new_records:
            db.bulk_save_objects(new_records)
            db.commit()

def fetch_fifteen_minute_index_price_bulk(db: Session):
    url = INDEX_PRICE_URL.format(interval= '15m')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinFifteenMinuteIndexPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinFifteenMinuteIndexPrice(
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

        # Bulk insert
        if new_records:
            db.bulk_save_objects(new_records)
            db.commit()

def fetch_thirty_minute_index_price_bulk(db: Session):
    url = INDEX_PRICE_URL.format(interval= '30m')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinThirtyMinuteIndexPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinThirtyMinuteIndexPrice(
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

        # Bulk insert
        if new_records:
            db.bulk_save_objects(new_records)
            db.commit()

def fetch_one_hour_index_price_bulk(db: Session):
    url = INDEX_PRICE_URL.format(interval= '1h')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinOneHourIndexPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinOneHourIndexPrice(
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

        # Bulk insert
        if new_records:
            db.bulk_save_objects(new_records)
            db.commit()

def fetch_four_hour_index_price_bulk(db: Session):
    url = INDEX_PRICE_URL.format(interval= '4h')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinFourHourIndexPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinFourHourIndexPrice(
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

        # Bulk insert
        if new_records:
            db.bulk_save_objects(new_records)
            db.commit()

def fetch_six_hour_index_price_bulk(db: Session):
    url = INDEX_PRICE_URL.format(interval= '6h')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinSixHourIndexPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinSixHourIndexPrice(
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

        # Bulk insert
        if new_records:
            db.bulk_save_objects(new_records)
            db.commit()

def fetch_twelve_hour_index_price_bulk(db: Session):
    url = INDEX_PRICE_URL.format(interval= '12h')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinTwelveHourIndexPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinTwelveHourIndexPrice(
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

        # Bulk insert
        if new_records:
            db.bulk_save_objects(new_records)
            db.commit()

def fetch_one_day_index_price_bulk(db: Session):
    url = INDEX_PRICE_URL.format(interval= '1d')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinOneDayIndexPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinOneDayIndexPrice(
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

        # Bulk insert
        if new_records:
            db.bulk_save_objects(new_records)
            db.commit()

def fetch_one_minute_mark_price_bulk(db: Session):
    url = MARK_PRICE_URL.format(interval= '1m')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database to check for duplicates
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinOneMinuteMarkPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinOneMinuteMarkPrice(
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
            
def fetch_three_minute_mark_price_bulk(db: Session):
    url = MARK_PRICE_URL.format(interval= '3m')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database to check for duplicates
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinThreeMinuteMarkPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinThreeMinuteMarkPrice(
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
            
def fetch_five_minute_mark_price_bulk(db: Session):
    url = MARK_PRICE_URL.format(interval= '5m')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database to check for duplicates
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinFiveMinuteMarkPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinFiveMinuteMarkPrice(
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
            
def fetch_fifteen_minute_mark_price_bulk(db: Session):
    url = MARK_PRICE_URL.format(interval= '15m')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database to check for duplicates
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinFifteenMinuteMarkPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinFifteenMinuteMarkPrice(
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
            
def fetch_thirty_minute_mark_price_bulk(db: Session):
    url = MARK_PRICE_URL.format(interval= '30m')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database to check for duplicates
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinThirtyMinuteMarkPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinThirtyMinuteMarkPrice(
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
            
def fetch_one_hour_mark_price_bulk(db: Session):
    url = MARK_PRICE_URL.format(interval= '1h')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database to check for duplicates
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinOneHourMarkPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinOneHourMarkPrice(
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
            
def fetch_four_hour_mark_price_bulk(db: Session):
    url = MARK_PRICE_URL.format(interval= '4h')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database to check for duplicates
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinFourHourMarkPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinFourHourMarkPrice(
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
            
def fetch_six_hour_mark_price_bulk(db: Session):
    url = MARK_PRICE_URL.format(interval= '6h')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database to check for duplicates
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinSixHourMarkPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinSixHourMarkPrice(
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
            
def fetch_twelve_hour_mark_price_bulk(db: Session):
    url = MARK_PRICE_URL.format(interval= '12h')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database to check for duplicates
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinTwelveHourMarkPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinTwelveHourMarkPrice(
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
            
def fetch_one_day_mark_price_bulk(db: Session):
    url = MARK_PRICE_URL.format(interval= '1d')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database to check for duplicates
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinOneDayMarkPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinOneDayMarkPrice(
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
            

def fetch_one_minute_premium_price_bulk(db: Session):
    url = PREMIUM_PRICE_URL.format(interval= '1m')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database to check for duplicates
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinOneMinutePremiumPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinOneMinutePremiumPrice(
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
            
def fetch_three_minute_premium_price_bulk(db: Session):
    url = PREMIUM_PRICE_URL.format(interval= '3m')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database to check for duplicates
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinThreeMinutePremiumPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinThreeMinutePremiumPrice(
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
            
def fetch_five_minute_premium_price_bulk(db: Session):
    url = PREMIUM_PRICE_URL.format(interval= '5m')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database to check for duplicates
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinFiveMinutePremiumPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinFiveMinutePremiumPrice(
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
            
def fetch_fifteen_minute_premium_price_bulk(db: Session):
    url = PREMIUM_PRICE_URL.format(interval= '15m')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database to check for duplicates
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinFifteenMinutePremiumPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinFifteenMinutePremiumPrice(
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
            
def fetch_thirty_minute_premium_price_bulk(db: Session):
    url = PREMIUM_PRICE_URL.format(interval= '30m')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database to check for duplicates
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinThirtyMinutePremiumPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinThirtyMinutePremiumPrice(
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
            
def fetch_one_hour_premium_price_bulk(db: Session):
    url = PREMIUM_PRICE_URL.format(interval= '1h')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database to check for duplicates
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinOneHourPremiumPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinOneHourPremiumPrice(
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
            
def fetch_four_hour_premium_price_bulk(db: Session):
    url = PREMIUM_PRICE_URL.format(interval= '4h')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database to check for duplicates
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinFourHourPremiumPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinFourHourPremiumPrice(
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
            
def fetch_six_hour_premium_price_bulk(db: Session):
    url = PREMIUM_PRICE_URL.format(interval= '6h')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database to check for duplicates
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinSixHourPremiumPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinSixHourPremiumPrice(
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
            
def fetch_twelve_hour_premium_price_bulk(db: Session):
    url = PREMIUM_PRICE_URL.format(interval= '12h')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database to check for duplicates
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinTwelveHourPremiumPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinTwelveHourPremiumPrice(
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
            
def fetch_one_day_premium_price_bulk(db: Session):
    url = PREMIUM_PRICE_URL.format(interval= '1d')
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        # Get all open_time values from the database to check for duplicates
        existing_open_times = {
            record.open_time
            for record in db.query(BitcoinOneDayPremiumPrice.open_time).all()
        }

        # Filter out duplicates
        new_records = [
            BitcoinOneDayPremiumPrice(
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
            


 # Scheduler
def start_scheduler():
    scheduler = BackgroundScheduler()
    db = next(get_db())  # Open a database session

    scheduler.add_job(fetch_five_minute_premium_price_bulk, "interval", seconds=300, args=[db])
    scheduler.add_job(fetch_five_minute_index_price_bulk, "interval", seconds=200, args=[db])
    scheduler.add_job(fetch_five_minute_mark_price_bulk, "interval", seconds=250, args=[db])
    scheduler.add_job(fetch_five_minute_basic_price_bulk, "interval", seconds=120, args=[db])
    scheduler.start()

# Start the scheduler when the app starts
@app.on_event("startup")
def startup_event():
    start_scheduler()

# Health check endpoint
@app.get("/")
def read_root():
    return {"status": "Running"}