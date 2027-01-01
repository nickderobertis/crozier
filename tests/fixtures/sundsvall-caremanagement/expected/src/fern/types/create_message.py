

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .create_message_direction import CreateMessageDirection


class CreateMessage(UniversalBaseModel):
    """
    A new message in the errand's conversation
    """

    direction: CreateMessageDirection = pydantic.Field()
    """
    Direction: OUTBOUND = caseworker → applicant, INBOUND = applicant → caseworker
    """

    body: str = pydantic.Field()
    """
    Message text
    """

    author: typing.Optional[str] = pydantic.Field(default=None)
    """
    Author id (the caseworker's user id or the applicant's identifier)
    """

    in_reply_to_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="inReplyToId"),
        pydantic.Field(
            alias="inReplyToId",
            description="Id of the message this one replies to. Optional; when set it must reference a message on the same errand.",
        ),
    ] = None
    """
    Id of the message this one replies to. Optional; when set it must reference a message on the same errand.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
