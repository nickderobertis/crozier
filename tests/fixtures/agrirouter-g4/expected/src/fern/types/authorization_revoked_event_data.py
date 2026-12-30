

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AuthorizationRevokedEventData(UniversalBaseModel):
    """
    Data structure for AUTHORIZATION_REVOKED events. This event would
    arrive whenever a user revokes an authorization for a tenant from the
    current application. When this event is delivered to you, you have
    already lost access to the target tenant for the given scope. You
    should clean up all information related to this tenant (for that scope)
    and update your state accordingly.

    All endpoints that were previously accessible via this authorization
    are considered removed. You will receive distinct ENDPOINT_DELETED
    events for all endpoints deleted as a result of the authorization
    revocation.

    Authorizations are uniquely identified by
    (tenant_id, application_id, scope); only the authorization matching the
    `scope` below was revoked. At present only the `endpoints:manage`
    scope is in use, but if additional scopes are introduced later, other
    scopes for the same tenant would remain in effect.
    """

    tenant_id: str = pydantic.Field()
    """
    The tenant whose authorization was revoked.
    """

    scope: str = pydantic.Field()
    """
    The OAuth scope of the authorization that was revoked. Today the
    only scope in use is `endpoints:manage`; additional scopes may be
    introduced in future revisions of this API.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
