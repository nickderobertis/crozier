

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class MlProjectsModelsVersionsSetDefaultRequestAlt(enum.StrEnum):
    JSON = "json"
    MEDIA = "media"
    PROTO = "proto"

    def visit(
        self,
        json: typing.Callable[[], T_Result],
        media: typing.Callable[[], T_Result],
        proto: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MlProjectsModelsVersionsSetDefaultRequestAlt.JSON:
            return json()
        if self is MlProjectsModelsVersionsSetDefaultRequestAlt.MEDIA:
            return media()
        if self is MlProjectsModelsVersionsSetDefaultRequestAlt.PROTO:
            return proto()
