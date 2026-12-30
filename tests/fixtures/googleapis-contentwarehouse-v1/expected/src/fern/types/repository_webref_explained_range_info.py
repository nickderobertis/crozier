

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_explained_range_info_explained_range import RepositoryWebrefExplainedRangeInfoExplainedRange
from .repository_webref_explained_range_info_geo_query_coverage import (
    RepositoryWebrefExplainedRangeInfoGeoQueryCoverage,
)


class RepositoryWebrefExplainedRangeInfo(UniversalBaseModel):
    """
    Information about all ranges explained by the entity or any other entity it implies. For example, the Zurich entity may explain both tokens "Zurich" and "Switzerland" in [FIFA Zurich Switzerland], the first directly, the other via implication. Only used in the context of query annotation.
    """

    explained_range: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefExplainedRangeInfoExplainedRange]],
        FieldMetadata(alias="explainedRange"),
        pydantic.Field(alias="explainedRange", description="All ranges explained by the entity."),
    ] = None
    """
    All ranges explained by the entity.
    """

    geo_query_coverage: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefExplainedRangeInfoGeoQueryCoverage],
        FieldMetadata(alias="geoQueryCoverage"),
        pydantic.Field(alias="geoQueryCoverage"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
