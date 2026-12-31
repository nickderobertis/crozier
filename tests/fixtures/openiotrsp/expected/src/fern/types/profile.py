

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Profile(UniversalBaseModel):
    iccid: str
    is_enabled: typing_extensions.Annotated[bool, FieldMetadata(alias="isEnabled"), pydantic.Field(alias="isEnabled")]
    is_fallback: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isFallback"), pydantic.Field(alias="isFallback")
    ]
    smdp_address: typing_extensions.Annotated[
        str, FieldMetadata(alias="smdpAddress"), pydantic.Field(alias="smdpAddress")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
