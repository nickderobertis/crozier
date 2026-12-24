

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ThresholdWithFallback(UniversalBaseModel):
    min: typing.Optional[float] = None
    max: typing.Optional[float] = None
    fallback_field: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="fallbackField"), pydantic.Field(alias="fallbackField")
    ] = None
    fallback_min: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="fallbackMin"), pydantic.Field(alias="fallbackMin")
    ] = None
    fallback_max: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="fallbackMax"), pydantic.Field(alias="fallbackMax")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
