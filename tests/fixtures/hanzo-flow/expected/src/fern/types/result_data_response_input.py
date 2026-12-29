

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .log_input import LogInput
from .output_value import OutputValue


class ResultDataResponseInput(UniversalBaseModel):
    results: typing.Optional[typing.Any] = None
    outputs: typing.Optional[typing.Dict[str, OutputValue]] = None
    logs: typing.Optional[typing.Dict[str, typing.List[LogInput]]] = None
    message: typing.Optional[typing.Any] = None
    artifacts: typing.Optional[typing.Any] = None
    timedelta: typing.Optional[float] = None
    duration: typing.Optional[str] = None
    used_frozen_result: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
