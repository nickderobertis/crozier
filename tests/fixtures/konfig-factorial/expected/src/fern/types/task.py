

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Task(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    content: typing.Optional[str] = None
    due_on: typing.Optional[str] = None
    assignee_ids: typing.Optional[typing.List[int]] = None
    completed_at: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
