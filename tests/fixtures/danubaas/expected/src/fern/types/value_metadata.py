

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ValueMetadata(UniversalBaseModel):
    """
    Source-specific JSON fields; key length 1–128 UTF-8 bytes. If minimum or maximum is present, both must be finite numbers in the observation unit with minimum <= value <= maximum.
    """

    minimum: typing.Optional[float] = pydantic.Field(default=None)
    """
    Measured lower bound in the observation unit
    """

    maximum: typing.Optional[float] = pydantic.Field(default=None)
    """
    Measured upper bound in the observation unit
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
