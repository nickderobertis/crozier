

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .assistant_api_movement_capabilities_mobility import AssistantApiMovementCapabilitiesMobility


class AssistantApiMovementCapabilities(UniversalBaseModel):
    mobility: typing.Optional[AssistantApiMovementCapabilitiesMobility] = pydantic.Field(default=None)
    """
    Indicates how much the device moves around. E.g., TV has a low mobility level, while Auto has a very high level.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
