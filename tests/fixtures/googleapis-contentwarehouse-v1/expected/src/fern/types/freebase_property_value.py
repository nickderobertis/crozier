

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .freebase_id import FreebaseId
from .freebase_property_value_value_status import FreebasePropertyValueValueStatus


class FreebasePropertyValue(UniversalBaseModel):
    """
    A PropertyValue associates properties with values in the context of a topic.
    """

    property: typing.Optional[FreebaseId] = pydantic.Field(default=None)
    """
    The id of the property.
    """

    total_value_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="totalValueCount"),
        pydantic.Field(
            alias="totalValueCount",
            description="Indicates the total values that exist for this property, even if they aren't all present in the value field, due to truncation.",
        ),
    ] = None
    """
    Indicates the total values that exist for this property, even if they aren't all present in the value field, due to truncation.
    """

    value: typing.Optional[typing.List["FreebaseValue"]] = pydantic.Field(default=None)
    """
    The value associated with the property for the containing topic.
    """

    value_status: typing_extensions.Annotated[
        typing.Optional[FreebasePropertyValueValueStatus],
        FieldMetadata(alias="valueStatus"),
        pydantic.Field(
            alias="valueStatus",
            description='If ValueStatus is not set at all, the implication is that there are well-known value(s), specified in the "value" field. (It should be considered malformed data to have value_status set when len(values) > 0.)',
        ),
    ] = None
    """
    If ValueStatus is not set at all, the implication is that there are well-known value(s), specified in the "value" field. (It should be considered malformed data to have value_status set when len(values) > 0.)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .freebase_nested_struct import FreebaseNestedStruct
from .freebase_topic import FreebaseTopic
from .freebase_value import FreebaseValue

update_forward_refs(
    FreebasePropertyValue,
    FreebaseNestedStruct=FreebaseNestedStruct,
    FreebaseTopic=FreebaseTopic,
    FreebaseValue=FreebaseValue,
)
