

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AnalyticsTopTrader(UniversalBaseModel):
    open_interest: typing_extensions.Annotated[
        typing.List[float],
        FieldMetadata(alias="openInterest"),
        pydantic.Field(alias="openInterest", description="Array of open interest values"),
    ]
    """
    Array of open interest values
    """

    long_count: typing_extensions.Annotated[
        typing.List[int],
        FieldMetadata(alias="longCount"),
        pydantic.Field(alias="longCount", description="Array of long counts"),
    ]
    """
    Array of long counts
    """

    short_count: typing_extensions.Annotated[
        typing.List[int],
        FieldMetadata(alias="shortCount"),
        pydantic.Field(alias="shortCount", description="Array of short counts"),
    ]
    """
    Array of short counts
    """

    long_percent: typing_extensions.Annotated[
        typing.List[float],
        FieldMetadata(alias="longPercent"),
        pydantic.Field(alias="longPercent", description="Array of long percentage values"),
    ]
    """
    Array of long percentage values
    """

    short_percent: typing_extensions.Annotated[
        typing.List[float],
        FieldMetadata(alias="shortPercent"),
        pydantic.Field(alias="shortPercent", description="Array of short percentage values"),
    ]
    """
    Array of short percentage values
    """

    ratio: typing.List[float] = pydantic.Field()
    """
    Array of ratio values
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
