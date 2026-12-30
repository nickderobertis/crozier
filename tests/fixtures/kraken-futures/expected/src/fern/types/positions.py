

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Positions(UniversalBaseModel):
    long_count: typing_extensions.Annotated[
        typing.List[int],
        FieldMetadata(alias="longCount"),
        pydantic.Field(alias="longCount", description="Array of counts for long positions"),
    ]
    """
    Array of counts for long positions
    """

    short_count: typing_extensions.Annotated[
        typing.List[int],
        FieldMetadata(alias="shortCount"),
        pydantic.Field(alias="shortCount", description="Array of counts for short positions"),
    ]
    """
    Array of counts for short positions
    """

    long_percent: typing_extensions.Annotated[
        typing.List[float],
        FieldMetadata(alias="longPercent"),
        pydantic.Field(alias="longPercent", description="Array of percentages for long positions"),
    ]
    """
    Array of percentages for long positions
    """

    short_percent: typing_extensions.Annotated[
        typing.List[float],
        FieldMetadata(alias="shortPercent"),
        pydantic.Field(alias="shortPercent", description="Array of percentages for short positions"),
    ]
    """
    Array of percentages for short positions
    """

    ratio: typing.List[float] = pydantic.Field()
    """
    Array of ratios between long and short positions
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
