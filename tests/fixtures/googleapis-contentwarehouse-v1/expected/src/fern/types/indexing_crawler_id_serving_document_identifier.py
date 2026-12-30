

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class IndexingCrawlerIdServingDocumentIdentifier(UniversalBaseModel):
    double_indexing_experiment_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="doubleIndexingExperimentId"),
        pydantic.Field(
            alias="doubleIndexingExperimentId",
            description="Only for double indexing experiments. This field is set for duplicated documents so that docjoin users will not see duplicated docs.",
        ),
    ] = None
    """
    Only for double indexing experiments. This field is set for duplicated documents so that docjoin users will not see duplicated docs.
    """

    dup_experiment_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="dupExperimentId"),
        pydantic.Field(
            alias="dupExperimentId",
            description="Only for Experimental clusters, not relevant for production serving data: Index-Dups can run experiments in Quality Clusters where different versions of the same document (e.g. with different signals) are serving in parallel. They are uniquely identified by the dup-experiment-IDs. This is for experimental clusters only. In prod-versions the member will not be set.",
        ),
    ] = None
    """
    Only for Experimental clusters, not relevant for production serving data: Index-Dups can run experiments in Quality Clusters where different versions of the same document (e.g. with different signals) are serving in parallel. They are uniquely identified by the dup-experiment-IDs. This is for experimental clusters only. In prod-versions the member will not be set.
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    The primary identifier of a production document is the document key, which is the same as the row-key in Alexandria, and represents a URL and its crawling context. The document key is the unique identifier for each document, but multiple document keys can cover the same URL (e.g. crawled with different device types). In your production code, please always assume that the document key is the only way to uniquely identify a document. Link for more background information: http://go/url The document key is populated for all docs in indexing since 2014-03. ## Recommended way of reading: const string& doc_key = cdoc.doc().id().key(); ## CHECK(!doc_key.empty()); Note: For older DocJoins (e.g. historical DocJoins), the field is not populated. In those scenarios it is recommended to use the function 'GetDocumentKeyFromCompositeDoc' in '//indexing/crawler_id/utils/compositedoc/compositedoc_util.h' instead.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
