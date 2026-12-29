

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .load_strategy_max_type import LoadStrategyMaxType
from .load_strategy_type import LoadStrategyType


class LoadStrategy(UniversalBaseModel):
    """
    Load calculation strategy. Currently supports PERCENT_OF type.
    """

    type: typing.Optional[LoadStrategyType] = None
    max_type: typing_extensions.Annotated[
        typing.Optional[LoadStrategyMaxType], FieldMetadata(alias="maxType"), pydantic.Field(alias="maxType")
    ] = None
    percentage: typing.Optional[float] = None
    lookup_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lookupKey"),
        pydantic.Field(alias="lookupKey", description="Optional lookup key for dynamic percentages"),
    ] = None
    """
    Optional lookup key for dynamic percentages
    """

    round_to: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="roundTo"),
        pydantic.Field(alias="roundTo", description="Optional rounding (e.g., 5.0 for 5lb plates)"),
    ] = None
    """
    Optional rounding (e.g., 5.0 for 5lb plates)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
