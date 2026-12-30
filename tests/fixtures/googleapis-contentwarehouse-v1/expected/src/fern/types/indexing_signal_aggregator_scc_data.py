

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_signal_aggregator_scc_signal import IndexingSignalAggregatorSccSignal


class IndexingSignalAggregatorSccData(UniversalBaseModel):
    parent_pattern: typing_extensions.Annotated[
        typing.Optional[IndexingSignalAggregatorSccSignal],
        FieldMetadata(alias="parentPattern"),
        pydantic.Field(alias="parentPattern"),
    ] = None
    pattern: typing.Optional[IndexingSignalAggregatorSccSignal] = pydantic.Field(default=None)
    """
    The most immediate pattern data.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
