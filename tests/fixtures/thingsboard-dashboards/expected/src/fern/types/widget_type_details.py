

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .json_node import JsonNode
from .resource_export_data import ResourceExportData
from .tenant_id import TenantId
from .widget_type_id import WidgetTypeId


class WidgetTypeDetails(UniversalBaseModel):
    """
    A JSON value representing the Widget Type Details.
    """

    fqn: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique FQN that is used in dashboards as a reference widget type
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Widget name used in search and UI
    """

    deprecated: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether widget type is deprecated.
    """

    image: typing.Optional[str] = pydantic.Field(default=None)
    """
    Relative or external image URL. Replaced with image data URL (Base64) in case of relative URL and 'inlineImages' option enabled.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description of the widget
    """

    descriptor: typing.Optional[JsonNode] = pydantic.Field(default=None)
    """
    Complex JSON object that describes the widget type
    """

    resources: typing.Optional[typing.List[ResourceExportData]] = None
    id: typing.Optional[WidgetTypeId] = pydantic.Field(default=None)
    """
    JSON object with the Widget Type Id. Specify this field to update the Widget Type. Referencing non-existing Widget Type Id will cause error. Omit this field to create new Widget Type.
    """

    created_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="createdTime"),
        pydantic.Field(alias="createdTime", description="Timestamp of the Widget Type creation, in milliseconds"),
    ] = None
    """
    Timestamp of the Widget Type creation, in milliseconds
    """

    tenant_id: typing_extensions.Annotated[
        typing.Optional[TenantId],
        FieldMetadata(alias="tenantId"),
        pydantic.Field(alias="tenantId", description="JSON object with Tenant Id."),
    ] = None
    """
    JSON object with Tenant Id.
    """

    scada: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether widget type is SCADA symbol.
    """

    version: typing.Optional[int] = None
    tags: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Tags of the widget type
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
