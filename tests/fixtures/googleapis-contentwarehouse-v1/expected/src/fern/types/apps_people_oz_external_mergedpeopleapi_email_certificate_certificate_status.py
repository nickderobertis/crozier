

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_email_certificate_certificate_status_status_code import (
    AppsPeopleOzExternalMergedpeopleapiEmailCertificateCertificateStatusStatusCode,
)


class AppsPeopleOzExternalMergedpeopleapiEmailCertificateCertificateStatus(UniversalBaseModel):
    """
    Minimal S/MIME certificate status i.e. two fields per email address.
    """

    not_after_sec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="notAfterSec"),
        pydantic.Field(alias="notAfterSec", description="The certificate expiration timestamp in seconds."),
    ] = None
    """
    The certificate expiration timestamp in seconds.
    """

    status_code: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiEmailCertificateCertificateStatusStatusCode],
        FieldMetadata(alias="statusCode"),
        pydantic.Field(alias="statusCode", description="Current status of the email's certificate chain."),
    ] = None
    """
    Current status of the email's certificate chain.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
