

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2
from ...types.user import User
from .get_users_profile_response_data_stats import GetUsersProfileResponseDataStats


class GetUsersProfileResponseData(User):
    stats: typing.Optional[GetUsersProfileResponseDataStats] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
