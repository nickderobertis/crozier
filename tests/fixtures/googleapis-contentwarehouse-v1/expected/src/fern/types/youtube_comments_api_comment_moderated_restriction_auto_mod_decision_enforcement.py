

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .youtube_comments_api_comment_moderated_restriction_auto_mod_decision_enforcement_name import (
    YoutubeCommentsApiCommentModeratedRestrictionAutoModDecisionEnforcementName,
)


class YoutubeCommentsApiCommentModeratedRestrictionAutoModDecisionEnforcement(UniversalBaseModel):
    """
    Whether a HOLD decision is enforced based on the decision name and QPS requirement. For LiveChat, there could be multiple Automod moderations generated at chat message creation time. Only HOLD decisions are persisted. At most one HOLD decision can be enforced based on write QPS.
    """

    enforced: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not the decision is enforced.
    """

    name: typing.Optional[YoutubeCommentsApiCommentModeratedRestrictionAutoModDecisionEnforcementName] = pydantic.Field(
        default=None
    )
    """
    Current the enforcement rule depends on live chat write QPS at chat message creation time. Enforce MEDIAN when QPS<=4. Enforce HIGH_RECALL when QPS>4 AND QPS<=10. Enforce ULTRA_HIGH_RECALL when QPS>10.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
