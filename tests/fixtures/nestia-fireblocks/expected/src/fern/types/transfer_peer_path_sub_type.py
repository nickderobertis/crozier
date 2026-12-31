

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TransferPeerPathSubType(enum.StrEnum):
    BINANCE = "BINANCE"
    BINANCEUS = "BINANCEUS"
    BITFINEX = "BITFINEX"
    BITHUMB = "BITHUMB"
    BITMEX = "BITMEX"
    BITSO = "BITSO"
    BITSTAMP = "BITSTAMP"
    BITTREX = "BITTREX"
    BLINC = "BLINC"
    BYBIT = "BYBIT"
    CIRCLE = "CIRCLE"
    COINBASEEXCHANGE = "COINBASEEXCHANGE"
    COINBASEPRO = "COINBASEPRO"
    COINMETRO = "COINMETRO"
    COINSPRO = "COINSPRO"
    CRYPTOCOM = "CRYPTOCOM"
    DERIBIT = "DERIBIT"
    GEMINI = "GEMINI"
    HITBTC = "HITBTC"
    HUOBI = "HUOBI"
    INDEPENDENTRESERVE = "INDEPENDENTRESERVE"
    KORBIT = "KORBIT"
    KRAKEN = "KRAKEN"
    KRAKENINTL = "KRAKENINTL"
    KUCOIN = "KUCOIN"
    LIQUID = "LIQUID"
    OKCOIN = "OKCOIN"
    OKEX = "OKEX"
    PAXOS = "PAXOS"
    POLONIEX = "POLONIEX"
    EXTERNAL = "External"
    INTERNAL = "Internal"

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
        blinc: typing.Callable[[], T_Result],
        bybit: typing.Callable[[], T_Result],
        circle: typing.Callable[[], T_Result],
        coinbaseexchange: typing.Callable[[], T_Result],
        coinbasepro: typing.Callable[[], T_Result],
        coinmetro: typing.Callable[[], T_Result],
        coinspro: typing.Callable[[], T_Result],
        cryptocom: typing.Callable[[], T_Result],
        deribit: typing.Callable[[], T_Result],
        gemini: typing.Callable[[], T_Result],
        hitbtc: typing.Callable[[], T_Result],
        huobi: typing.Callable[[], T_Result],
        independentreserve: typing.Callable[[], T_Result],
        korbit: typing.Callable[[], T_Result],
        kraken: typing.Callable[[], T_Result],
        krakenintl: typing.Callable[[], T_Result],
        kucoin: typing.Callable[[], T_Result],
        liquid: typing.Callable[[], T_Result],
        okcoin: typing.Callable[[], T_Result],
        okex: typing.Callable[[], T_Result],
        paxos: typing.Callable[[], T_Result],
        poloniex: typing.Callable[[], T_Result],
        external: typing.Callable[[], T_Result],
        internal: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TransferPeerPathSubType.BINANCE:
            return binance()
        if self is TransferPeerPathSubType.BINANCEUS:
            return binanceus()
        if self is TransferPeerPathSubType.BITFINEX:
            return bitfinex()
        if self is TransferPeerPathSubType.BITHUMB:
            return bithumb()
        if self is TransferPeerPathSubType.BITMEX:
            return bitmex()
        if self is TransferPeerPathSubType.BITSO:
            return bitso()
        if self is TransferPeerPathSubType.BITSTAMP:
            return bitstamp()
        if self is TransferPeerPathSubType.BITTREX:
            return bittrex()
        if self is TransferPeerPathSubType.BLINC:
            return blinc()
        if self is TransferPeerPathSubType.BYBIT:
            return bybit()
        if self is TransferPeerPathSubType.CIRCLE:
            return circle()
        if self is TransferPeerPathSubType.COINBASEEXCHANGE:
            return coinbaseexchange()
        if self is TransferPeerPathSubType.COINBASEPRO:
            return coinbasepro()
        if self is TransferPeerPathSubType.COINMETRO:
            return coinmetro()
        if self is TransferPeerPathSubType.COINSPRO:
            return coinspro()
        if self is TransferPeerPathSubType.CRYPTOCOM:
            return cryptocom()
        if self is TransferPeerPathSubType.DERIBIT:
            return deribit()
        if self is TransferPeerPathSubType.GEMINI:
            return gemini()
        if self is TransferPeerPathSubType.HITBTC:
            return hitbtc()
        if self is TransferPeerPathSubType.HUOBI:
            return huobi()
        if self is TransferPeerPathSubType.INDEPENDENTRESERVE:
            return independentreserve()
        if self is TransferPeerPathSubType.KORBIT:
            return korbit()
        if self is TransferPeerPathSubType.KRAKEN:
            return kraken()
        if self is TransferPeerPathSubType.KRAKENINTL:
            return krakenintl()
        if self is TransferPeerPathSubType.KUCOIN:
            return kucoin()
        if self is TransferPeerPathSubType.LIQUID:
            return liquid()
        if self is TransferPeerPathSubType.OKCOIN:
            return okcoin()
        if self is TransferPeerPathSubType.OKEX:
            return okex()
        if self is TransferPeerPathSubType.PAXOS:
            return paxos()
        if self is TransferPeerPathSubType.POLONIEX:
            return poloniex()
        if self is TransferPeerPathSubType.EXTERNAL:
            return external()
        if self is TransferPeerPathSubType.INTERNAL:
            return internal()
