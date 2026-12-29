

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .tenant_id import TenantId
from .widgets_bundle_id import WidgetsBundleId


class WidgetsBundle(UniversalBaseModel):
    """
    A JSON value representing the Widget Bundle.
    """

    id: typing.Optional[WidgetsBundleId] = pydantic.Field(default=None)
    """
    JSON object with the Widget Bundle Id. Specify this field to update the Widget Bundle. Referencing non-existing Widget Bundle Id will cause error. Omit this field to create new Widget Bundle.
    """

    created_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="createdTime"),
        pydantic.Field(alias="createdTime", description="Timestamp of the Widget Bundle creation, in milliseconds"),
    ] = None
    """
    Timestamp of the Widget Bundle creation, in milliseconds
    """

    tenant_id: typing_extensions.Annotated[
        typing.Optional[TenantId],
        FieldMetadata(alias="tenantId"),
        pydantic.Field(alias="tenantId", description="JSON object with Tenant Id."),
    ] = None
    """
    JSON object with Tenant Id.
    """

    alias: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique alias that is used in widget types as a reference widget bundle
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Title used in search and UI
    """

    image: typing.Optional[str] = pydantic.Field(default=None)
    """
    Relative or external image URL. Replaced with image data URL (Base64) in case of relative URL and 'inlineImages' option enabled.
    """

    scada: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether widgets bundle contains SCADA symbol widget types.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description
    """

    order: typing.Optional[int] = pydantic.Field(default=None)
    """
    Order
    """

    version: typing.Optional[int] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Same as title of the Widget Bundle. Read-only field. Update the 'title' to change the 'name' of the Widget Bundle.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
