

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PluginParameter(UniversalBaseModel):
    id: str
    name: str
    label: typing.Optional[str] = None
    type: typing.Optional[str] = None
    min_value: typing.Optional[float] = None
    max_value: typing.Optional[float] = None
    step_size: typing.Optional[float] = None
    valid_values: typing.Optional[typing.List[str]] = None
    string_value: typing.Optional[str] = None
    raw_value: typing.Optional[float] = None
    default_raw_value: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
