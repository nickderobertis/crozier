

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_notification_output_restrictions_opt_out_state import (
    AssistantApiNotificationOutputRestrictionsOptOutState,
)


class AssistantApiNotificationOutputRestrictions(UniversalBaseModel):
    opt_out_state: typing_extensions.Annotated[
        typing.Optional[AssistantApiNotificationOutputRestrictionsOptOutState],
        FieldMetadata(alias="optOutState"),
        pydantic.Field(alias="optOutState"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
