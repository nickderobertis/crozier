

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Cluster(enum.StrEnum):
    DEVNET = "devnet"
    TESTNET = "testnet"
    MAINNET_BETA = "mainnet-beta"

    def visit(
        self,
        devnet: typing.Callable[[], T_Result],
        testnet: typing.Callable[[], T_Result],
        mainnet_beta: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Cluster.DEVNET:
            return devnet()
        if self is Cluster.TESTNET:
            return testnet()
        if self is Cluster.MAINNET_BETA:
            return mainnet_beta()
