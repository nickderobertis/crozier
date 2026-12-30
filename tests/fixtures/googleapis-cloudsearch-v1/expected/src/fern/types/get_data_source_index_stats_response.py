

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .data_source_index_stats import DataSourceIndexStats


class GetDataSourceIndexStatsResponse(UniversalBaseModel):
    average_indexed_item_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="averageIndexedItemCount"),
        pydantic.Field(
            alias="averageIndexedItemCount",
            description="Average item count for the given date range for which billing is done.",
        ),
    ] = None
    """
    Average item count for the given date range for which billing is done.
    """

    stats: typing.Optional[typing.List[DataSourceIndexStats]] = pydantic.Field(default=None)
    """
    Summary of indexed item counts, one for each day in the requested range.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
