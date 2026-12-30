

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class GoogleCloudContentwarehouseV1PropertyTypeOptions(UniversalBaseModel):
    """
    Configurations for a nested structured data property.
    """

    property_definitions: typing_extensions.Annotated[
        typing.Optional[typing.List["GoogleCloudContentwarehouseV1PropertyDefinition"]],
        FieldMetadata(alias="propertyDefinitions"),
        pydantic.Field(alias="propertyDefinitions", description="Required. List of property definitions."),
    ] = None
    """
    Required. List of property definitions.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .google_cloud_contentwarehouse_v1property_definition import GoogleCloudContentwarehouseV1PropertyDefinition

update_forward_refs(
    GoogleCloudContentwarehouseV1PropertyTypeOptions,
    GoogleCloudContentwarehouseV1PropertyDefinition=GoogleCloudContentwarehouseV1PropertyDefinition,
)
