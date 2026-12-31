

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StoreAppAuthorType(enum.StrEnum):
    """
    Type of the author of the app

    - `official`: The app is contributed by the app owner, i.e. `author`` and `developer`` are the same.
    - `by_dappsteros`: The app is contributed by DappsterOS team, i.e. `author` is `DappsterOS Team`
    - `community`: The app is contributed by the community, i.e. any app that is not `official` or `by_dappsteros`
    """

    OFFICIAL = "official"
    BY_DAPPSTER_OS = "by_dappsteros"
    COMMUNITY = "community"
    UNKNOWN = "unknown"

    def visit(
        self,
        official: typing.Callable[[], T_Result],
        by_dappster_os: typing.Callable[[], T_Result],
        community: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StoreAppAuthorType.OFFICIAL:
            return official()
        if self is StoreAppAuthorType.BY_DAPPSTER_OS:
            return by_dappster_os()
        if self is StoreAppAuthorType.COMMUNITY:
            return community()
        if self is StoreAppAuthorType.UNKNOWN:
            return unknown()
