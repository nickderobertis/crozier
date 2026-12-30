

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GoogleCloudContentwarehouseV1EnumValue(UniversalBaseModel):
    """
    Represents the string value of the enum field.
    """

    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    String value of the enum field. This must match defined set of enums in document schema using EnumTypeOptions.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
