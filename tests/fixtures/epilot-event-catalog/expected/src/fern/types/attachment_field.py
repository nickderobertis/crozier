

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_attachment import EventAttachment


class AttachmentField(UniversalBaseModel):
    """
    A schema field representing file attachments associated with the event.
    Present in schema_fields for events tagged with "attachment".
    """

    items: EventAttachment
    required: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether this field is required in the event payload
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
