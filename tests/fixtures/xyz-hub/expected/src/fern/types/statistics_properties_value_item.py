

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class StatisticsPropertiesValueItem(UniversalBaseModel):
    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    Property key of the feature.
    """

    count: typing.Optional[float] = pydantic.Field(default=None)
    """
    Count of the features with the property.
    """

    searchable: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Specifies if the property is searchable.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
