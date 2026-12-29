

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .tenant_id import TenantId
from .widget_bundle_info import WidgetBundleInfo
from .widget_type_id import WidgetTypeId


class WidgetTypeInfo(UniversalBaseModel):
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

    scada: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether widget type is SCADA symbol.
    """

    version: typing.Optional[int] = None
    image: typing.Optional[str] = pydantic.Field(default=None)
    """
    Base64 encoded widget thumbnail
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description of the widget type
    """

    tags: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Tags of the widget type
    """

    widget_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="widgetType"),
        pydantic.Field(
            alias="widgetType", description="Type of the widget (timeseries, latest, control, alarm or static)"
        ),
    ] = None
    """
    Type of the widget (timeseries, latest, control, alarm or static)
    """

    bundles: typing.Optional[typing.List[WidgetBundleInfo]] = pydantic.Field(default=None)
    """
    Bundles
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
