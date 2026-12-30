

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .external_api import ExternalApi
from .vertex_ai_search import VertexAiSearch
from .vertex_rag_store import VertexRagStore


class Retrieval(UniversalBaseModel):
    """
    Defines a retrieval tool that model can call to access external knowledge.

    This data type is not supported in Gemini API.
    """

    disable_attribution: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="disableAttribution"),
        pydantic.Field(
            alias="disableAttribution", description="Optional. Deprecated. This option is no longer supported."
        ),
    ] = None
    """
    Optional. Deprecated. This option is no longer supported.
    """

    external_api: typing_extensions.Annotated[
        typing.Optional[ExternalApi],
        FieldMetadata(alias="externalApi"),
        pydantic.Field(alias="externalApi", description="Use data source powered by external API for grounding."),
    ] = None
    """
    Use data source powered by external API for grounding.
    """

    vertex_ai_search: typing_extensions.Annotated[
        typing.Optional[VertexAiSearch],
        FieldMetadata(alias="vertexAiSearch"),
        pydantic.Field(alias="vertexAiSearch", description="Set to use data source powered by Vertex AI Search."),
    ] = None
    """
    Set to use data source powered by Vertex AI Search.
    """

    vertex_rag_store: typing_extensions.Annotated[
        typing.Optional[VertexRagStore],
        FieldMetadata(alias="vertexRagStore"),
        pydantic.Field(
            alias="vertexRagStore",
            description="Set to use data source powered by Vertex RAG store. User data is uploaded via the VertexRagDataService.",
        ),
    ] = None
    """
    Set to use data source powered by Vertex RAG store. User data is uploaded via the VertexRagDataService.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
