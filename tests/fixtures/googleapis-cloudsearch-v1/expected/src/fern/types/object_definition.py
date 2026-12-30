

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .object_options import ObjectOptions


class ObjectDefinition(UniversalBaseModel):
    """
    The definition for an object within a data source.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name for the object, which then defines its type. Item indexing requests should set the objectType field equal to this value. For example, if *name* is *Document*, then indexing requests for items of type Document should set objectType equal to *Document*. Each object definition must be uniquely named within a schema. The name must start with a letter and can only contain letters (A-Z, a-z) or numbers (0-9). The maximum length is 256 characters.
    """

    options: typing.Optional[ObjectOptions] = pydantic.Field(default=None)
    """
    The optional object-specific options.
    """

    property_definitions: typing_extensions.Annotated[
        typing.Optional[typing.List["PropertyDefinition"]],
        FieldMetadata(alias="propertyDefinitions"),
        pydantic.Field(
            alias="propertyDefinitions",
            description="The property definitions for the object. The maximum number of elements is 1000.",
        ),
    ] = None
    """
    The property definitions for the object. The maximum number of elements is 1000.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .object_property_options import ObjectPropertyOptions
from .property_definition import PropertyDefinition

update_forward_refs(
    ObjectDefinition, ObjectPropertyOptions=ObjectPropertyOptions, PropertyDefinition=PropertyDefinition
)
