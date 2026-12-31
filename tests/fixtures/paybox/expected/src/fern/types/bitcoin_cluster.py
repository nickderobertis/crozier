

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BitcoinCluster(enum.StrEnum):
    MAINNET = "mainnet"
    TESTNET = "testnet"
    REGTEST = "regtest"

    def visit(
        self,
        mainnet: typing.Callable[[], T_Result],
        testnet: typing.Callable[[], T_Result],
        regtest: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BitcoinCluster.MAINNET:
            return mainnet()
        if self is BitcoinCluster.TESTNET:
            return testnet()
        if self is BitcoinCluster.REGTEST:
            return regtest()
