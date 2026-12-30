

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_notification_output_restrictions_opt_out_state_category_group_state import (
    AssistantApiNotificationOutputRestrictionsOptOutStateCategoryGroupState,
)
from .assistant_api_notification_output_restrictions_opt_out_state_category_state import (
    AssistantApiNotificationOutputRestrictionsOptOutStateCategoryState,
)


class AssistantApiNotificationOutputRestrictionsOptOutState(UniversalBaseModel):
    """
    Per category/category group notification opt out settings.
    """

    category_group_state: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiNotificationOutputRestrictionsOptOutStateCategoryGroupState]],
        FieldMetadata(alias="categoryGroupState"),
        pydantic.Field(alias="categoryGroupState"),
    ] = None
    category_state: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiNotificationOutputRestrictionsOptOutStateCategoryState]],
        FieldMetadata(alias="categoryState"),
        pydantic.Field(alias="categoryState"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
