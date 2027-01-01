

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SourceClassification(UniversalBaseModel):
    container: typing_extensions.Annotated[str, FieldMetadata(alias="Container"), pydantic.Field(alias="Container")]
    disc_count: typing_extensions.Annotated[int, FieldMetadata(alias="DiscCount"), pydantic.Field(alias="DiscCount")]
    disc_type: typing_extensions.Annotated[str, FieldMetadata(alias="DiscType"), pydantic.Field(alias="DiscType")]
    media_type: typing_extensions.Annotated[str, FieldMetadata(alias="MediaType"), pydantic.Field(alias="MediaType")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
