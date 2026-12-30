

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MetricLatencyModel(UniversalBaseModel):
    name: typing.Optional[str] = None
    count: typing.Optional[int] = None
    sum: typing.Optional[float] = None
    average: typing.Optional[float] = None
    max: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
