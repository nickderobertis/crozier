

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class MlProjectsModelsVersionsListRequestAlt(enum.StrEnum):
    JSON = "json"
    MEDIA = "media"
    PROTO = "proto"

    def visit(
        self,
        json: typing.Callable[[], T_Result],
        media: typing.Callable[[], T_Result],
        proto: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MlProjectsModelsVersionsListRequestAlt.JSON:
            return json()
        if self is MlProjectsModelsVersionsListRequestAlt.MEDIA:
            return media()
        if self is MlProjectsModelsVersionsListRequestAlt.PROTO:
            return proto()
