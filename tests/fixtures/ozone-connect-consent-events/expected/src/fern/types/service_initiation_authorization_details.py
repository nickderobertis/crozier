

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ae_service_initiation_authorization_detail_properties import AeServiceInitiationAuthorizationDetailProperties
from .event_notification import EventNotification


class ServiceInitiationAuthorizationDetails(UniversalBaseModel):
    consent: typing.Optional[AeServiceInitiationAuthorizationDetailProperties] = None
    subscription: typing.Optional[EventNotification] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
