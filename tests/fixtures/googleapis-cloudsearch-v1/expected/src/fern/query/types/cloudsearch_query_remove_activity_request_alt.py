

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CloudsearchQueryRemoveActivityRequestAlt(enum.StrEnum):
    JSON = "json"
    MEDIA = "media"
    PROTO = "proto"

    def visit(
        self,
        json: typing.Callable[[], T_Result],
        media: typing.Callable[[], T_Result],
        proto: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CloudsearchQueryRemoveActivityRequestAlt.JSON:
            return json()
        if self is CloudsearchQueryRemoveActivityRequestAlt.MEDIA:
            return media()
        if self is CloudsearchQueryRemoveActivityRequestAlt.PROTO:
            return proto()
