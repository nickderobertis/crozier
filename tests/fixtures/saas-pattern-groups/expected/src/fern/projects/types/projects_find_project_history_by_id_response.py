

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .projects_find_project_history_by_id_response_changes_item import ProjectsFindProjectHistoryByIdResponseChangesItem


class ProjectsFindProjectHistoryByIdResponse(UniversalBaseModel):
    id: str
    changes: typing.List[ProjectsFindProjectHistoryByIdResponseChangesItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
