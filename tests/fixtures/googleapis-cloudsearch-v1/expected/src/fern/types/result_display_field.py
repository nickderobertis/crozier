

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class ResultDisplayField(UniversalBaseModel):
    """
    Display Fields for Search Results
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    The display label for the property.
    """

    operator_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="operatorName"),
        pydantic.Field(alias="operatorName", description="The operator name of the property."),
    ] = None
    """
    The operator name of the property.
    """

    property: typing.Optional["NamedProperty"] = pydantic.Field(default=None)
    """
    The name value pair for the property.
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
    ResultDisplayField,
    NamedProperty=NamedProperty,
    ObjectValues=ObjectValues,
    StructuredDataObject=StructuredDataObject,
)
