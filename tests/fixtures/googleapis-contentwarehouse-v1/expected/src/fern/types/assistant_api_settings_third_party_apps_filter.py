

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .assistant_api_settings_third_party_apps_filter_state import AssistantApiSettingsThirdPartyAppsFilterState


class AssistantApiSettingsThirdPartyAppsFilter(UniversalBaseModel):
    """
    Specification of which third party apps can be used.
    """

    state: typing.Optional[AssistantApiSettingsThirdPartyAppsFilterState] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
