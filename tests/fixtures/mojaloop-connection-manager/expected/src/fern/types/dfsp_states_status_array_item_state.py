

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DfspStatesStatusArrayItemState(enum.StrEnum):
    """
    The state identifier
    """

    PEER_JWS = "PEER_JWS"
    DFSP_JWS = "DFSP_JWS"
    DFSP_CA = "DFSP_CA"
    DFSP_SERVER_CERT = "DFSP_SERVER_CERT"
    DFSP_CLIENT_CERT = "DFSP_CLIENT_CERT"
    HUB_CA = "HUB_CA"
    HUB_CERT = "HUB_CERT"
    HUB_CLIENT_CERT = "HUB_CLIENT_CERT"
    ENDPOINT_CONFIG = "ENDPOINT_CONFIG"
    UPLOAD_PEER_JWS = "UPLOAD_PEER_JWS"

    def visit(
        self,
        peer_jws: typing.Callable[[], T_Result],
        dfsp_jws: typing.Callable[[], T_Result],
        dfsp_ca: typing.Callable[[], T_Result],
        dfsp_server_cert: typing.Callable[[], T_Result],
        dfsp_client_cert: typing.Callable[[], T_Result],
        hub_ca: typing.Callable[[], T_Result],
        hub_cert: typing.Callable[[], T_Result],
        hub_client_cert: typing.Callable[[], T_Result],
        endpoint_config: typing.Callable[[], T_Result],
        upload_peer_jws: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DfspStatesStatusArrayItemState.PEER_JWS:
            return peer_jws()
        if self is DfspStatesStatusArrayItemState.DFSP_JWS:
            return dfsp_jws()
        if self is DfspStatesStatusArrayItemState.DFSP_CA:
            return dfsp_ca()
        if self is DfspStatesStatusArrayItemState.DFSP_SERVER_CERT:
            return dfsp_server_cert()
        if self is DfspStatesStatusArrayItemState.DFSP_CLIENT_CERT:
            return dfsp_client_cert()
        if self is DfspStatesStatusArrayItemState.HUB_CA:
            return hub_ca()
        if self is DfspStatesStatusArrayItemState.HUB_CERT:
            return hub_cert()
        if self is DfspStatesStatusArrayItemState.HUB_CLIENT_CERT:
            return hub_client_cert()
        if self is DfspStatesStatusArrayItemState.ENDPOINT_CONFIG:
            return endpoint_config()
        if self is DfspStatesStatusArrayItemState.UPLOAD_PEER_JWS:
            return upload_peer_jws()
