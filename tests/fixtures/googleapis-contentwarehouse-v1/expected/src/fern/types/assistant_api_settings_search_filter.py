

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .assistant_api_settings_search_filter_state import AssistantApiSettingsSearchFilterState


class AssistantApiSettingsSearchFilter(UniversalBaseModel):
    """
    Specification of which search features can be used.
    """

    state: typing.Optional[AssistantApiSettingsSearchFilterState] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
