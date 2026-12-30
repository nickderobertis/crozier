

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .break_configuration import BreakConfiguration


class BreakConfigurationsForDate(UniversalBaseModel):
    date: typing.Optional[str] = None
    break_configurations: typing.Optional[typing.List[BreakConfiguration]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
