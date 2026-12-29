

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .proto2bridge_message_set import Proto2BridgeMessageSet
from .repository_webref_document_metadata import RepositoryWebrefDocumentMetadata


class RepositoryWebrefWebrefDocumentInfo(UniversalBaseModel):
    """
    All information that applies globally to the document. Next available tag: 11
    """

    document_metadata: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefDocumentMetadata],
        FieldMetadata(alias="documentMetadata"),
        pydantic.Field(
            alias="documentMetadata",
            description="Information about the document copied from the docjoin. This will never be populated when WebrefEntities appears inside a CompositeDoc, but may we used when it stands alone.",
        ),
    ] = None
    """
    Information about the document copied from the docjoin. This will never be populated when WebrefEntities appears inside a CompositeDoc, but may we used when it stands alone.
    """

    extensions: typing.Optional[Proto2BridgeMessageSet] = pydantic.Field(default=None)
    """
    Optional extensions (e.g. taxonomic classifications).
    """

    webref_parsed_content_sentence: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="webrefParsedContentSentence"),
        pydantic.Field(
            alias="webrefParsedContentSentence",
            description="The content (CONTENT section 0) as parsed by WebrefParser. Only used by //r/w/postprocessing/idf/idf-pipeline for document ngram idf computation. Populated when the annotator is run with webref_populate_parsed_content Each webref_parsed_content_sentence represents one sentence of the context where saft annotations were used to determine the sentence boundaries. See r/w/universal/processors/saft/saft-sentence-helper.h for details.",
        ),
    ] = None
    """
    The content (CONTENT section 0) as parsed by WebrefParser. Only used by //r/w/postprocessing/idf/idf-pipeline for document ngram idf computation. Populated when the annotator is run with webref_populate_parsed_content Each webref_parsed_content_sentence represents one sentence of the context where saft annotations were used to determine the sentence boundaries. See r/w/universal/processors/saft/saft-sentence-helper.h for details.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(RepositoryWebrefWebrefDocumentInfo)
