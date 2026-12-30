

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityNavboostCrapsStatsWithWeightsProto(UniversalBaseModel):
    hi: typing.Optional[float] = None
    kind: typing.Optional[int] = None
    lo: typing.Optional[float] = None
    mean: typing.Optional[float] = None
    median: typing.Optional[float] = None
    n: typing.Optional[int] = None
    pc10: typing.Optional[float] = None
    pc25: typing.Optional[float] = None
    pc75: typing.Optional[float] = None
    pc90: typing.Optional[float] = None
    std_error: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="stdError"), pydantic.Field(alias="stdError")
    ] = None
    stddev: typing.Optional[float] = None
    var_of_mean: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="varOfMean"), pydantic.Field(alias="varOfMean")
    ] = None
    variance: typing.Optional[float] = None
    weighted_n: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="weightedN"), pydantic.Field(alias="weightedN")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
