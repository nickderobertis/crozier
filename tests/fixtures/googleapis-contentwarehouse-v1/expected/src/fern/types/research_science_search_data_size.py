

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .research_science_search_data_size_unit import ResearchScienceSearchDataSizeUnit


class ResearchScienceSearchDataSize(UniversalBaseModel):
    """
    Data size information, consists of a numeric value and a unit. Next ID: 3
    """

    size: typing.Optional[float] = pydantic.Field(default=None)
    """
    Data size value, in the provided size unit
    """

    unit: typing.Optional[ResearchScienceSearchDataSizeUnit] = pydantic.Field(default=None)
    """
    The data size unit
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
