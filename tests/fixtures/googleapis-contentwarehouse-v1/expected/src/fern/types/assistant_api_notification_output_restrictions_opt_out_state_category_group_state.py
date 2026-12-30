

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_notification_output_restrictions_opt_out_state_category_group_state_category_group import (
    AssistantApiNotificationOutputRestrictionsOptOutStateCategoryGroupStateCategoryGroup,
)
from .assistant_api_notification_output_restrictions_opt_out_state_category_group_state_state import (
    AssistantApiNotificationOutputRestrictionsOptOutStateCategoryGroupStateState,
)


class AssistantApiNotificationOutputRestrictionsOptOutStateCategoryGroupState(UniversalBaseModel):
    category_group: typing_extensions.Annotated[
        typing.Optional[AssistantApiNotificationOutputRestrictionsOptOutStateCategoryGroupStateCategoryGroup],
        FieldMetadata(alias="categoryGroup"),
        pydantic.Field(alias="categoryGroup"),
    ] = None
    state: typing.Optional[AssistantApiNotificationOutputRestrictionsOptOutStateCategoryGroupStateState] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
