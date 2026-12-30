

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .tenant_endpoint_info import TenantEndpointInfo


class EndpointsListChangedEventData(UniversalBaseModel):
    """
    Data structure for ENDPOINTS_LIST_CHANGED events. This event would
    arrive whenever the set of endpoints visible to the application, or
    their respective capabilities and/or routes, change in a tenant.

    ENDPOINTS_LIST_CHANGED is only emitted once the application has at
    least one endpoint of its own in the target tenant. Until that first
    application-owned endpoint exists, changes to other endpoints in the
    tenant are not reported, even if an authorization is in place. Once
    the first own endpoint is created, clients receive events for any
    subsequent change to the visible endpoint set.
    """

    tenant_id: str = pydantic.Field()
    """
    The tenant whose endpoint list changed.
    """

    endpoints: typing.List[TenantEndpointInfo] = pydantic.Field()
    """
    Complete current list of endpoints in the tenant that are visible
    to the application.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
