

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ResearchScienceSearchNavboostQueryInfo(UniversalBaseModel):
    """
    The information representing one navboost query for the dataset source_url.
    """

    imp_count: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="impCount"),
        pydantic.Field(
            alias="impCount", description="imp_count stores an estimate of the number of impressions for this tuple."
        ),
    ] = None
    """
    imp_count stores an estimate of the number of impressions for this tuple.
    """

    lcc_count: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="lccCount"),
        pydantic.Field(
            alias="lccCount",
            description="lcc_count stores an estimate of the number of long clicks for this tuple. NOTE: It is similar to query_doc_count, but calculated in different manner.",
        ),
    ] = None
    """
    lcc_count stores an estimate of the number of long clicks for this tuple. NOTE: It is similar to query_doc_count, but calculated in different manner.
    """

    query: typing.Optional[str] = pydantic.Field(default=None)
    """
    The query string.
    """

    query_count: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="queryCount"),
        pydantic.Field(alias="queryCount", description="The query_count stores the counts on this query."),
    ] = None
    """
    The query_count stores the counts on this query.
    """

    query_doc_count: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="queryDocCount"),
        pydantic.Field(
            alias="queryDocCount", description="The query_doc_count stores the number of long-clicks on this pair."
        ),
    ] = None
    """
    The query_doc_count stores the number of long-clicks on this pair.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
