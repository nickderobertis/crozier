

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class BlurayVideoSpec(UniversalBaseModel):
    codec: typing_extensions.Annotated[str, FieldMetadata(alias="Codec"), pydantic.Field(alias="Codec")]
    resolution: typing_extensions.Annotated[str, FieldMetadata(alias="Resolution"), pydantic.Field(alias="Resolution")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
