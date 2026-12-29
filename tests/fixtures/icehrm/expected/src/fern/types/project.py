

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .project_status import ProjectStatus


class Project(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    client: typing.Optional[int] = None
    details: typing.Optional[str] = None
    status: typing.Optional[ProjectStatus] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
