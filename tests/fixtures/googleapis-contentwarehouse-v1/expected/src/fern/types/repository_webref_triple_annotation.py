

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .knowledge_graph_triple import KnowledgeGraphTriple
from .proto2bridge_message_set import Proto2BridgeMessageSet
from .repository_webref_triple_mention import RepositoryWebrefTripleMention


class RepositoryWebrefTripleAnnotation(UniversalBaseModel):
    confidence_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="confidenceScore"),
        pydantic.Field(
            alias="confidenceScore",
            description="Triple annotation confidence_score (value between 0 and 1). Higher values correspond to higher confidence.",
        ),
    ] = None
    """
    Triple annotation confidence_score (value between 0 and 1). Higher values correspond to higher confidence.
    """

    is_implied: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isImplied"),
        pydantic.Field(
            alias="isImplied",
            description="The information in this triple is implied by other triple(s) in the document.",
        ),
    ] = None
    """
    The information in this triple is implied by other triple(s) in the document.
    """

    kg_verified: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="kgVerified"),
        pydantic.Field(
            alias="kgVerified",
            description="Set to true if this triple is present in the webref model as either a link or property value. This implies that the information is in the Knowledge Graph. Note that it can happen that a triple is in KG but not present in the webref model.",
        ),
    ] = None
    """
    Set to true if this triple is present in the webref model as either a link or property value. This implies that the information is in the Knowledge Graph. Note that it can happen that a triple is in KG but not present in the webref model.
    """

    mentions: typing.Optional[typing.List[RepositoryWebrefTripleMention]] = pydantic.Field(default=None)
    """
    Occurrences of the triple on the document
    """

    pred_mid: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="predMid"),
        pydantic.Field(
            alias="predMid",
            description="The mid of the predicate kg-property(-ies). In order, in the case of multihop links.",
        ),
    ] = None
    """
    The mid of the predicate kg-property(-ies). In order, in the case of multihop links.
    """

    stuff: typing.Optional[Proto2BridgeMessageSet] = pydantic.Field(default=None)
    """
    Generic container to hold additional data such as signals, debug data etc. Data that can be stored in this field and their TypeIds: repository_webref::evaluation::ECMDebug (TypeId 192627933), defined in repository/webref/evaluation/triple_annotations/triple-diff.proto Debugging data to be used in WebIt's ECM report.
    """

    triple: typing.Optional[KnowledgeGraphTriple] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(RepositoryWebrefTripleAnnotation)
