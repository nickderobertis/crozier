

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .youtube_comments_api_comment_moderated_restriction_auto_mod_decision_enforcement import (
    YoutubeCommentsApiCommentModeratedRestrictionAutoModDecisionEnforcement,
)
from .youtube_comments_api_comment_moderated_restriction_status import (
    YoutubeCommentsApiCommentModeratedRestrictionStatus,
)
from .youtube_comments_api_comment_restriction_issuer import YoutubeCommentsApiCommentRestrictionIssuer
from .youtube_comments_api_comment_restriction_reason import YoutubeCommentsApiCommentRestrictionReason


class YoutubeCommentsApiCommentModeratedRestriction(UniversalBaseModel):
    """
    Data representing a comment moderated restriction. A moderated comment is hidden from all viewers except for comment author. A comment can be moderated due to multiple moderated restrictions from multiple issuers. Each is represented by a CommentModeratedRestriction entry which is uniquely identified by the external comment id and the create time in the storage. Conceptually, there should be exactly one moderated restriction for a specific reason per issuer per reviewable value and this constraint will be enforced in the Comment API endpoints. For more context see go/yt-comment-restriction-data-model ## Next id: 11. ## Spanner primary key attributes
    """

    auto_mod_enforcements: typing_extensions.Annotated[
        typing.Optional[typing.List[YoutubeCommentsApiCommentModeratedRestrictionAutoModDecisionEnforcement]],
        FieldMetadata(alias="autoModEnforcements"),
        pydantic.Field(
            alias="autoModEnforcements",
            description="Live chat auto moderation only. The HOLD decisions and whether they are enforced correspondingly.",
        ),
    ] = None
    """
    Live chat auto moderation only. The HOLD decisions and whether they are enforced correspondingly.
    """

    create_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createTime"),
        pydantic.Field(alias="createTime", description="Required. The creation time of this restriction."),
    ] = None
    """
    Required. The creation time of this restriction.
    """

    external_comment_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="externalCommentId"),
        pydantic.Field(
            alias="externalCommentId",
            description="Required. The external ID of the comment that this restriction described.",
        ),
    ] = None
    """
    Required. The external ID of the comment that this restriction described.
    """

    issuer: typing.Optional[YoutubeCommentsApiCommentRestrictionIssuer] = pydantic.Field(default=None)
    """
    Required. The system who moderated the comment. For CommentModeratedRestriction all issuer enums apply."Issuer" is different from the grouping for permission check, which will be enforced via Boq Scaffolding RpcSecurityPolicy.
    """

    reason: typing.Optional[YoutubeCommentsApiCommentRestrictionReason] = pydantic.Field(default=None)
    """
    Required. The specific restriction reason why the comment is moderated. When Automod issues multiple HOLD decisions for a chat message, they always share the same reason.
    """

    reviewable: typing.Optional[bool] = pydantic.Field(default=None)
    """
    True if moderation comes from T&S, Automod, and some of channel owner settings and comments will be put into "Held For Review" queue for channel owner review. After any creator review, this restriction will remain in this status to capture the original restriction. True maps to ModerationState=HOLD in Stanza. False if moderation results from channel owner manual opertation or author in hidden user list, and maps to ModerationState=REJECTED in Stanza.
    """

    status: typing.Optional[YoutubeCommentsApiCommentModeratedRestrictionStatus] = pydantic.Field(default=None)
    """
    Required. For moderated restriction on comment and live chat but not issued by Automod, the field should be always set to ACTIVE. For Automod moderation on live chat, the restriction is active as long as one of the HOLD decisions is enforced. Can only be changed by upcoming QPS threshold configuration changes and backfills.
    """

    update_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="updateTime"),
        pydantic.Field(alias="updateTime", description="The timestamp when this restriction is updated."),
    ] = None
    """
    The timestamp when this restriction is updated.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
