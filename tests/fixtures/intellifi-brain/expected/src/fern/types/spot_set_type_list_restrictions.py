

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SpotSetTypeListRestrictions(UniversalBaseModel):
    """
    Restrict changes spot and brain.
    """

    allow_server_edit: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Server can change this set.
    """

    allow_spot_edit: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Spots can change set, differences from the brain server will be merged with the device
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
