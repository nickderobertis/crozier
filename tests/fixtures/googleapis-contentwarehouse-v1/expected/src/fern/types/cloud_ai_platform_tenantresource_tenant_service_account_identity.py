

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CloudAiPlatformTenantresourceTenantServiceAccountIdentity(UniversalBaseModel):
    """
    The identity of service accounts that have been explicitly created under tenant projects.
    """

    service_account_email: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serviceAccountEmail"),
        pydantic.Field(
            alias="serviceAccountEmail", description="Output only. The email address of the generated service account."
        ),
    ] = None
    """
    Output only. The email address of the generated service account.
    """

    service_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serviceName"),
        pydantic.Field(
            alias="serviceName",
            description="Input/Output [Required]. The service that the service account belongs to. (e.g. cloudbuild.googleapis.com for GCB service accounts)",
        ),
    ] = None
    """
    Input/Output [Required]. The service that the service account belongs to. (e.g. cloudbuild.googleapis.com for GCB service accounts)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
