from sqlalchemy import Column, BigInteger, Float, Integer, String, create_engine
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class BitcoinOneMinuteBasicPrice(Base):
    __tablename__ = 'bitcoin_one_minute_basic_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    volume = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)
    quote_asset_volume = Column(Float(precision=8), nullable=False)
    number_of_trades = Column(Integer, nullable=False)
    taker_buy_base_asset_volume = Column(Float(precision=8), nullable=False)
    taker_buy_quote_asset_volume = Column(Float(precision=8), nullable=False)
    raw = Column(Float(precision=8), nullable=False)

class BitcoinThreeMinuteBasicPrice(Base):
    __tablename__ = 'bitcoin_three_minute_basic_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    volume = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)
    quote_asset_volume = Column(Float(precision=8), nullable=False)
    number_of_trades = Column(Integer, nullable=False)
    taker_buy_base_asset_volume = Column(Float(precision=8), nullable=False)
    taker_buy_quote_asset_volume = Column(Float(precision=8), nullable=False)
    raw = Column(Float(precision=8), nullable=False)


class BitcoinFiveMinuteBasicPrice(Base):
    __tablename__ = 'bitcoin_five_minute_basic_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    volume = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)
    quote_asset_volume = Column(Float(precision=8), nullable=False)
    number_of_trades = Column(Integer, nullable=False)
    taker_buy_base_asset_volume = Column(Float(precision=8), nullable=False)
    taker_buy_quote_asset_volume = Column(Float(precision=8), nullable=False)
    raw = Column(Float(precision=8), nullable=False)


class BitcoinFifteenMinuteBasicPrice(Base):
    __tablename__ = 'bitcoin_fifteen_minute_basic_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    volume = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)
    quote_asset_volume = Column(Float(precision=8), nullable=False)
    number_of_trades = Column(Integer, nullable=False)
    taker_buy_base_asset_volume = Column(Float(precision=8), nullable=False)
    taker_buy_quote_asset_volume = Column(Float(precision=8), nullable=False)
    raw = Column(Float(precision=8), nullable=False)

class BitcoinThirtyMinuteBasicPrice(Base):
    __tablename__ = 'bitcoin_thirty_minute_basic_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    volume = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)
    quote_asset_volume = Column(Float(precision=8), nullable=False)
    number_of_trades = Column(Integer, nullable=False)
    taker_buy_base_asset_volume = Column(Float(precision=8), nullable=False)
    taker_buy_quote_asset_volume = Column(Float(precision=8), nullable=False)
    raw = Column(Float(precision=8), nullable=False)


class BitcoinOneHourBasicPrice(Base):
    __tablename__ = 'bitcoin_one_hour_basic_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    volume = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)
    quote_asset_volume = Column(Float(precision=8), nullable=False)
    number_of_trades = Column(Integer, nullable=False)
    taker_buy_base_asset_volume = Column(Float(precision=8), nullable=False)
    taker_buy_quote_asset_volume = Column(Float(precision=8), nullable=False)
    raw = Column(Float(precision=8), nullable=False)


class BitcoinFourHourBasicPrice(Base):
    __tablename__ = 'bitcoin_four_hour_basic_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    volume = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)
    quote_asset_volume = Column(Float(precision=8), nullable=False)
    number_of_trades = Column(Integer, nullable=False)
    taker_buy_base_asset_volume = Column(Float(precision=8), nullable=False)
    taker_buy_quote_asset_volume = Column(Float(precision=8), nullable=False)
    raw = Column(Float(precision=8), nullable=False)


class BitcoinSixHourBasicPrice(Base):
    __tablename__ = 'bitcoin_six_hour_basic_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    volume = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)
    quote_asset_volume = Column(Float(precision=8), nullable=False)
    number_of_trades = Column(Integer, nullable=False)
    taker_buy_base_asset_volume = Column(Float(precision=8), nullable=False)
    taker_buy_quote_asset_volume = Column(Float(precision=8), nullable=False)
    raw = Column(Float(precision=8), nullable=False)

class BitcoinTwelveHourBasicPrice(Base):
    __tablename__ = 'bitcoin_twelve_hour_basic_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    volume = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)
    quote_asset_volume = Column(Float(precision=8), nullable=False)
    number_of_trades = Column(Integer, nullable=False)
    taker_buy_base_asset_volume = Column(Float(precision=8), nullable=False)
    taker_buy_quote_asset_volume = Column(Float(precision=8), nullable=False)
    raw = Column(Float(precision=8), nullable=False)


class BitcoinOneDayBasicPrice(Base):
    __tablename__ = 'bitcoin_one_day_basic_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    volume = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)
    quote_asset_volume = Column(Float(precision=8), nullable=False)
    number_of_trades = Column(Integer, nullable=False)
    taker_buy_base_asset_volume = Column(Float(precision=8), nullable=False)
    taker_buy_quote_asset_volume = Column(Float(precision=8), nullable=False)
    raw = Column(Float(precision=8), nullable=False)


class BitcoinOneMinuteIndexPrice(Base):
    __tablename__ = 'bitcoin_one_minute_index_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)

class BitcoinOneMinuteMarkPrice(Base):
    __tablename__ = 'bitcoin_one_minute_mark_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)

class BitcoinOneMinutePremiumPrice(Base):
    __tablename__ = 'bitcoin_one_minute_premium_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)






class BitcoinThreeMinuteIndexPrice(Base):
    __tablename__ = 'bitcoin_three_minute_index_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)

class BitcoinThreeMinuteMarkPrice(Base):
    __tablename__ = 'bitcoin_three_minute_mark_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)

class BitcoinThreeMinutePremiumPrice(Base):
    __tablename__ = 'bitcoin_three_minute_premium_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)







class BitcoinFiveMinuteIndexPrice(Base):
    __tablename__ = 'bitcoin_five_minute_index_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)

class BitcoinFiveMinuteMarkPrice(Base):
    __tablename__ = 'bitcoin_five_minute_mark_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)

class BitcoinFiveMinutePremiumPrice(Base):
    __tablename__ = 'bitcoin_five_minute_premium_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)







class BitcoinFifteenMinuteIndexPrice(Base):
    __tablename__ = 'bitcoin_fifteen_minute_index_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)

class BitcoinFifteenMinuteMarkPrice(Base):
    __tablename__ = 'bitcoin_fifteen_minute_mark_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)

class BitcoinFifteenMinutePremiumPrice(Base):
    __tablename__ = 'bitcoin_fifteen_minute_premium_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)











class BitcoinThirtyMinuteIndexPrice(Base):
    __tablename__ = 'bitcoin_thirty_minute_index_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)

class BitcoinThirtyMinuteMarkPrice(Base):
    __tablename__ = 'bitcoin_thirty_minute_mark_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)

class BitcoinThirtyMinutePremiumPrice(Base):
    __tablename__ = 'bitcoin_thirty_minute_premium_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)












class BitcoinOneHourIndexPrice(Base):
    __tablename__ = 'bitcoin_one_hour_index_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)

class BitcoinOneHourMarkPrice(Base):
    __tablename__ = 'bitcoin_one_hour_mark_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)

class BitcoinOneHourPremiumPrice(Base):
    __tablename__ = 'bitcoin_one_hour_premium_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)










class BitcoinFourHourIndexPrice(Base):
    __tablename__ = 'bitcoin_four_hour_index_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)

class BitcoinFourHourMarkPrice(Base):
    __tablename__ = 'bitcoin_four_hour_mark_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)

class BitcoinFourHourPremiumPrice(Base):
    __tablename__ = 'bitcoin_four_hour_premium_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)








class BitcoinSixHourIndexPrice(Base):
    __tablename__ = 'bitcoin_six_hour_index_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)

class BitcoinSixHourMarkPrice(Base):
    __tablename__ = 'bitcoin_six_hour_mark_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)

class BitcoinSixHourPremiumPrice(Base):
    __tablename__ = 'bitcoin_six_hour_premium_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)







class BitcoinTwelveHourIndexPrice(Base):
    __tablename__ = 'bitcoin_twelve_hour_index_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)

class BitcoinTwelveHourMarkPrice(Base):
    __tablename__ = 'bitcoin_twelve_hour_mark_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)

class BitcoinTwelveHourPremiumPrice(Base):
    __tablename__ = 'bitcoin_twelve_hour_premium_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)







class BitcoinOneDayIndexPrice(Base):
    __tablename__ = 'bitcoin_one_day_index_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)

class BitcoinOneDayMarkPrice(Base):
    __tablename__ = 'bitcoin_one_day_mark_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)

class BitcoinOneDayPremiumPrice(Base):
    __tablename__ = 'bitcoin_one_day_premium_prices'

    id = Column(BigInteger, primary_key=True, index=True)
    open_time = Column(BigInteger, nullable=False)
    open_price = Column(Float(precision=8), nullable=False)
    high_price = Column(Float(precision=8), nullable=False)
    low_price = Column(Float(precision=8), nullable=False)
    close_price = Column(Float(precision=8), nullable=False)
    close_time = Column(BigInteger, nullable=False)





