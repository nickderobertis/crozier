

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .estimated import Estimated
from .statistics_properties_value_item import StatisticsPropertiesValueItem


class StatisticsProperties(UniversalBaseModel):
    """
    The properties of the features of the space.
    """

    value: typing.Optional[typing.List[StatisticsPropertiesValueItem]] = None
    estimated: typing.Optional[Estimated] = None
    searchable: typing.Optional[str] = pydantic.Field(default=None)
    """
    Specifies the scope of searchability of the properties. One of NONE, PARTIAL, ALL.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
