

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .authorization_details_data_sharing_consent import AuthorizationDetailsDataSharingConsent
from .event_notification import EventNotification


class DataSharingAuthorizationDetails(UniversalBaseModel):
    consent: typing.Optional[AuthorizationDetailsDataSharingConsent] = None
    subscription: typing.Optional[EventNotification] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
