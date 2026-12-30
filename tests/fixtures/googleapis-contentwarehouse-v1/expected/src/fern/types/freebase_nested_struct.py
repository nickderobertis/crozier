

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class FreebaseNestedStruct(UniversalBaseModel):
    """
    List of { predicate, { object } } to be processed as a Nested Struct. Nested Struct can be recursive. NestedStruct.property_value(i).value(j) may have nested_struct field.
    """

    property_value: typing_extensions.Annotated[
        typing.Optional[typing.List["FreebasePropertyValue"]],
        FieldMetadata(alias="propertyValue"),
        pydantic.Field(alias="propertyValue"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .freebase_property_value import FreebasePropertyValue
from .freebase_topic import FreebaseTopic
from .freebase_value import FreebaseValue

update_forward_refs(
    FreebaseNestedStruct,
    FreebasePropertyValue=FreebasePropertyValue,
    FreebaseTopic=FreebaseTopic,
    FreebaseValue=FreebaseValue,
)
