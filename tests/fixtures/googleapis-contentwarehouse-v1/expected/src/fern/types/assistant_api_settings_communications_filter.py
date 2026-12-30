

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .assistant_api_settings_communications_filter_state import AssistantApiSettingsCommunicationsFilterState


class AssistantApiSettingsCommunicationsFilter(UniversalBaseModel):
    """
    Specification of which communication features can be used.
    """

    state: typing.Optional[AssistantApiSettingsCommunicationsFilterState] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
