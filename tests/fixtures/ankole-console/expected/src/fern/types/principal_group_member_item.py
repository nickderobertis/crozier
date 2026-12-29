

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .principal_group_member_item_status import PrincipalGroupMemberItemStatus
from .principal_group_member_item_type import PrincipalGroupMemberItemType


class PrincipalGroupMemberItem(UniversalBaseModel):
    avatar_url: typing.Optional[str] = None
    display_name: typing.Optional[str] = None
    member_since: typing.Optional[str] = pydantic.Field(default=None)
    """
    Stored membership timestamp; null for evaluated computed members
    """

    status: PrincipalGroupMemberItemStatus
    type: PrincipalGroupMemberItemType
    uid: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
