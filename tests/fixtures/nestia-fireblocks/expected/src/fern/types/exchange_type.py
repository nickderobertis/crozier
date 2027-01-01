

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExchangeType(enum.StrEnum):
    BINANCE = "BINANCE"
    BINANCEUS = "BINANCEUS"
    BITFINEX = "BITFINEX"
    BITHUMB = "BITHUMB"
    BITMEX = "BITMEX"
    BITSO = "BITSO"
    BITSTAMP = "BITSTAMP"
    BITTREX = "BITTREX"
    CIRCLE = "CIRCLE"
    COINBASEPRO = "COINBASEPRO"
    COINMETRO = "COINMETRO"
    COINSPRO = "COINSPRO"
    CRYPTOCOM = "CRYPTOCOM"
    DERIBIT = "DERIBIT"
    FTX = "FTX"
    FIXUS = "FIXUS"
    GEMINI = "GEMINI"
    HITBTC = "HITBTC"
    HUOBI = "HUOBI"
    KORBIT = "KORBIT"
    KRAKEN = "KRAKEN"
    LIQUID = "LIQUID"
    POLONIEX = "POLONIEX"
    OKCOIN = "OKCOIN"
    OKEX = "OKEX"
    SEEDCX = "SEEDCX"

    def visit(
        self,
        binance: typing.Callable[[], T_Result],
        binanceus: typing.Callable[[], T_Result],
        bitfinex: typing.Callable[[], T_Result],
        bithumb: typing.Callable[[], T_Result],
        bitmex: typing.Callable[[], T_Result],
        bitso: typing.Callable[[], T_Result],
        bitstamp: typing.Callable[[], T_Result],
        bittrex: typing.Callable[[], T_Result],
        circle: typing.Callable[[], T_Result],
        coinbasepro: typing.Callable[[], T_Result],
        coinmetro: typing.Callable[[], T_Result],
        coinspro: typing.Callable[[], T_Result],
        cryptocom: typing.Callable[[], T_Result],
        deribit: typing.Callable[[], T_Result],
        ftx: typing.Callable[[], T_Result],
        fixus: typing.Callable[[], T_Result],
        gemini: typing.Callable[[], T_Result],
        hitbtc: typing.Callable[[], T_Result],
        huobi: typing.Callable[[], T_Result],
        korbit: typing.Callable[[], T_Result],
        kraken: typing.Callable[[], T_Result],
        liquid: typing.Callable[[], T_Result],
        poloniex: typing.Callable[[], T_Result],
        okcoin: typing.Callable[[], T_Result],
        okex: typing.Callable[[], T_Result],
        seedcx: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExchangeType.BINANCE:
            return binance()
        if self is ExchangeType.BINANCEUS:
            return binanceus()
        if self is ExchangeType.BITFINEX:
            return bitfinex()
        if self is ExchangeType.BITHUMB:
            return bithumb()
        if self is ExchangeType.BITMEX:
            return bitmex()
        if self is ExchangeType.BITSO:
            return bitso()
        if self is ExchangeType.BITSTAMP:
            return bitstamp()
        if self is ExchangeType.BITTREX:
            return bittrex()
        if self is ExchangeType.CIRCLE:
            return circle()
        if self is ExchangeType.COINBASEPRO:
            return coinbasepro()
        if self is ExchangeType.COINMETRO:
            return coinmetro()
        if self is ExchangeType.COINSPRO:
            return coinspro()
        if self is ExchangeType.CRYPTOCOM:
            return cryptocom()
        if self is ExchangeType.DERIBIT:
            return deribit()
        if self is ExchangeType.FTX:
            return ftx()
        if self is ExchangeType.FIXUS:
            return fixus()
        if self is ExchangeType.GEMINI:
            return gemini()
        if self is ExchangeType.HITBTC:
            return hitbtc()
        if self is ExchangeType.HUOBI:
            return huobi()
        if self is ExchangeType.KORBIT:
            return korbit()
        if self is ExchangeType.KRAKEN:
            return kraken()
        if self is ExchangeType.LIQUID:
            return liquid()
        if self is ExchangeType.POLONIEX:
            return poloniex()
        if self is ExchangeType.OKCOIN:
            return okcoin()
        if self is ExchangeType.OKEX:
            return okex()
        if self is ExchangeType.SEEDCX:
            return seedcx()
