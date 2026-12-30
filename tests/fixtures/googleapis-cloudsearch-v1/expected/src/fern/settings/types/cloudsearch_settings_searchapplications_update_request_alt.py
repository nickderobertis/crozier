

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CloudsearchSettingsSearchapplicationsUpdateRequestAlt(enum.StrEnum):
    JSON = "json"
    MEDIA = "media"
    PROTO = "proto"

    def visit(
        self,
        json: typing.Callable[[], T_Result],
        media: typing.Callable[[], T_Result],
        proto: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CloudsearchSettingsSearchapplicationsUpdateRequestAlt.JSON:
            return json()
        if self is CloudsearchSettingsSearchapplicationsUpdateRequestAlt.MEDIA:
            return media()
        if self is CloudsearchSettingsSearchapplicationsUpdateRequestAlt.PROTO:
            return proto()
