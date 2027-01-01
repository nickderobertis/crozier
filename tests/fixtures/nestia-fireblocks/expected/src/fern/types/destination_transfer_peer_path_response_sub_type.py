

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DestinationTransferPeerPathResponseSubType(enum.StrEnum):
    """
    In case the type is set to `EXCHANGE_ACCOUNT` or `FIAT_ACCOUNT`, the specific exchange vendor name or fiat vendor name.In case the type is set to `INTERNAL_WALLET` or `EXTERNAL_WALLET`, the subType is set to `Internal` or `External`.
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
        if self is DestinationTransferPeerPathResponseSubType.BINANCE:
            return binance()
        if self is DestinationTransferPeerPathResponseSubType.BINANCEUS:
            return binanceus()
        if self is DestinationTransferPeerPathResponseSubType.BITFINEX:
            return bitfinex()
        if self is DestinationTransferPeerPathResponseSubType.BITHUMB:
            return bithumb()
        if self is DestinationTransferPeerPathResponseSubType.BITMEX:
            return bitmex()
        if self is DestinationTransferPeerPathResponseSubType.BITSO:
            return bitso()
        if self is DestinationTransferPeerPathResponseSubType.BITSTAMP:
            return bitstamp()
        if self is DestinationTransferPeerPathResponseSubType.BITTREX:
            return bittrex()
        if self is DestinationTransferPeerPathResponseSubType.BLINC:
            return blinc()
        if self is DestinationTransferPeerPathResponseSubType.BYBIT:
            return bybit()
        if self is DestinationTransferPeerPathResponseSubType.CIRCLE:
            return circle()
        if self is DestinationTransferPeerPathResponseSubType.COINBASEEXCHANGE:
            return coinbaseexchange()
        if self is DestinationTransferPeerPathResponseSubType.COINBASEPRO:
            return coinbasepro()
        if self is DestinationTransferPeerPathResponseSubType.COINMETRO:
            return coinmetro()
        if self is DestinationTransferPeerPathResponseSubType.COINSPRO:
            return coinspro()
        if self is DestinationTransferPeerPathResponseSubType.CRYPTOCOM:
            return cryptocom()
        if self is DestinationTransferPeerPathResponseSubType.DERIBIT:
            return deribit()
        if self is DestinationTransferPeerPathResponseSubType.GEMINI:
            return gemini()
        if self is DestinationTransferPeerPathResponseSubType.HITBTC:
            return hitbtc()
        if self is DestinationTransferPeerPathResponseSubType.HUOBI:
            return huobi()
        if self is DestinationTransferPeerPathResponseSubType.INDEPENDENTRESERVE:
            return independentreserve()
        if self is DestinationTransferPeerPathResponseSubType.KORBIT:
            return korbit()
        if self is DestinationTransferPeerPathResponseSubType.KRAKEN:
            return kraken()
        if self is DestinationTransferPeerPathResponseSubType.KRAKENINTL:
            return krakenintl()
        if self is DestinationTransferPeerPathResponseSubType.KUCOIN:
            return kucoin()
        if self is DestinationTransferPeerPathResponseSubType.LIQUID:
            return liquid()
        if self is DestinationTransferPeerPathResponseSubType.OKCOIN:
            return okcoin()
        if self is DestinationTransferPeerPathResponseSubType.OKEX:
            return okex()
        if self is DestinationTransferPeerPathResponseSubType.PAXOS:
            return paxos()
        if self is DestinationTransferPeerPathResponseSubType.POLONIEX:
            return poloniex()
        if self is DestinationTransferPeerPathResponseSubType.EXTERNAL:
            return external()
        if self is DestinationTransferPeerPathResponseSubType.INTERNAL:
            return internal()
