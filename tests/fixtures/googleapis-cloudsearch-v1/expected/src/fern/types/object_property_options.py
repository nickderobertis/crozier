

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class ObjectPropertyOptions(UniversalBaseModel):
    """
    The options for object properties.
    """

    subobject_properties: typing_extensions.Annotated[
        typing.Optional[typing.List["PropertyDefinition"]],
        FieldMetadata(alias="subobjectProperties"),
        pydantic.Field(
            alias="subobjectProperties",
            description="The properties of the sub-object. These properties represent a nested object. For example, if this property represents a postal address, the subobjectProperties might be named *street*, *city*, and *state*. The maximum number of elements is 1000.",
        ),
    ] = None
    """
    The properties of the sub-object. These properties represent a nested object. For example, if this property represents a postal address, the subobjectProperties might be named *street*, *city*, and *state*. The maximum number of elements is 1000.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .property_definition import PropertyDefinition

update_forward_refs(ObjectPropertyOptions, PropertyDefinition=PropertyDefinition)
