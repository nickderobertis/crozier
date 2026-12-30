

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class ItemStructuredData(UniversalBaseModel):
    """
    Available structured data fields for the item.
    """

    hash: typing.Optional[str] = pydantic.Field(default=None)
    """
    Hashing value provided by the API caller. This can be used with the items.push method to calculate modified state. The maximum length is 2048 characters.
    """

    object: typing.Optional["StructuredDataObject"] = pydantic.Field(default=None)
    """
    The structured data object that should conform to a registered object definition in the schema for the data source.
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
    ItemStructuredData,
    NamedProperty=NamedProperty,
    ObjectValues=ObjectValues,
    StructuredDataObject=StructuredDataObject,
)
