

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_reminders_nlg_template_key import AssistantRemindersNlgTemplateKey


class AssistantRemindersAttachmentLink(UniversalBaseModel):
    link_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="linkUrl"),
        pydantic.Field(
            alias="linkUrl",
            description="REQUIRED. The link to surface to frontends (e.g., Hubpage, notifications.) This could also be a surface-specific deeplink (be sure to set `surface_type` accordingly.)",
        ),
    ] = None
    """
    REQUIRED. The link to surface to frontends (e.g., Hubpage, notifications.) This could also be a surface-specific deeplink (be sure to set `surface_type` accordingly.)
    """

    notification_text: typing_extensions.Annotated[
        typing.Optional[AssistantRemindersNlgTemplateKey],
        FieldMetadata(alias="notificationText"),
        pydantic.Field(
            alias="notificationText",
            description="REQUIRED. The text for the notification link button. Note: We cannot take nlp_generation.TemplateData yet due to cyclic dependency. The plan is to cut dependency from TemplateData to quality.actions.Reminder.",
        ),
    ] = None
    """
    REQUIRED. The text for the notification link button. Note: We cannot take nlp_generation.TemplateData yet due to cyclic dependency. The plan is to cut dependency from TemplateData to quality.actions.Reminder.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
