

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .objects_read_api_get_data_object_response_item_citation import ObjectsReadApiGetDataObjectResponseItemCitation


class ObjectsReadApiGetDataObjectResponseItem(UniversalBaseModel):
    type: typing_extensions.Annotated[
        str, FieldMetadata(alias="$type"), pydantic.Field(alias="$type", description="Eml data object type.")
    ]
    """
    Eml data object type.
    """

    citation: typing_extensions.Annotated[
        ObjectsReadApiGetDataObjectResponseItemCitation,
        FieldMetadata(alias="Citation"),
        pydantic.Field(alias="Citation"),
    ]
    schema_version: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="SchemaVersion"),
        pydantic.Field(alias="SchemaVersion", description="Eml schema version"),
    ]
    """
    Eml schema version
    """

    uuid_: typing_extensions.Annotated[
        str, FieldMetadata(alias="Uuid"), pydantic.Field(alias="Uuid", description="Unique identifier of the object.")
    ]
    """
    Unique identifier of the object.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
