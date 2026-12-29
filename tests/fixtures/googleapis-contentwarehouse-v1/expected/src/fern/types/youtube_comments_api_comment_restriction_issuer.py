

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .youtube_comments_api_comment_restriction_issuer_channel_moderator_details import (
    YoutubeCommentsApiCommentRestrictionIssuerChannelModeratorDetails,
)
from .youtube_comments_api_comment_restriction_issuer_channel_owner_details import (
    YoutubeCommentsApiCommentRestrictionIssuerChannelOwnerDetails,
)
from .youtube_comments_api_comment_restriction_issuer_issuer import YoutubeCommentsApiCommentRestrictionIssuerIssuer


class YoutubeCommentsApiCommentRestrictionIssuer(UniversalBaseModel):
    """
    The restriction issuers here identify "who" issues the restriction. It represents restriction granularity at the issuer level so restrictions from different issuers will not override each other.
    """

    channel_moderator_details: typing_extensions.Annotated[
        typing.Optional[YoutubeCommentsApiCommentRestrictionIssuerChannelModeratorDetails],
        FieldMetadata(alias="channelModeratorDetails"),
        pydantic.Field(
            alias="channelModeratorDetails", description="Only set when the issuer type is CHANNEL_MODERATOR."
        ),
    ] = None
    """
    Only set when the issuer type is CHANNEL_MODERATOR.
    """

    channel_owner_details: typing_extensions.Annotated[
        typing.Optional[YoutubeCommentsApiCommentRestrictionIssuerChannelOwnerDetails],
        FieldMetadata(alias="channelOwnerDetails"),
        pydantic.Field(alias="channelOwnerDetails", description="Only set when the issuer type is CHANNEL_OWNER."),
    ] = None
    """
    Only set when the issuer type is CHANNEL_OWNER.
    """

    issuer: typing.Optional[YoutubeCommentsApiCommentRestrictionIssuerIssuer] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
