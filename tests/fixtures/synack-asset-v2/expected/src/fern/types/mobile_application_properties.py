

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .application_asset import ApplicationAsset
from .application_binary import ApplicationBinary
from .mobile_operating_system import MobileOperatingSystem


class MobileApplicationProperties(ApplicationAsset):
    application_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="applicationName"),
        pydantic.Field(alias="applicationName", description="Name of the application."),
    ]
    """
    Name of the application.
    """

    operating_system: typing_extensions.Annotated[
        typing.Optional[MobileOperatingSystem],
        FieldMetadata(alias="operatingSystem"),
        pydantic.Field(alias="operatingSystem"),
    ] = None
    binaries: typing.Optional[typing.List[ApplicationBinary]] = None
    mfa: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Optional MFA/OTP/CAPTCHA
    """

    self_registration: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="selfRegistration"),
        pydantic.Field(alias="selfRegistration", description="Optional self registration"),
    ] = None
    """
    Optional self registration
    """

    ntlm: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Optional new technology lan manager.
    """

    ssl_certificate_pinning: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="sslCertificatePinning"),
        pydantic.Field(
            alias="sslCertificatePinning", description="Optional SSL certifications pinning or root detection"
        ),
    ] = None
    """
    Optional SSL certifications pinning or root detection
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
