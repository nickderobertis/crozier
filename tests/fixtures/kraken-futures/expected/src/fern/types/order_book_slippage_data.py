

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class OrderBookSlippageData(UniversalBaseModel):
    slippage1k: typing_extensions.Annotated[
        typing.List[float],
        FieldMetadata(alias="slippage_1k"),
        pydantic.Field(alias="slippage_1k", description="Array of slippage values for 1,000 units"),
    ]
    """
    Array of slippage values for 1,000 units
    """

    slippage10k: typing_extensions.Annotated[
        typing.List[float],
        FieldMetadata(alias="slippage_10k"),
        pydantic.Field(alias="slippage_10k", description="Array of slippage values for 10,000 units"),
    ]
    """
    Array of slippage values for 10,000 units
    """

    slippage100k: typing_extensions.Annotated[
        typing.List[float],
        FieldMetadata(alias="slippage_100k"),
        pydantic.Field(alias="slippage_100k", description="Array of slippage values for 100,000 units"),
    ]
    """
    Array of slippage values for 100,000 units
    """

    slippage1m: typing_extensions.Annotated[
        typing.List[float],
        FieldMetadata(alias="slippage_1m"),
        pydantic.Field(alias="slippage_1m", description="Array of slippage values for 1,000,000 units"),
    ]
    """
    Array of slippage values for 1,000,000 units
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
