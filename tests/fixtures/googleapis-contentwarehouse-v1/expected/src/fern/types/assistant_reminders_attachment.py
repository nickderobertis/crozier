

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_reminders_attachment_link import AssistantRemindersAttachmentLink
from .assistant_reminders_attachment_surface_type_item import AssistantRemindersAttachmentSurfaceTypeItem


class AssistantRemindersAttachment(UniversalBaseModel):
    """
    Proto descrbing an attachment to an Assistant Reminder. If the attachment has different behavior on different surfaces (e.g., deeplinks), there will be multiple attachments attach to the Reminder. Each of them will specify the surface type and the corresponding deeplink.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    REQUIRED. An unique identifier for the attachment. We have a plan to index this field, so it's marked as REQUIRED. Chat with opa-reminders-eng@ if you have a use case without an attachment ID.
    """

    link: typing.Optional[AssistantRemindersAttachmentLink] = None
    surface_type: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantRemindersAttachmentSurfaceTypeItem]],
        FieldMetadata(alias="surfaceType"),
        pydantic.Field(alias="surfaceType", description="REQUIRED. Surface types this attachment should be shown."),
    ] = None
    """
    REQUIRED. Surface types this attachment should be shown.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
