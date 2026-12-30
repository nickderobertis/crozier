

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ReleaseQueueDetail(UniversalBaseModel):
    id: typing.Optional[int] = None
    round_id: typing.Optional[str] = None
    ordering: typing.Optional[int] = None
    name: typing.Optional[str] = None
    enabled: typing.Optional[bool] = None
    populated: typing.Optional[bool] = None
    length: typing.Optional[int] = None
    unheld_length: typing.Optional[int] = None
    comment: typing.Optional[str] = None
    project_selector: typing.Optional[str] = None
    projects_target: typing.Optional[int] = None
    pages_target: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
