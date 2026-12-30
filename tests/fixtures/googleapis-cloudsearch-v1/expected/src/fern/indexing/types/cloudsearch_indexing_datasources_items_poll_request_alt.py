

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CloudsearchIndexingDatasourcesItemsPollRequestAlt(enum.StrEnum):
    JSON = "json"
    MEDIA = "media"
    PROTO = "proto"

    def visit(
        self,
        json: typing.Callable[[], T_Result],
        media: typing.Callable[[], T_Result],
        proto: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CloudsearchIndexingDatasourcesItemsPollRequestAlt.JSON:
            return json()
        if self is CloudsearchIndexingDatasourcesItemsPollRequestAlt.MEDIA:
            return media()
        if self is CloudsearchIndexingDatasourcesItemsPollRequestAlt.PROTO:
            return proto()
