

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .pa_localized_text import PaLocalizedText
from .pa_parameter_group import PaParameterGroup


class PaParameter(UniversalBaseModel):
    default: float
    description: PaLocalizedText
    group: typing.Optional[PaParameterGroup] = None
    integer: typing.Optional[bool] = None
    key: str
    label: PaLocalizedText
    logarithmic: typing.Optional[bool] = None
    maximum: float
    minimum: float
    step: float
    symbol: str
    symbol_latex: typing.Optional[str] = None
    unit: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
