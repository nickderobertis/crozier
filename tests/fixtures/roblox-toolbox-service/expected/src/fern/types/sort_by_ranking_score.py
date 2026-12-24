

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .filter_sort_range import FilterSortRange
from .ranking_type import RankingType
from .sortable_audience_type import SortableAudienceType


class SortByRankingScore(UniversalBaseModel):
    ranking_type: typing_extensions.Annotated[
        typing.Optional[RankingType], FieldMetadata(alias="rankingType"), pydantic.Field(alias="rankingType")
    ] = None
    sort_range: typing_extensions.Annotated[
        typing.Optional[FilterSortRange], FieldMetadata(alias="sortRange"), pydantic.Field(alias="sortRange")
    ] = None
    sortable_audience_type: typing_extensions.Annotated[
        typing.Optional[SortableAudienceType],
        FieldMetadata(alias="sortableAudienceType"),
        pydantic.Field(alias="sortableAudienceType"),
    ] = None
    audience_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="audienceName"), pydantic.Field(alias="audienceName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
