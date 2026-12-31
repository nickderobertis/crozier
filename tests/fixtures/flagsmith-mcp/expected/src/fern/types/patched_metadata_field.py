

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .metadata_field_type_enum import MetadataFieldTypeEnum
from .metadata_model_field_nested import MetadataModelFieldNested


class PatchedMetadataField(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    type: typing.Optional[MetadataFieldTypeEnum] = None
    description: typing.Optional[str] = None
    organisation: typing.Optional[int] = None
    project: typing.Optional[int] = None
    model_fields_: typing_extensions.Annotated[
        typing.Optional[typing.List[MetadataModelFieldNested]],
        FieldMetadata(alias="model_fields"),
        pydantic.Field(alias="model_fields"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
