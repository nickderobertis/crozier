

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TotpVerificationRequest(UniversalBaseModel):
    """
    Serializer for TOTP verification process.

    Handles the verification of TOTP codes for MFA-enabled users.
    On successful verification, returns access and refresh tokens.
    """

    code: str = pydantic.Field()
    """
    6-digit TOTP code
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
