

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .freebase_id import FreebaseId


class FreebaseTopic(UniversalBaseModel):
    """
    A Topic represents a Knowledge Graph entity with its associated properties and their values.
    """

    id: typing.Optional[FreebaseId] = pydantic.Field(default=None)
    """
    The id (mid and human-readable id) of the topic. The id will always be present and will contain a mid value for topics in the topic sstable.
    """

    property_value: typing_extensions.Annotated[
        typing.Optional[typing.List["FreebasePropertyValue"]],
        FieldMetadata(alias="propertyValue"),
        pydantic.Field(
            alias="propertyValue",
            description="The property-value bindings associated with the topic. Note that in the case where a property is relevant to a topic based on its type, but no values of that property are present for the topic, the PropertyValue will simply not appear, rather than being present with a null value, or empty repeated value list.",
        ),
    ] = None
    """
    The property-value bindings associated with the topic. Note that in the case where a property is relevant to a topic based on its type, but no values of that property are present for the topic, the PropertyValue will simply not appear, rather than being present with a null value, or empty repeated value list.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .freebase_nested_struct import FreebaseNestedStruct
from .freebase_property_value import FreebasePropertyValue
from .freebase_value import FreebaseValue

update_forward_refs(
    FreebaseTopic,
    FreebaseNestedStruct=FreebaseNestedStruct,
    FreebasePropertyValue=FreebasePropertyValue,
    FreebaseValue=FreebaseValue,
)
