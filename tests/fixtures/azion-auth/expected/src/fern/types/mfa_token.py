

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MfaToken(UniversalBaseModel):
    """
    Used when user has MFA enabled. Returns a temporary MFA token that must be
    verified with a TOTP code before receiving full access tokens.
    """

    access_token: str = pydantic.Field()
    """
    The access_token is a short-lived token (e.g., 10 minutes) used for API authentication in the Authorization: Bearer <access_token> header.
    """

    two_factor_required: bool = pydantic.Field()
    """
    Specifies the type of two-factor authentication configured. Currently supports 'TOTP' (Time-based One-Time Password).
    """

    two_factor_type: str = pydantic.Field()
    """
    Indicates whether the user has an active TOTP device configured. If false, the user must register a device before using MFA authentication.
    """

    has_active_device: bool = pydantic.Field()
    """
    Indicates whether the user already has an active TOTP device configured.If false, the user needs to set up a new device before using MFA authentication.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
