

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .execution_event import ExecutionEvent


class ExecutionResponseElementsItem(UniversalBaseModel):
    uid: typing.Optional[int] = None
    timestamp: typing.Optional[str] = None
    event: typing.Optional[ExecutionEvent] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
