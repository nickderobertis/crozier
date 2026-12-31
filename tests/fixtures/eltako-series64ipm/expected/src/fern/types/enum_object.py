

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EnumObject(UniversalBaseModel):
    """
    Container for valid enum values to which the characteristic can be assigned.
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    A human readable string representation of the enumerated value.
    """

    value: typing.Optional[float] = pydantic.Field(default=None)
    """
    A numeric representation of the enumerated value.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
