

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .drive_follow_up_restrict_type import DriveFollowUpRestrictType


class DriveFollowUpRestrict(UniversalBaseModel):
    """
    Drive follow-up search restricts (e.g. "followup:suggestions").
    """

    type: typing.Optional[DriveFollowUpRestrictType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
