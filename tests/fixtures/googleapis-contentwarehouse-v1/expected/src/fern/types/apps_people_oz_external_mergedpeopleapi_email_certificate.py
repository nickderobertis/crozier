

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_email_certificate_certificate_status import (
    AppsPeopleOzExternalMergedpeopleapiEmailCertificateCertificateStatus,
)
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)


class AppsPeopleOzExternalMergedpeopleapiEmailCertificate(UniversalBaseModel):
    """
    Represents a S/MIME certificate config for use with Gmail. See //caribou/smime/proto/certificate_status.proto. There can be zero or more certificates associated with an email address, be it profile email or contact email.
    """

    configuration_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="configurationName"),
        pydantic.Field(
            alias="configurationName",
            description='The name of this certificate configuration. Examples could be "High security level" or "For domain emails only".',
        ),
    ] = None
    """
    The name of this certificate configuration. Examples could be "High security level" or "For domain emails only".
    """

    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = pydantic.Field(default=None)
    """
    It is conceivable that certificates could be ACLed. We also need to indicate which certificate is the default. The PersonFieldMetadata can accomplish both of these.
    """

    status: typing.Optional[AppsPeopleOzExternalMergedpeopleapiEmailCertificateCertificateStatus] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
