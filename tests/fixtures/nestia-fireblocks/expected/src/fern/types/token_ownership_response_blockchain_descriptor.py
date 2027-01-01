

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TokenOwnershipResponseBlockchainDescriptor(enum.StrEnum):
    ETH = "ETH"
    ETH_TEST3 = "ETH_TEST3"
    POLYGON = "POLYGON"
    POLYGON_TEST_MUMBAI = "POLYGON_TEST_MUMBAI"

    def visit(
        self,
        eth: typing.Callable[[], T_Result],
        eth_test3: typing.Callable[[], T_Result],
        polygon: typing.Callable[[], T_Result],
        polygon_test_mumbai: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TokenOwnershipResponseBlockchainDescriptor.ETH:
            return eth()
        if self is TokenOwnershipResponseBlockchainDescriptor.ETH_TEST3:
            return eth_test3()
        if self is TokenOwnershipResponseBlockchainDescriptor.POLYGON:
            return polygon()
        if self is TokenOwnershipResponseBlockchainDescriptor.POLYGON_TEST_MUMBAI:
            return polygon_test_mumbai()
