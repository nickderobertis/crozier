

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class StructuredDataObject(UniversalBaseModel):
    """
    A structured data object consisting of named properties.
    """

    properties: typing.Optional[typing.List["NamedProperty"]] = pydantic.Field(default=None)
    """
    The properties for the object. The maximum number of elements is 1000.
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

update_forward_refs(StructuredDataObject, NamedProperty=NamedProperty, ObjectValues=ObjectValues)
