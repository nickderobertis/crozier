

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_system_notification_restrictions_notification_category_state_disabled_reason import (
    AssistantApiSystemNotificationRestrictionsNotificationCategoryStateDisabledReason,
)


class AssistantApiSystemNotificationRestrictionsNotificationCategoryState(UniversalBaseModel):
    """
    Notification channels state for the new server driven channels.
    """

    category_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="categoryId"),
        pydantic.Field(alias="categoryId", description="Notification channel type."),
    ] = None
    """
    Notification channel type.
    """

    disabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Weather the notifications on this channel are disabled.
    """

    disabled_reason: typing_extensions.Annotated[
        typing.Optional[AssistantApiSystemNotificationRestrictionsNotificationCategoryStateDisabledReason],
        FieldMetadata(alias="disabledReason"),
        pydantic.Field(alias="disabledReason"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
