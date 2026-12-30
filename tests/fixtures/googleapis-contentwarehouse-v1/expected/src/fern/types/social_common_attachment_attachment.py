

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .embeds_embed_client_item import EmbedsEmbedClientItem


class SocialCommonAttachmentAttachment(UniversalBaseModel):
    """
    An Attachment represents a linked entity associated with a piece of social content. This may be a 1st-party or 3rd-party entity. In the Papyrus context, an Attachment is part of a Cent, and sits alongside the main content of the cent, which is represented as a sequence of Segments. Right now an Attachment is just a wrapper around an Embed, but we provide the extra layer of abstraction since, as Embeds move to separate storage in Briefcase, we may want to add additional fields that are not part of the Embed proper, but that (for example) relate to the usage of the linked content within the particular post/cent.
    """

    embed_item: typing_extensions.Annotated[
        typing.Optional[EmbedsEmbedClientItem],
        FieldMetadata(alias="embedItem"),
        pydantic.Field(alias="embedItem", description="An embed represents an external entity. See go/es-embeds."),
    ] = None
    """
    An embed represents an external entity. See go/es-embeds.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    An id to uniquely identify an attachment when several attachments are in a collection.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
