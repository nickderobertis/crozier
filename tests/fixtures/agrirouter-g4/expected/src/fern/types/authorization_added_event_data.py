

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .tenant_info import TenantInfo


class AuthorizationAddedEventData(UniversalBaseModel):
    """
    Data structure for AUTHORIZATION_ADDED events. This event would arrive
    whenever a user adds an authorization for a tenant to the current
    application.

    An authorization is uniquely identified by the triple
    (tenant_id, application_id, scope). The application_id is implicit from
    the receiving subscription; tenant_id and scope are explicit on this
    event. At present the only scope in use is `endpoints:manage`;
    additional scopes may be added in the future, and clients should then
    treat authorizations with different scopes as distinct authorizations
    even when tenant_id matches.
    """

    tenant: TenantInfo
    scope: str = pydantic.Field()
    """
    The OAuth scope that was granted with this authorization. Today
    the only scope in use is `endpoints:manage`; additional scopes may
    be introduced in future revisions of this API.
    """

    state: typing.Optional[str] = pydantic.Field(default=None)
    """
    Echoes the `state` value the partner supplied on the OAuth2
    authorization request, allowing their backend to correlate this
    event to their own customer. May be absent for authorizations
    created before this field existed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
