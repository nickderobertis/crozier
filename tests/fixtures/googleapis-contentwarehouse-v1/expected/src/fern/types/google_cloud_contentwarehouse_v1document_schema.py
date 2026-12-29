

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class GoogleCloudContentwarehouseV1DocumentSchema(UniversalBaseModel):
    """
    A document schema used to define document structure.
    """

    create_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createTime"),
        pydantic.Field(alias="createTime", description="Output only. The time when the document schema is created."),
    ] = None
    """
    Output only. The time when the document schema is created.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Schema description.
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(
            alias="displayName",
            description="Required. Name of the schema given by the user. Must be unique per project.",
        ),
    ] = None
    """
    Required. Name of the schema given by the user. Must be unique per project.
    """

    document_is_folder: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="documentIsFolder"),
        pydantic.Field(
            alias="documentIsFolder",
            description="Document Type, true refers the document is a folder, otherwise it is a typical document.",
        ),
    ] = None
    """
    Document Type, true refers the document is a folder, otherwise it is a typical document.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The resource name of the document schema. Format: projects/{project_number}/locations/{location}/documentSchemas/{document_schema_id}. The name is ignored when creating a document schema.
    """

    property_definitions: typing_extensions.Annotated[
        typing.Optional[typing.List["GoogleCloudContentwarehouseV1PropertyDefinition"]],
        FieldMetadata(alias="propertyDefinitions"),
        pydantic.Field(alias="propertyDefinitions", description="Document details."),
    ] = None
    """
    Document details.
    """

    update_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="updateTime"),
        pydantic.Field(
            alias="updateTime", description="Output only. The time when the document schema is last updated."
        ),
    ] = None
    """
    Output only. The time when the document schema is last updated.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .google_cloud_contentwarehouse_v1property_definition import GoogleCloudContentwarehouseV1PropertyDefinition
from .google_cloud_contentwarehouse_v1property_type_options import GoogleCloudContentwarehouseV1PropertyTypeOptions

update_forward_refs(
    GoogleCloudContentwarehouseV1DocumentSchema,
    GoogleCloudContentwarehouseV1PropertyDefinition=GoogleCloudContentwarehouseV1PropertyDefinition,
    GoogleCloudContentwarehouseV1PropertyTypeOptions=GoogleCloudContentwarehouseV1PropertyTypeOptions,
)
