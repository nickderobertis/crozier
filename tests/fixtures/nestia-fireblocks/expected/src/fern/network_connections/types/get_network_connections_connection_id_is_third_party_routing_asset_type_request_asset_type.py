

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeRequestAssetType(enum.StrEnum):
    CRYPTO = "CRYPTO"
    SIGNET = "SIGNET"
    SEN = "SEN"
    SIGNET_TEST = "SIGNET_TEST"
    SEN_TEST = "SEN_TEST"

    def visit(
        self,
        crypto: typing.Callable[[], T_Result],
        signet: typing.Callable[[], T_Result],
        sen: typing.Callable[[], T_Result],
        signet_test: typing.Callable[[], T_Result],
        sen_test: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeRequestAssetType.CRYPTO:
            return crypto()
        if self is GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeRequestAssetType.SIGNET:
            return signet()
        if self is GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeRequestAssetType.SEN:
            return sen()
        if self is GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeRequestAssetType.SIGNET_TEST:
            return signet_test()
        if self is GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeRequestAssetType.SEN_TEST:
            return sen_test()
