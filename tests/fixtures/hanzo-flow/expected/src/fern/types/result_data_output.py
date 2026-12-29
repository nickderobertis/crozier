

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .chat_output_response import ChatOutputResponse


class ResultDataOutput(UniversalBaseModel):
    results: typing.Optional[typing.Any] = None
    artifacts: typing.Optional[typing.Any] = None
    outputs: typing.Optional[typing.Dict[str, typing.Any]] = None
    logs: typing.Optional[typing.Dict[str, typing.Any]] = None
    messages: typing.Optional[typing.List[ChatOutputResponse]] = None
    timedelta: typing.Optional[float] = None
    duration: typing.Optional[str] = None
    component_display_name: typing.Optional[str] = None
    component_id: typing.Optional[str] = None
    used_frozen_result: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
