

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .field_mapping_fields_item import FieldMappingFieldsItem
from .object_type import ObjectType


class FieldMapping(UniversalBaseModel):
    """
    Declares which certificate (or other object) fields an attribute value projects into
    """

    object_type: typing_extensions.Annotated[
        ObjectType,
        FieldMetadata(alias="objectType"),
        pydantic.Field(alias="objectType", description="Object type this mapping applies to"),
    ]
    """
    Object type this mapping applies to
    """

    fields: typing.List[FieldMappingFieldsItem] = pydantic.Field()
    """
    One or more target fields (supports 1-to-many, e.g. CN + dNSName from a single attribute)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(FieldMapping)
