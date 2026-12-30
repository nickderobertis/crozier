

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_saft_mention_kind import NlpSaftMentionKind
from .nlp_saft_mention_nesting_relation import NlpSaftMentionNestingRelation
from .nlp_saft_mention_resolution import NlpSaftMentionResolution
from .nlp_saft_mention_role import NlpSaftMentionRole
from .nlp_saft_mention_type import NlpSaftMentionType
from .nlp_saft_phrase import NlpSaftPhrase
from .proto2bridge_message_set import Proto2BridgeMessageSet


class NlpSaftMention(UniversalBaseModel):
    """
    Mentions of the entity in the document.
    """

    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    Estimate of the confidence that this mention is in the correct cluster. Zero means this mention is probably in the wrong cluster, 1 means this mention is probably in the correct cluster. See nlp/saft/components/coreference/coreference-confidence.h for details about what "correct cluster" might mean.
    """

    info: typing.Optional[Proto2BridgeMessageSet] = pydantic.Field(default=None)
    """
    Application-specific information about this mention.
    """

    kind: typing.Optional[NlpSaftMentionKind] = None
    nesting_relation: typing_extensions.Annotated[
        typing.Optional[NlpSaftMentionNestingRelation],
        FieldMetadata(alias="nestingRelation"),
        pydantic.Field(alias="nestingRelation"),
    ] = None
    phrase: typing.Optional[NlpSaftPhrase] = pydantic.Field(default=None)
    """
    Phrase for the mention.
    """

    resolution: typing.Optional[NlpSaftMentionResolution] = pydantic.Field(default=None)
    """
    Mention-level resolution. This is used for encoding the meaning of the mention rather than the entity. For example, definite references and appositions are resolved to the mid for the concept rather than the entity.
    """

    role: typing.Optional[NlpSaftMentionRole] = None
    type: typing.Optional[NlpSaftMentionType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
