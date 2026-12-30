

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_sciencelit_retrieval_query_encoding_debug_info import NlpSciencelitRetrievalQueryEncodingDebugInfo
from .research_scam_query_response import ResearchScamQueryResponse


class NlpSciencelitRetrievalSearchResultSetDebugInfo(UniversalBaseModel):
    """
    Optionally returned by Delver API in the response's debug_info field.
    """

    query_encoding: typing_extensions.Annotated[
        typing.Optional[NlpSciencelitRetrievalQueryEncodingDebugInfo],
        FieldMetadata(alias="queryEncoding"),
        pydantic.Field(alias="queryEncoding"),
    ] = None
    scam_response: typing_extensions.Annotated[
        typing.Optional[ResearchScamQueryResponse],
        FieldMetadata(alias="scamResponse"),
        pydantic.Field(alias="scamResponse"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
