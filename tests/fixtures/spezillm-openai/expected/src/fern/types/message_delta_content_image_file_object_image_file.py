

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .message_delta_content_image_file_object_image_file_detail import MessageDeltaContentImageFileObjectImageFileDetail


class MessageDeltaContentImageFileObjectImageFile(UniversalBaseModel):
    file_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The [File](/docs/api-reference/files) ID of the image in the message content. Set `purpose="vision"` when uploading the File if you need to later display the file content.
    """

    detail: typing.Optional[MessageDeltaContentImageFileObjectImageFileDetail] = pydantic.Field(default=None)
    """
    Specifies the detail level of the image if specified by the user. `low` uses fewer tokens, you can opt in to high resolution using `high`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
