

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class MlProjectsLocationsStudiesTrialsCompleteRequestAlt(enum.StrEnum):
    JSON = "json"
    MEDIA = "media"
    PROTO = "proto"

    def visit(
        self,
        json: typing.Callable[[], T_Result],
        media: typing.Callable[[], T_Result],
        proto: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MlProjectsLocationsStudiesTrialsCompleteRequestAlt.JSON:
            return json()
        if self is MlProjectsLocationsStudiesTrialsCompleteRequestAlt.MEDIA:
            return media()
        if self is MlProjectsLocationsStudiesTrialsCompleteRequestAlt.PROTO:
            return proto()
