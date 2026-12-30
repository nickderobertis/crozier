

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class ObjectValues(UniversalBaseModel):
    """
    List of object values.
    """

    values: typing.Optional[typing.List["StructuredDataObject"]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .named_property import NamedProperty
from .structured_data_object import StructuredDataObject

update_forward_refs(ObjectValues, NamedProperty=NamedProperty, StructuredDataObject=StructuredDataObject)
