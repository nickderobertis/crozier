

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .assistant_api_screen_capabilities_mask_type import AssistantApiScreenCapabilitiesMaskType


class AssistantApiScreenCapabilitiesMask(UniversalBaseModel):
    """
    A mask applied to the screen's pixel space to determine regions not visible on the physical device.
    """

    type: typing.Optional[AssistantApiScreenCapabilitiesMaskType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
