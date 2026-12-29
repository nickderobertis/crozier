

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .endpoint_type import EndpointType
from .routed_endpoints import RoutedEndpoints
from .tenant_endpoint_capabilities import TenantEndpointCapabilities


class TenantEndpointInfo(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    The agrirouter endpoint ID.
    """

    external_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    External identifier of the endpoint, if available to the caller.
    """

    name: str = pydantic.Field()
    """
    Display name of the endpoint.
    """

    endpoint_type: EndpointType
    application_id: str = pydantic.Field()
    """
    The ID of the application that owns the endpoint.
    """

    tenant_id: str = pydantic.Field()
    """
    The tenant ID of the endpoint.
    """

    owned_by_your_application: bool = pydantic.Field()
    """
    Indicates whether this endpoint belongs to the application that is
    authorized for the current request.
    """

    capabilities: TenantEndpointCapabilities
    routed_endpoints: typing.Optional[RoutedEndpoints] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
