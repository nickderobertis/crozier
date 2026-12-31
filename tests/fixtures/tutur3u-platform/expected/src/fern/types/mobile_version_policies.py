

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .mobile_platform_version_policy import MobilePlatformVersionPolicy


class MobileVersionPolicies(UniversalBaseModel):
    ios: MobilePlatformVersionPolicy
    android: MobilePlatformVersionPolicy
    web_otp_enabled: typing_extensions.Annotated[
        bool, FieldMetadata(alias="webOtpEnabled"), pydantic.Field(alias="webOtpEnabled")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
