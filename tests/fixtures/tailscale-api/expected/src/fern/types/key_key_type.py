

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KeyKeyType(enum.StrEnum):
    """
    The type of key. Can be one of "auth", "client", "federated", or "api".
    - "auth" refers to machine auth keys.
    - "client" refers to OAuth clients.
    - "federated" refers to federated identities.
    - "api" refers to personal API access tokens or tokens generated using an OAuth client or federated identity.
    """

    AUTH = "auth"
    CLIENT = "client"
    API = "api"
    FEDERATED = "federated"

    def visit(
        self,
        auth: typing.Callable[[], T_Result],
        client: typing.Callable[[], T_Result],
        api: typing.Callable[[], T_Result],
        federated: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KeyKeyType.AUTH:
            return auth()
        if self is KeyKeyType.CLIENT:
            return client()
        if self is KeyKeyType.API:
            return api()
        if self is KeyKeyType.FEDERATED:
            return federated()
