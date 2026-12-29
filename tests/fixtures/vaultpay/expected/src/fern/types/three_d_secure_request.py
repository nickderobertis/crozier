

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .three_d_secure_request_exemption_type import ThreeDSecureRequestExemptionType


class ThreeDSecureRequest(UniversalBaseModel):
    """
    3D Secure authentication parameters (required for EU/PSD2 transactions over €30)
    """

    required: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Force 3D Secure authentication regardless of exemptions
    """

    return_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL to redirect the cardholder after authentication
    """

    exemption_type: typing.Optional[ThreeDSecureRequestExemptionType] = pydantic.Field(default=None)
    """
    SCA exemption type to request (not guaranteed by issuer)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
