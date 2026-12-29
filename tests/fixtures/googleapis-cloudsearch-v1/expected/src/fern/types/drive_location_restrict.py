

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .drive_location_restrict_type import DriveLocationRestrictType


class DriveLocationRestrict(UniversalBaseModel):
    """
    Drive location search restricts (e.g. "is:starred").
    """

    type: typing.Optional[DriveLocationRestrictType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
