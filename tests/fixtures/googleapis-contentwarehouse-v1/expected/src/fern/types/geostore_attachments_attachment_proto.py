

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .proto2bridge_message_set import Proto2BridgeMessageSet


class GeostoreAttachmentsAttachmentProto(UniversalBaseModel):
    """
    An AttachmentProto contains structured data of a client-specified type. An attachment is uniquely identified by the combination of its attachment_id and client_name_space fields.
    """

    attachment_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="attachmentId"),
        pydantic.Field(
            alias="attachmentId",
            description="attachment_id distinguishes messages of the same type_id associated with the same feature. It can not be set to 0x0.",
        ),
    ] = None
    """
    attachment_id distinguishes messages of the same type_id associated with the same feature. It can not be set to 0x0.
    """

    client_name_space: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clientNameSpace"),
        pydantic.Field(
            alias="clientNameSpace",
            description="This field specifies a namespace identifier that can be used to track the sources of attachments in a human friendly format. Name spaces must be at most 64 characters long and must be composed entirely of alphanumeric characters, hyphens, and underscores. No other characters are allowed.",
        ),
    ] = None
    """
    This field specifies a namespace identifier that can be used to track the sources of attachments in a human friendly format. Name spaces must be at most 64 characters long and must be composed entirely of alphanumeric characters, hyphens, and underscores. No other characters are allowed.
    """

    comment: typing.Optional[str] = pydantic.Field(default=None)
    """
    comment is a human-readable string that is logged whenever this attachment is processed by the framework.
    """

    messages: typing.Optional[Proto2BridgeMessageSet] = pydantic.Field(default=None)
    """
    messages contains the structured data for this attachment. It should contain a single message with a type ID matching the value of the type_id field below.
    """

    type_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="typeId"),
        pydantic.Field(
            alias="typeId",
            description="type_id determines the type of the actual attachment that should be set in the messages MessageSet. It can not be set to 0x0.",
        ),
    ] = None
    """
    type_id determines the type of the actual attachment that should be set in the messages MessageSet. It can not be set to 0x0.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
