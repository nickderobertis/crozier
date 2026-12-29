

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ExternalApiElasticSearchParams(UniversalBaseModel):
    """
    The search parameters to use for the ELASTIC_SEARCH spec.

    This data type is not supported in Gemini API.
    """

    index: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ElasticSearch index to use.
    """

    num_hits: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numHits"),
        pydantic.Field(
            alias="numHits",
            description="Optional. Number of hits (chunks) to request. When specified, it is passed to Elasticsearch as the `num_hits` param.",
        ),
    ] = None
    """
    Optional. Number of hits (chunks) to request. When specified, it is passed to Elasticsearch as the `num_hits` param.
    """

    search_template: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="searchTemplate"),
        pydantic.Field(alias="searchTemplate", description="The ElasticSearch search template to use."),
    ] = None
    """
    The ElasticSearch search template to use.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
