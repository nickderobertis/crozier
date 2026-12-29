

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ProviderPart(UniversalBaseModel):
    part_number: typing_extensions.Annotated[int, FieldMetadata(alias="PartNumber"), pydantic.Field(alias="PartNumber")]
    size: typing_extensions.Annotated[int, FieldMetadata(alias="Size"), pydantic.Field(alias="Size")]
    e_tag: typing_extensions.Annotated[str, FieldMetadata(alias="ETag"), pydantic.Field(alias="ETag")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
