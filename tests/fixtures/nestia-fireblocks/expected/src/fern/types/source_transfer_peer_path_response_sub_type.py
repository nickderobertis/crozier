

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SourceTransferPeerPathResponseSubType(enum.StrEnum):
    """
    In case the type is set to `EXCHANGE_ACCOUNT` or `FIAT_ACCOUNT`, the specific exchange vendor name or fiat vendor name. In case the type is set to `INTERNAL_WALLET` or `EXTERNAL_WALLET`, the subType is set to `Internal` or `External`.
    """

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
        if self is SourceTransferPeerPathResponseSubType.BINANCE:
            return binance()
        if self is SourceTransferPeerPathResponseSubType.BINANCEUS:
            return binanceus()
        if self is SourceTransferPeerPathResponseSubType.BITFINEX:
            return bitfinex()
        if self is SourceTransferPeerPathResponseSubType.BITHUMB:
            return bithumb()
        if self is SourceTransferPeerPathResponseSubType.BITMEX:
            return bitmex()
        if self is SourceTransferPeerPathResponseSubType.BITSO:
            return bitso()
        if self is SourceTransferPeerPathResponseSubType.BITSTAMP:
            return bitstamp()
        if self is SourceTransferPeerPathResponseSubType.BITTREX:
            return bittrex()
        if self is SourceTransferPeerPathResponseSubType.BLINC:
            return blinc()
        if self is SourceTransferPeerPathResponseSubType.BYBIT:
            return bybit()
        if self is SourceTransferPeerPathResponseSubType.CIRCLE:
            return circle()
        if self is SourceTransferPeerPathResponseSubType.COINBASEEXCHANGE:
            return coinbaseexchange()
        if self is SourceTransferPeerPathResponseSubType.COINBASEPRO:
            return coinbasepro()
        if self is SourceTransferPeerPathResponseSubType.COINMETRO:
            return coinmetro()
        if self is SourceTransferPeerPathResponseSubType.COINSPRO:
            return coinspro()
        if self is SourceTransferPeerPathResponseSubType.CRYPTOCOM:
            return cryptocom()
        if self is SourceTransferPeerPathResponseSubType.DERIBIT:
            return deribit()
        if self is SourceTransferPeerPathResponseSubType.GEMINI:
            return gemini()
        if self is SourceTransferPeerPathResponseSubType.HITBTC:
            return hitbtc()
        if self is SourceTransferPeerPathResponseSubType.HUOBI:
            return huobi()
        if self is SourceTransferPeerPathResponseSubType.INDEPENDENTRESERVE:
            return independentreserve()
        if self is SourceTransferPeerPathResponseSubType.KORBIT:
            return korbit()
        if self is SourceTransferPeerPathResponseSubType.KRAKEN:
            return kraken()
        if self is SourceTransferPeerPathResponseSubType.KRAKENINTL:
            return krakenintl()
        if self is SourceTransferPeerPathResponseSubType.KUCOIN:
            return kucoin()
        if self is SourceTransferPeerPathResponseSubType.LIQUID:
            return liquid()
        if self is SourceTransferPeerPathResponseSubType.OKCOIN:
            return okcoin()
        if self is SourceTransferPeerPathResponseSubType.OKEX:
            return okex()
        if self is SourceTransferPeerPathResponseSubType.PAXOS:
            return paxos()
        if self is SourceTransferPeerPathResponseSubType.POLONIEX:
            return poloniex()
        if self is SourceTransferPeerPathResponseSubType.EXTERNAL:
            return external()
        if self is SourceTransferPeerPathResponseSubType.INTERNAL:
            return internal()
