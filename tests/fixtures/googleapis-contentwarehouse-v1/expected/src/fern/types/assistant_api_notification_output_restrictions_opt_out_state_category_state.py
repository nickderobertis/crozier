

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .assistant_api_notification_output_restrictions_opt_out_state_category_state_category import (
    AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory,
)
from .assistant_api_notification_output_restrictions_opt_out_state_category_state_state import (
    AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateState,
)


class AssistantApiNotificationOutputRestrictionsOptOutStateCategoryState(UniversalBaseModel):
    category: typing.Optional[AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateCategory] = None
    state: typing.Optional[AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateState] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
