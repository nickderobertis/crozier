

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class IndexingSignalAggregatorAdaptiveIntervalData(UniversalBaseModel):
    """
    State data for AdaptiveFrequencyEstimator
    """

    clicks_good_interval: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="clicksGoodInterval"), pydantic.Field(alias="clicksGoodInterval")
    ] = None
    clicks_good_prior_weight: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="clicksGoodPriorWeight"),
        pydantic.Field(alias="clicksGoodPriorWeight"),
    ] = None
    clicks_total_interval: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="clicksTotalInterval"), pydantic.Field(alias="clicksTotalInterval")
    ] = None
    clicks_total_prior_weight: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="clicksTotalPriorWeight"),
        pydantic.Field(alias="clicksTotalPriorWeight"),
    ] = None
    ctrwi_interval: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="ctrwiInterval"), pydantic.Field(alias="ctrwiInterval")
    ] = None
    ctrwi_prior_weight: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="ctrwiPriorWeight"), pydantic.Field(alias="ctrwiPriorWeight")
    ] = None
    dwells_interval: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="dwellsInterval"), pydantic.Field(alias="dwellsInterval")
    ] = None
    dwells_prior_weight: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="dwellsPriorWeight"), pydantic.Field(alias="dwellsPriorWeight")
    ] = None
    lu_dwells_interval: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="luDwellsInterval"), pydantic.Field(alias="luDwellsInterval")
    ] = None
    lu_dwells_prior_weight: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="luDwellsPriorWeight"), pydantic.Field(alias="luDwellsPriorWeight")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
