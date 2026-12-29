

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .dashboard_id import DashboardId
from .short_customer_info import ShortCustomerInfo
from .tenant_id import TenantId


class DashboardInfo(UniversalBaseModel):
    id: typing.Optional[DashboardId] = pydantic.Field(default=None)
    """
    JSON object with the dashboard Id. Specify existing dashboard Id to update the dashboard. Referencing non-existing dashboard id will cause error. Omit this field to create new dashboard.
    """

    created_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="createdTime"),
        pydantic.Field(alias="createdTime", description="Timestamp of the dashboard creation, in milliseconds"),
    ] = None
    """
    Timestamp of the dashboard creation, in milliseconds
    """

    tenant_id: typing_extensions.Annotated[
        typing.Optional[TenantId],
        FieldMetadata(alias="tenantId"),
        pydantic.Field(
            alias="tenantId", description="JSON object with Tenant Id. Tenant Id of the dashboard can't be changed."
        ),
    ] = None
    """
    JSON object with Tenant Id. Tenant Id of the dashboard can't be changed.
    """

    title: str = pydantic.Field()
    """
    Title of the dashboard.
    """

    image: typing.Optional[str] = pydantic.Field(default=None)
    """
    Thumbnail picture for rendering of the dashboards in a grid view on mobile devices.
    """

    assigned_customers: typing_extensions.Annotated[
        typing.Optional[typing.List[ShortCustomerInfo]],
        FieldMetadata(alias="assignedCustomers"),
        pydantic.Field(alias="assignedCustomers", description="List of assigned customers with their info."),
    ] = None
    """
    List of assigned customers with their info.
    """

    mobile_hide: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="mobileHide"),
        pydantic.Field(
            alias="mobileHide",
            description="Hide dashboard from mobile devices. Useful if the dashboard is not designed for small screens.",
        ),
    ] = None
    """
    Hide dashboard from mobile devices. Useful if the dashboard is not designed for small screens.
    """

    mobile_order: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="mobileOrder"),
        pydantic.Field(
            alias="mobileOrder",
            description="Order on mobile devices. Useful to adjust sorting of the dashboards for mobile applications",
        ),
    ] = None
    """
    Order on mobile devices. Useful to adjust sorting of the dashboards for mobile applications
    """

    version: typing.Optional[int] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Same as title of the dashboard. Read-only field. Update the 'title' to change the 'name' of the dashboard.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
