

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.project import Project


class ListProjectsResponse(UniversalBaseModel):
    items: typing.List[Project]
    next_cursor: typing.Optional[str] = pydantic.Field(default=None)
    """
    Present when another page may follow.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
