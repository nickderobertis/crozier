

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.project import Project
from .get_projects_id_time_stats_response_summary import GetProjectsIdTimeStatsResponseSummary


class GetProjectsIdTimeStatsResponse(UniversalBaseModel):
    project: typing.Optional[Project] = None
    summary: typing.Optional[GetProjectsIdTimeStatsResponseSummary] = None
    employee_breakdown: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None
    monthly_breakdown: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
