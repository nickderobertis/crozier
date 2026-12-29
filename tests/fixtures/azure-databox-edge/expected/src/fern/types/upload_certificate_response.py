

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .upload_certificate_response_auth_type import UploadCertificateResponseAuthType


class UploadCertificateResponse(UniversalBaseModel):
    """
    The upload registration certificate response.
    """

    aad_authority: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="aadAuthority"),
        pydantic.Field(alias="aadAuthority", description="Azure Active Directory tenant authority."),
    ]
    """
    Azure Active Directory tenant authority.
    """

    aad_tenant_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="aadTenantId"),
        pydantic.Field(alias="aadTenantId", description="Azure Active Directory tenant ID."),
    ]
    """
    Azure Active Directory tenant ID.
    """

    auth_type: typing_extensions.Annotated[
        typing.Optional[UploadCertificateResponseAuthType],
        FieldMetadata(alias="authType"),
        pydantic.Field(alias="authType", description="Specifies authentication type."),
    ] = None
    """
    Specifies authentication type.
    """

    azure_management_endpoint_audience: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="azureManagementEndpointAudience"),
        pydantic.Field(alias="azureManagementEndpointAudience", description="The azure management endpoint audience."),
    ]
    """
    The azure management endpoint audience.
    """

    resource_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="resourceId"),
        pydantic.Field(alias="resourceId", description="The resource ID of the Data Box Edge/Gateway device."),
    ]
    """
    The resource ID of the Data Box Edge/Gateway device.
    """

    service_principal_client_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="servicePrincipalClientId"),
        pydantic.Field(
            alias="servicePrincipalClientId", description="Azure Active Directory service principal client ID."
        ),
    ]
    """
    Azure Active Directory service principal client ID.
    """

    service_principal_object_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="servicePrincipalObjectId"),
        pydantic.Field(
            alias="servicePrincipalObjectId", description="Azure Active Directory service principal object ID."
        ),
    ]
    """
    Azure Active Directory service principal object ID.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
