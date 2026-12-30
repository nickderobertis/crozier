

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .incentive_detail_list import IncentiveDetailList


class IncentiveInfo(UniversalBaseModel):
    """
    The incentive details.
    """

    incentive_details: typing.Optional[IncentiveDetailList] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
