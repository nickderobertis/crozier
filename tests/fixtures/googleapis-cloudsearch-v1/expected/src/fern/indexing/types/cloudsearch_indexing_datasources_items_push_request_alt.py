

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CloudsearchIndexingDatasourcesItemsPushRequestAlt(enum.StrEnum):
    JSON = "json"
    MEDIA = "media"
    PROTO = "proto"

    def visit(
        self,
        json: typing.Callable[[], T_Result],
        media: typing.Callable[[], T_Result],
        proto: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CloudsearchIndexingDatasourcesItemsPushRequestAlt.JSON:
            return json()
        if self is CloudsearchIndexingDatasourcesItemsPushRequestAlt.MEDIA:
            return media()
        if self is CloudsearchIndexingDatasourcesItemsPushRequestAlt.PROTO:
            return proto()
