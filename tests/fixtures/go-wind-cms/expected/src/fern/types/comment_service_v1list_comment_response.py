

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class CommentServiceV1ListCommentResponse(UniversalBaseModel):
    """
    回应 - 评论列表
    """

    items: typing.Optional[typing.List["CommentServiceV1Comment"]] = None
    total: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .comment_service_v1comment import CommentServiceV1Comment

update_forward_refs(CommentServiceV1ListCommentResponse, CommentServiceV1Comment=CommentServiceV1Comment)
