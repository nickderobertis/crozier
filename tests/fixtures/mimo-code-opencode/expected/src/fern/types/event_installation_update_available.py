

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_installation_update_available_properties import EventInstallationUpdateAvailableProperties
from .event_installation_update_available_type import EventInstallationUpdateAvailableType


class EventInstallationUpdateAvailable(UniversalBaseModel):
    type: EventInstallationUpdateAvailableType
    properties: EventInstallationUpdateAvailableProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
