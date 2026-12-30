

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .youtube_comments_api_comment_restriction_reason_reason import YoutubeCommentsApiCommentRestrictionReasonReason


class YoutubeCommentsApiCommentRestrictionReason(UniversalBaseModel):
    """
    The restriction issuers here identify "why" the restriction is issued. Most reasons are specific to one type of issuer but some of them are shared among multiple issuers.
    """

    reason: typing.Optional[YoutubeCommentsApiCommentRestrictionReasonReason] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
