

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CloudsearchSettingsSearchapplicationsPatchRequestAlt(enum.StrEnum):
    JSON = "json"
    MEDIA = "media"
    PROTO = "proto"

    def visit(
        self,
        json: typing.Callable[[], T_Result],
        media: typing.Callable[[], T_Result],
        proto: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CloudsearchSettingsSearchapplicationsPatchRequestAlt.JSON:
            return json()
        if self is CloudsearchSettingsSearchapplicationsPatchRequestAlt.MEDIA:
            return media()
        if self is CloudsearchSettingsSearchapplicationsPatchRequestAlt.PROTO:
            return proto()
