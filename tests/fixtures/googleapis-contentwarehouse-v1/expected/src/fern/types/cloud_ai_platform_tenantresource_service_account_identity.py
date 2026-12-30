

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CloudAiPlatformTenantresourceServiceAccountIdentity(UniversalBaseModel):
    """
    The identity to configure a service account.
    """

    service_account_email: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serviceAccountEmail"),
        pydantic.Field(
            alias="serviceAccountEmail", description="Output only. The service account email that has been created."
        ),
    ] = None
    """
    Output only. The service account email that has been created.
    """

    tag: typing.Optional[str] = pydantic.Field(default=None)
    """
    Input/Output [Optional]. The tag that configures the service account, as defined in google3/configs/production/cdpush/acl-zanzibar-cloud-prod/activation_grants/activation_grants.gcl. Note: The default P4 service account has the empty tag.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
