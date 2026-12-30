

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreSourceTrustProtoLevel(enum.StrEnum):
    """
    The level of trust for the source of the observation.
    """

    UNKNOWN = "UNKNOWN"
    BLOCKED = "BLOCKED"
    NOT_TRUSTED = "NOT_TRUSTED"
    YP_FEEDS = "YP_FEEDS"
    TRUSTED = "TRUSTED"
    SUPER_TRUSTED = "SUPER_TRUSTED"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        blocked: typing.Callable[[], T_Result],
        not_trusted: typing.Callable[[], T_Result],
        yp_feeds: typing.Callable[[], T_Result],
        trusted: typing.Callable[[], T_Result],
        super_trusted: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreSourceTrustProtoLevel.UNKNOWN:
            return unknown()
        if self is GeostoreSourceTrustProtoLevel.BLOCKED:
            return blocked()
        if self is GeostoreSourceTrustProtoLevel.NOT_TRUSTED:
            return not_trusted()
        if self is GeostoreSourceTrustProtoLevel.YP_FEEDS:
            return yp_feeds()
        if self is GeostoreSourceTrustProtoLevel.TRUSTED:
            return trusted()
        if self is GeostoreSourceTrustProtoLevel.SUPER_TRUSTED:
            return super_trusted()
