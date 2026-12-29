

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_installation_updated_properties import EventInstallationUpdatedProperties
from .event_installation_updated_type import EventInstallationUpdatedType


class EventInstallationUpdated(UniversalBaseModel):
    type: EventInstallationUpdatedType
    properties: EventInstallationUpdatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
