

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetQueuesQueueidProjectsResponseItem(UniversalBaseModel):
    projectid: typing.Optional[str] = None
    title: typing.Optional[str] = None
    author: typing.Optional[str] = None
    project_manager: typing.Optional[str] = None
    languages: typing.Optional[typing.List[str]] = None
    genre: typing.Optional[str] = None
    difficulty: typing.Optional[str] = None
    last_state_change_time: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
