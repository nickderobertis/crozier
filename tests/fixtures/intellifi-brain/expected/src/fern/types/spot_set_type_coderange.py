

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .spot_set_type_coderange_type import SpotSetTypeCoderangeType


class SpotSetTypeCoderange(UniversalBaseModel):
    end: typing.Optional[str] = pydantic.Field(default=None)
    """
    End of the code range
    """

    start: typing.Optional[str] = pydantic.Field(default=None)
    """
    Start of the code range
    """

    type: typing.Optional[SpotSetTypeCoderangeType] = pydantic.Field(default=None)
    """
    Spot set type `coderange`; Matches all Items codes if within specified range as specified by this set
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
