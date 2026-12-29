

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ae_service_initiation_authorization_detail_properties import AeServiceInitiationAuthorizationDetailProperties
from .authorization_details_data_sharing_consent import AuthorizationDetailsDataSharingConsent
from .authorization_details_insurance_consent import AuthorizationDetailsInsuranceConsent
from .event_notification import EventNotification


class AuthorizationDetails_UrnOpenfinanceuaeAccountAccessConsentV12(UniversalBaseModel):
    """
    The request body for creating a new consent.

    The body consists of the RAR request that is sent by the TPP to the authorization server.
    """

    type: typing.Literal["urn:openfinanceuae:account-access-consent:v1.2"] = (
        "urn:openfinanceuae:account-access-consent:v1.2"
    )
    consent: typing.Optional[AuthorizationDetailsDataSharingConsent] = None
    subscription: typing.Optional[EventNotification] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AuthorizationDetails_UrnOpenfinanceuaeInsuranceConsentV12(UniversalBaseModel):
    """
    The request body for creating a new consent.

    The body consists of the RAR request that is sent by the TPP to the authorization server.
    """

    type: typing.Literal["urn:openfinanceuae:insurance-consent:v1.2"] = "urn:openfinanceuae:insurance-consent:v1.2"
    consent: typing.Optional[AuthorizationDetailsInsuranceConsent] = None
    subscription: typing.Optional[EventNotification] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AuthorizationDetails_UrnOpenfinanceuaeServiceInitiationConsentV12(UniversalBaseModel):
    """
    The request body for creating a new consent.

    The body consists of the RAR request that is sent by the TPP to the authorization server.
    """

    type: typing.Literal["urn:openfinanceuae:service-initiation-consent:v1.2"] = (
        "urn:openfinanceuae:service-initiation-consent:v1.2"
    )
    consent: typing.Optional[AeServiceInitiationAuthorizationDetailProperties] = None
    subscription: typing.Optional[EventNotification] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


AuthorizationDetails = typing_extensions.Annotated[
    typing.Union[
        AuthorizationDetails_UrnOpenfinanceuaeAccountAccessConsentV12,
        AuthorizationDetails_UrnOpenfinanceuaeInsuranceConsentV12,
        AuthorizationDetails_UrnOpenfinanceuaeServiceInitiationConsentV12,
    ],
    pydantic.Field(discriminator="type"),
]
