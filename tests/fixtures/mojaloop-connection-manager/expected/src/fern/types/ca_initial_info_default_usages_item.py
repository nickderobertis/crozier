

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CaInitialInfoDefaultUsagesItem(enum.StrEnum):
    SIGNING = "signing"
    KEY_ENCIPHERMENT = "key encipherment"
    SERVER_AUTH = "server auth"
    CLIENT_AUTH = "client auth"

    def visit(
        self,
        signing: typing.Callable[[], T_Result],
        key_encipherment: typing.Callable[[], T_Result],
        server_auth: typing.Callable[[], T_Result],
        client_auth: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CaInitialInfoDefaultUsagesItem.SIGNING:
            return signing()
        if self is CaInitialInfoDefaultUsagesItem.KEY_ENCIPHERMENT:
            return key_encipherment()
        if self is CaInitialInfoDefaultUsagesItem.SERVER_AUTH:
            return server_auth()
        if self is CaInitialInfoDefaultUsagesItem.CLIENT_AUTH:
            return client_auth()
