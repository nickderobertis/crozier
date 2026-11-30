

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .label import Label
from .log_state import LogState
from .reading import Reading


class Log(UniversalBaseModel):
    name: str
    state: typing.Optional[LogState] = None
    reading: typing.Optional[Reading] = None
    label: typing.Optional[Label] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
