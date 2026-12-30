

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_consent_status import AeConsentStatus
from .authorization_details import AuthorizationDetails
from .cbuae_consent_body import CbuaeConsentBody
from .new_consent_authorization_channel import NewConsentAuthorizationChannel
from .tpp import Tpp


class NewConsent(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    A unique identifier for the consent in uuid-v4 format.
    """

    consent_group_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="consentGroupId"),
        pydantic.Field(
            alias="consentGroupId",
            description="A unique identifier for the consent group in uuid-v4 format.\nThe consent group id is used to group together consents that are related to each other.",
        ),
    ] = None
    """
    A unique identifier for the consent group in uuid-v4 format.
    The consent group id is used to group together consents that are related to each other.
    """

    request_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="requestUrl"),
        pydantic.Field(
            alias="requestUrl", description="The request url of Http request that was received by Ozone from the TPP"
        ),
    ] = None
    """
    The request url of Http request that was received by Ozone from the TPP
    """

    consent_type: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="consentType"),
        pydantic.Field(
            alias="consentType",
            description="The type of the consent that is being created.\n\nEach financial institution's instance may support a different set of consent types\nThe Consent Manager supports the creation of consents of different consent types depending on the standards supported.\n\n- cbuae-account-access-consents\n- cbuae-service-initiation-consents\n- cbuae-insurance-consents",
        ),
    ]
    """
    The type of the consent that is being created.
    
    Each financial institution's instance may support a different set of consent types
    The Consent Manager supports the creation of consents of different consent types depending on the standards supported.
    
    - cbuae-account-access-consents
    - cbuae-service-initiation-consents
    - cbuae-insurance-consents
    """

    status: typing.Optional[AeConsentStatus] = None
    request: AuthorizationDetails
    request_headers: typing_extensions.Annotated[
        typing.Dict[str, typing.Any],
        FieldMetadata(alias="requestHeaders"),
        pydantic.Field(
            alias="requestHeaders",
            description="The entire set of Http request headers that was received by Ozone from the TPP",
        ),
    ]
    """
    The entire set of Http request headers that was received by Ozone from the TPP
    """

    consent_body: typing_extensions.Annotated[
        typing.Optional[CbuaeConsentBody], FieldMetadata(alias="consentBody"), pydantic.Field(alias="consentBody")
    ] = None
    authorization_channel: typing_extensions.Annotated[
        typing.Optional[NewConsentAuthorizationChannel],
        FieldMetadata(alias="authorizationChannel"),
        pydantic.Field(alias="authorizationChannel"),
    ] = None
    interaction_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="interactionId"),
        pydantic.Field(
            alias="interactionId", description="The heimdall interaction id that this consent is associated with."
        ),
    ] = None
    """
    The heimdall interaction id that this consent is associated with.
    """

    tpp: Tpp
    ozone_supplementary_information: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="ozoneSupplementaryInformation"),
        pydantic.Field(alias="ozoneSupplementaryInformation"),
    ] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None
    par_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="parId"),
        pydantic.Field(
            alias="parId",
            description="A unique identifier for the PAR request that created this consent.\nThe value matches the value of the request_uri returned by the post call to the PAR endpoint.",
        ),
    ] = None
    """
    A unique identifier for the PAR request that created this consent.
    The value matches the value of the request_uri returned by the post call to the PAR endpoint.
    """

    rar_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rarType"),
        pydantic.Field(
            alias="rarType",
            description="The authorization detail type of the RAR request that resulted in this consent.\nThis value matches the Type of the authorization_details element of the RAR request.\nIts value will be one of the authorization_details_types_supported on the well-known endpoint.",
        ),
    ] = None
    """
    The authorization detail type of the RAR request that resulted in this consent.
    This value matches the Type of the authorization_details element of the RAR request.
    Its value will be one of the authorization_details_types_supported on the well-known endpoint.
    """

    standard_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="standardVersion"),
        pydantic.Field(
            alias="standardVersion",
            description="The standardVersion field specifies the standardized version of an API set. An API set refers to a group of APIs designed to deliver a specific functionality (e.g., accounts, payments, insurance). Example values: 'v1.0', 'v2.1', or 'insurance:v1.1'.\"",
        ),
    ] = None
    """
    The standardVersion field specifies the standardized version of an API set. An API set refers to a group of APIs designed to deliver a specific functionality (e.g., accounts, payments, insurance). Example values: 'v1.0', 'v2.1', or 'insurance:v1.1'."
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
