

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .master_profile import MasterProfile
from .user_summary import UserSummary


class MasterProfileResponseData(UniversalBaseModel):
    profile: typing.Optional[MasterProfile] = None
    summary: typing.Optional[UserSummary] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
