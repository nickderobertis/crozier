

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_saft_identifier import NlpSaftIdentifier
from .nlp_saft_relation_kind import NlpSaftRelationKind
from .nlp_saft_relation_mention import NlpSaftRelationMention
from .proto2bridge_message_set import Proto2BridgeMessageSet


class NlpSaftRelation(UniversalBaseModel):
    """
    Relations between entities in the document. A relation is between two different entities in the document. A relation can have a number of mentions in the document. Next available id: 11
    """

    identifier: typing.Optional[NlpSaftIdentifier] = pydantic.Field(default=None)
    """
    External identifier for relation.
    """

    info: typing.Optional[Proto2BridgeMessageSet] = pydantic.Field(default=None)
    """
    Application-specific information about this relation.
    """

    kind: typing.Optional[NlpSaftRelationKind] = None
    mention: typing.Optional[typing.List[NlpSaftRelationMention]] = pydantic.Field(default=None)
    """
    Mentions of the relation in the document.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    Relation score.
    """

    source: typing.Optional[int] = pydantic.Field(default=None)
    """
    Source and target entity indices. These are indices into the entity array in the document. If this is an attribute relation the target is the index of a measure in the document.
    """

    target: typing.Optional[int] = None
    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Relation type.
    """

    type_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="typeId"),
        pydantic.Field(alias="typeId", description="Relation type id."),
    ] = None
    """
    Relation type id.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
