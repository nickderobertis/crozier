

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_attachment_s3ref import EventAttachmentS3Ref


class EventAttachment(UniversalBaseModel):
    """
    A file attachment associated with an event
    """

    entity_id: str = pydantic.Field()
    """
    Entity ID of the file
    """

    filename: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the file
    """

    mime_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    MIME type of the file (e.g., application/pdf)
    """

    size_bytes: typing.Optional[int] = pydantic.Field(default=None)
    """
    File size in bytes
    """

    s3ref: typing.Optional[EventAttachmentS3Ref] = pydantic.Field(default=None)
    """
    S3 reference for the file content
    """

    version_index: int = pydantic.Field()
    """
    File version index (always 0 for newly created files)
    """

    readable_size: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human-readable file size (e.g., "200 KB")
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
