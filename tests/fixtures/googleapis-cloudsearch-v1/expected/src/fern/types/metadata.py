

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .person import Person
from .result_display_metadata import ResultDisplayMetadata
from .source import Source


class Metadata(UniversalBaseModel):
    """
    Metadata of a matched search result.
    """

    create_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createTime"),
        pydantic.Field(
            alias="createTime", description="The creation time for this document or object in the search result."
        ),
    ] = None
    """
    The creation time for this document or object in the search result.
    """

    display_options: typing_extensions.Annotated[
        typing.Optional[ResultDisplayMetadata],
        FieldMetadata(alias="displayOptions"),
        pydantic.Field(
            alias="displayOptions", description="Options that specify how to display a structured data search result."
        ),
    ] = None
    """
    Options that specify how to display a structured data search result.
    """

    fields: typing.Optional[typing.List["NamedProperty"]] = pydantic.Field(default=None)
    """
    Indexed fields in structured data, returned as a generic named property.
    """

    mime_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mimeType"),
        pydantic.Field(alias="mimeType", description="Mime type of the search result."),
    ] = None
    """
    Mime type of the search result.
    """

    object_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="objectType"),
        pydantic.Field(alias="objectType", description="Object type of the search result."),
    ] = None
    """
    Object type of the search result.
    """

    owner: typing.Optional[Person] = pydantic.Field(default=None)
    """
    Owner (usually creator) of the document or object of the search result.
    """

    source: typing.Optional[Source] = pydantic.Field(default=None)
    """
    The named source for the result, such as Gmail.
    """

    thumbnail_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="thumbnailUrl"),
        pydantic.Field(alias="thumbnailUrl", description="The thumbnail URL of the result."),
    ] = None
    """
    The thumbnail URL of the result.
    """

    update_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="updateTime"),
        pydantic.Field(
            alias="updateTime",
            description="The last modified date for the object in the search result. If not set in the item, the value returned here is empty. When `updateTime` is used for calculating freshness and is not set, this value defaults to 2 years from the current time.",
        ),
    ] = None
    """
    The last modified date for the object in the search result. If not set in the item, the value returned here is empty. When `updateTime` is used for calculating freshness and is not set, this value defaults to 2 years from the current time.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .named_property import NamedProperty
from .object_values import ObjectValues
from .structured_data_object import StructuredDataObject

update_forward_refs(
    Metadata, NamedProperty=NamedProperty, ObjectValues=ObjectValues, StructuredDataObject=StructuredDataObject
)
