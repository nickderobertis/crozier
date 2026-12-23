

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_users_profile_response_data import GetUsersProfileResponseData


class GetUsersProfileResponse(UniversalBaseModel):
    success: typing.Optional[bool] = None
    data: typing.Optional[GetUsersProfileResponseData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
