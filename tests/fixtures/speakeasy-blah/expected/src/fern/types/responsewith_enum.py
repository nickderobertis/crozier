

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .responsewith_enum_attributes import ResponsewithEnumAttributes
from .responsewith_enum_param_format import ResponsewithEnumParamFormat
from .responsewith_enum_type import ResponsewithEnumType


class ResponsewithEnum(UniversalBaseModel):
    param_format: typing_extensions.Annotated[
        ResponsewithEnumParamFormat, FieldMetadata(alias="paramFormat"), pydantic.Field(alias="paramFormat")
    ]
    optional: bool
    type: ResponsewithEnumType
    constant: bool
    is_array: typing_extensions.Annotated[bool, FieldMetadata(alias="isArray"), pydantic.Field(alias="isArray")]
    is_stream: typing_extensions.Annotated[bool, FieldMetadata(alias="isStream"), pydantic.Field(alias="isStream")]
    is_attribute: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isAttribute"), pydantic.Field(alias="isAttribute")
    ]
    is_map: typing_extensions.Annotated[bool, FieldMetadata(alias="isMap"), pydantic.Field(alias="isMap")]
    attributes: ResponsewithEnumAttributes
    nullable: bool
    id: str
    name: str
    description: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
