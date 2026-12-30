

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .rag_retrieval_config import RagRetrievalConfig
from .vertex_rag_store_rag_resource import VertexRagStoreRagResource


class VertexRagStore(UniversalBaseModel):
    """
    Retrieve from Vertex RAG Store for grounding.

    This data type is not supported in Gemini API.
    """

    rag_corpora: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="ragCorpora"),
        pydantic.Field(alias="ragCorpora", description="Optional. Deprecated. Please use rag_resources instead."),
    ] = None
    """
    Optional. Deprecated. Please use rag_resources instead.
    """

    rag_resources: typing_extensions.Annotated[
        typing.Optional[typing.List[VertexRagStoreRagResource]],
        FieldMetadata(alias="ragResources"),
        pydantic.Field(
            alias="ragResources",
            description="Optional. The representation of the rag source. It can be used to specify corpus only or ragfiles. Currently only support one corpus or multiple files from one corpus. In the future we may open up multiple corpora support.",
        ),
    ] = None
    """
    Optional. The representation of the rag source. It can be used to specify corpus only or ragfiles. Currently only support one corpus or multiple files from one corpus. In the future we may open up multiple corpora support.
    """

    rag_retrieval_config: typing_extensions.Annotated[
        typing.Optional[RagRetrievalConfig],
        FieldMetadata(alias="ragRetrievalConfig"),
        pydantic.Field(alias="ragRetrievalConfig", description="Optional. The retrieval config for the Rag query."),
    ] = None
    """
    Optional. The retrieval config for the Rag query.
    """

    similarity_top_k: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="similarityTopK"),
        pydantic.Field(
            alias="similarityTopK", description="Optional. Number of top k results to return from the selected corpora."
        ),
    ] = None
    """
    Optional. Number of top k results to return from the selected corpora.
    """

    store_context: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="storeContext"),
        pydantic.Field(
            alias="storeContext",
            description="Optional. Currently only supported for Gemini Multimodal Live API. In Gemini Multimodal Live API, if `store_context` bool is specified, Gemini will leverage it to automatically memorize the interactions between the client and Gemini, and retrieve context when needed to augment the response generation for users' ongoing and future interactions.",
        ),
    ] = None
    """
    Optional. Currently only supported for Gemini Multimodal Live API. In Gemini Multimodal Live API, if `store_context` bool is specified, Gemini will leverage it to automatically memorize the interactions between the client and Gemini, and retrieve context when needed to augment the response generation for users' ongoing and future interactions.
    """

    vector_distance_threshold: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="vectorDistanceThreshold"),
        pydantic.Field(
            alias="vectorDistanceThreshold",
            description="Optional. Only return results with vector distance smaller than the threshold.",
        ),
    ] = None
    """
    Optional. Only return results with vector distance smaller than the threshold.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
