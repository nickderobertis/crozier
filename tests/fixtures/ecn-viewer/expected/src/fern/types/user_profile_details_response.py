

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .user_profile_details_response_userinfo_item import UserProfileDetailsResponseUserinfoItem


class UserProfileDetailsResponse(UniversalBaseModel):
    userinfo: typing.Optional[typing.List[UserProfileDetailsResponseUserinfoItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
