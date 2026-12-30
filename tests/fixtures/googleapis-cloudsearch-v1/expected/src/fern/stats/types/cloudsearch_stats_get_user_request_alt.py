

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CloudsearchStatsGetUserRequestAlt(enum.StrEnum):
    JSON = "json"
    MEDIA = "media"
    PROTO = "proto"

    def visit(
        self,
        json: typing.Callable[[], T_Result],
        media: typing.Callable[[], T_Result],
        proto: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CloudsearchStatsGetUserRequestAlt.JSON:
            return json()
        if self is CloudsearchStatsGetUserRequestAlt.MEDIA:
            return media()
        if self is CloudsearchStatsGetUserRequestAlt.PROTO:
            return proto()
