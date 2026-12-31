

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EthCluster(enum.StrEnum):
    MAINNET = "mainnet"
    ROPSTEN = "ropsten"
    RINKEBY = "rinkeby"
    GOERLI = "goerli"
    KOVAN = "kovan"
    SEPOLIA = "sepolia"

    def visit(
        self,
        mainnet: typing.Callable[[], T_Result],
        ropsten: typing.Callable[[], T_Result],
        rinkeby: typing.Callable[[], T_Result],
        goerli: typing.Callable[[], T_Result],
        kovan: typing.Callable[[], T_Result],
        sepolia: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EthCluster.MAINNET:
            return mainnet()
        if self is EthCluster.ROPSTEN:
            return ropsten()
        if self is EthCluster.RINKEBY:
            return rinkeby()
        if self is EthCluster.GOERLI:
            return goerli()
        if self is EthCluster.KOVAN:
            return kovan()
        if self is EthCluster.SEPOLIA:
            return sepolia()
