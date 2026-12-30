

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_contact_prompt_settings_contact_active_state import (
    SocialGraphApiProtoContactPromptSettingsContactActiveState,
)


class SocialGraphApiProtoContactPromptSettings(UniversalBaseModel):
    contact_active_state: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoContactPromptSettingsContactActiveState],
        FieldMetadata(alias="contactActiveState"),
        pydantic.Field(
            alias="contactActiveState",
            description="Indicates if any reminders are active for entire contact. This will affect both connection reminders and date reminders such as birthday reminders. This is required.",
        ),
    ] = None
    """
    Indicates if any reminders are active for entire contact. This will affect both connection reminders and date reminders such as birthday reminders. This is required.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
