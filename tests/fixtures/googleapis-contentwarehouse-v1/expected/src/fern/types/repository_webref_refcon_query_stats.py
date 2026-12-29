

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefRefconQueryStats(UniversalBaseModel):
    """
    Contains high level search query statistics of the document.
    """

    aggregated_query_count: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="aggregatedQueryCount"),
        pydantic.Field(
            alias="aggregatedQueryCount",
            description="Total query count for the document from all the query terms. Can be used to estimate the popularity of the document.",
        ),
    ] = None
    """
    Total query count for the document from all the query terms. Can be used to estimate the popularity of the document.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
