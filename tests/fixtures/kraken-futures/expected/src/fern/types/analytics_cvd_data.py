

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AnalyticsCvdData(UniversalBaseModel):
    buy_volume: typing_extensions.Annotated[
        typing.List[float],
        FieldMetadata(alias="buyVolume"),
        pydantic.Field(alias="buyVolume", description="Array of buy volumes"),
    ]
    """
    Array of buy volumes
    """

    sell_volume: typing_extensions.Annotated[
        typing.List[float],
        FieldMetadata(alias="sellVolume"),
        pydantic.Field(alias="sellVolume", description="Array of sell volumes"),
    ]
    """
    Array of sell volumes
    """

    cvd: typing.List[float] = pydantic.Field()
    """
    Array of Cumulative Volume Delta values
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
