

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_answers_intent_query_nimble_annotation_signals_annotation_source import (
    KnowledgeAnswersIntentQueryNimbleAnnotationSignalsAnnotationSource,
)


class KnowledgeAnswersIntentQueryNimbleAnnotationSignals(UniversalBaseModel):
    """
    Signals associated with NimbleAnnotator annotations.
    """

    annotation_source: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryNimbleAnnotationSignalsAnnotationSource],
        FieldMetadata(alias="annotationSource"),
        pydantic.Field(alias="annotationSource", description="Where the annotation has been read from."),
    ] = None
    """
    Where the annotation has been read from.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    A client-controlled identifier that the client can use to distinguish between different sets of annotations.
    """

    version: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Version identifier used to isolate different clients from each other. A client should intersect this list of versions with the ones the client is interested in, and use the annotation if the intersection is non-empty.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
