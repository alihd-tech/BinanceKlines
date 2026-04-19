from pydantic import BaseModel
from typing import Optional

# Base schemas for shared fields
class BitcoinOneMinuteBasicPriceBase(BaseModel):
    open_time: int
    open_price: float
    high_price: float
    low_price: float
    close_price: float
    volume: float
    close_time: int
    quote_asset_volume: float
    number_of_trades: int
    taker_buy_base_asset_volume: float
    taker_buy_quote_asset_volume: float
    raw: float

class BitcoinOneMinuteIndexPriceBase(BaseModel):
    open_time: int
    open_price: float
    high_price: float
    low_price: float
    close_price: float
    close_time: int

class BitcoinOneMinuteMarkPriceBase(BaseModel):
    open_time: int
    open_price: float
    high_price: float
    low_price: float
    close_price: float
    close_time: int

class BitcoinOneMinutePremiumPriceBase(BaseModel):
    open_time: int
    open_price: float
    high_price: float
    low_price: float
    close_price: float
    close_time: int

# Schemas for creating new records
class BitcoinOneMinuteBasicPriceCreate(BitcoinOneMinuteBasicPriceBase):
    pass

class BitcoinOneMinuteIndexPriceCreate(BitcoinOneMinuteIndexPriceBase):
    pass

class BitcoinOneMinuteMarkPriceCreate(BitcoinOneMinuteMarkPriceBase):
    pass

class BitcoinOneMinutePremiumPriceCreate(BitcoinOneMinutePremiumPriceBase):
    pass

# Schemas for returning data
class BitcoinOneMinuteBasicPriceResponse(BitcoinOneMinuteBasicPriceBase):
    id: int

    class Config:
        orm_mode = True

class BitcoinOneMinuteIndexPriceResponse(BitcoinOneMinuteIndexPriceBase):
    id: int

    class Config:
        orm_mode = True

class BitcoinOneMinuteMarkPriceResponse(BitcoinOneMinuteMarkPriceBase):
    id: int

    class Config:
        orm_mode = True

class BitcoinOneMinutePremiumPriceResponse(BitcoinOneMinutePremiumPriceBase):
    id: int

    class Config:
        orm_mode = True