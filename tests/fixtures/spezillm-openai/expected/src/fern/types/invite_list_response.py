

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .invite import Invite
from .invite_list_response_object import InviteListResponseObject


class InviteListResponse(UniversalBaseModel):
    object: InviteListResponseObject = pydantic.Field()
    """
    The object type, which is always `list`
    """

    data: typing.List[Invite]
    first_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The first `invite_id` in the retrieved `list`
    """

    last_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The last `invite_id` in the retrieved `list`
    """

    has_more: typing.Optional[bool] = pydantic.Field(default=None)
    """
    The `has_more` property is used for pagination to indicate there are additional results.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
