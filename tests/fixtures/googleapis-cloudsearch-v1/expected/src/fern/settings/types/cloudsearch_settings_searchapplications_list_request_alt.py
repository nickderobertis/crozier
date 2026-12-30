

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CloudsearchSettingsSearchapplicationsListRequestAlt(enum.StrEnum):
    JSON = "json"
    MEDIA = "media"
    PROTO = "proto"

    def visit(
        self,
        json: typing.Callable[[], T_Result],
        media: typing.Callable[[], T_Result],
        proto: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CloudsearchSettingsSearchapplicationsListRequestAlt.JSON:
            return json()
        if self is CloudsearchSettingsSearchapplicationsListRequestAlt.MEDIA:
            return media()
        if self is CloudsearchSettingsSearchapplicationsListRequestAlt.PROTO:
            return proto()
