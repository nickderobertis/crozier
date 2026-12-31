

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PortalRedirect(UniversalBaseModel):
    redirect_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Redirect URL containing a JWT to authenticate the user with the portal.
    """

    tenant_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the tenant associated with this portal session.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
