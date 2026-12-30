

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_saft_entity_gender import NlpSaftEntityGender
from .nlp_saft_entity_profile import NlpSaftEntityProfile
from .nlp_saft_entity_type import NlpSaftEntityType
from .nlp_saft_mention import NlpSaftMention
from .nlp_saft_referent import NlpSaftReferent
from .proto2bridge_message_set import Proto2BridgeMessageSet


class NlpSaftEntity(UniversalBaseModel):
    """
    Named entities in the document.
    """

    antecedent: typing.Optional[int] = pydantic.Field(default=None)
    """
    Antecedent for entity. This is used to make coreference chains before the mentions in the document are grouped by entity.
    """

    entity_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="entityType"),
        pydantic.Field(
            alias="entityType",
            description="Entity type (e.g. PER, ORG, LOC). WARNING: This field is deprecated. go/saft-replace-deprecated-entity-type",
        ),
    ] = None
    """
    Entity type (e.g. PER, ORG, LOC). WARNING: This field is deprecated. go/saft-replace-deprecated-entity-type
    """

    entity_type_probability: typing_extensions.Annotated[
        typing.Optional[typing.List[float]],
        FieldMetadata(alias="entityTypeProbability"),
        pydantic.Field(
            alias="entityTypeProbability",
            description="Probability distribution over entity types. These values correspond to Document.entity_label values: doc.entity[e].entity_type_probability[n] is the probability that the correct label for doc.entity[e] is doc.entity_label[n]. These probabilities sum to 1.0 (with possible rounding error). WARNING: This field is deprecated. go/saft-replace-deprecated-entity-type",
        ),
    ] = None
    """
    Probability distribution over entity types. These values correspond to Document.entity_label values: doc.entity[e].entity_type_probability[n] is the probability that the correct label for doc.entity[e] is doc.entity_label[n]. These probabilities sum to 1.0 (with possible rounding error). WARNING: This field is deprecated. go/saft-replace-deprecated-entity-type
    """

    gender: typing.Optional[NlpSaftEntityGender] = pydantic.Field(default=None)
    """
    Gender for entity.
    """

    info: typing.Optional[Proto2BridgeMessageSet] = pydantic.Field(default=None)
    """
    Application-specific information about this entity.
    """

    mention: typing.Optional[typing.List[NlpSaftMention]] = pydantic.Field(default=None)
    """
    Mentions of the entity in the document.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Representative entity name.
    """

    profile: typing.Optional[NlpSaftEntityProfile] = pydantic.Field(default=None)
    """
    Profile for entity.
    """

    referent: typing.Optional[NlpSaftReferent] = pydantic.Field(default=None)
    """
    Referent information for discourse context entities that are not mentioned in the document. These can be merged with mentioned entities during analysis if they are deemed to be coreferent. Entities with referents should not have any mentions if they do not corefer with anything. For example, when adding context entities to an input document prior to SAFT analysis, those entities should have a referent and no mentions.
    """

    representative_mention: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="representativeMention"),
        pydantic.Field(alias="representativeMention", description="Representative mention, as an index into mention."),
    ] = None
    """
    Representative mention, as an index into mention.
    """

    salience: typing.Optional[float] = pydantic.Field(default=None)
    """
    Score indicating the saliency (centrality) of this entity to the document.
    """

    type: typing.Optional[typing.List[NlpSaftEntityType]] = pydantic.Field(default=None)
    """
    Entity types of the entity. These can include SAFT types (/saft/location, /saft/art, /saft/other/living_thing, etc), collections types (/collection/tv_personalities, /collection/statistical_regions, etc), and more. This refers to the type of the entity itself: in "She is on TV", "She" refers to a specific actor, with type "/collection/tv_personalities". Cf. Mention.Type, which is the type of the referring mention.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
