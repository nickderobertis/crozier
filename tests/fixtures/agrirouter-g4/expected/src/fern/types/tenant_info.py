

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .tenant_endpoint_info import TenantEndpointInfo


class TenantInfo(UniversalBaseModel):
    tenant_id: str = pydantic.Field()
    """
    Authorized tenant ID.
    """

    endpoints: typing.List[TenantEndpointInfo] = pydantic.Field()
    """
    Endpoints visible in this tenant, subject to the following
    privacy rule:
    
    - If the application has not yet created any endpoint of its own
      in this tenant, this array is empty — even if other endpoints
      exist in the tenant. This prevents exposing tenant contents to
      applications that have not yet actively participated in it.
    - Once the application has at least one of its own endpoints in
      the tenant, this array contains the full set of endpoints
      visible to the application.
    
    An authorized tenant with no application-owned endpoint will
    therefore still appear in `GET /tenants`, but with an empty
    `endpoints` array. See `owned_by_your_application` on
    `TenantEndpointInfo` for the distinction between own and other
    endpoints.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
