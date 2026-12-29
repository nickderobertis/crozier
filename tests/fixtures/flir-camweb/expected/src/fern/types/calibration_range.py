

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CalibrationRange(UniversalBaseModel):
    id: typing.Optional[str] = None
    min: typing.Optional[float] = pydantic.Field(default=None)
    """
    Min temperetature calculated in this range (in *K)
    """

    max: typing.Optional[float] = pydantic.Field(default=None)
    """
    Max temperetature calculated in this range (in *K)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
