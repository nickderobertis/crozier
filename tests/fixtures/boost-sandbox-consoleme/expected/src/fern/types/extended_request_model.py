

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .change_model_array import ChangeModelArray
from .comment_model import CommentModel
from .request_model import RequestModel
from .user_model import UserModel


class ExtendedRequestModel(RequestModel):
    changes: ChangeModelArray
    requester_info: typing.Optional[UserModel] = None
    reviewer: typing.Optional[str] = None
    comments: typing.Optional[typing.List[CommentModel]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
