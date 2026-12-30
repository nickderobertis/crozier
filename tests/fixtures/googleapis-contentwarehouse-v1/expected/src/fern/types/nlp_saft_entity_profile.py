

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_saft_entity_profile_alternate import NlpSaftEntityProfileAlternate
from .nlp_saft_entity_profile_attribute import NlpSaftEntityProfileAttribute
from .nlp_saft_entity_profile_collection_score_type import NlpSaftEntityProfileCollectionScoreType
from .nlp_saft_entity_profile_gender import NlpSaftEntityProfileGender
from .nlp_saft_entity_profile_keyword import NlpSaftEntityProfileKeyword
from .nlp_saft_entity_profile_nature import NlpSaftEntityProfileNature
from .nlp_saft_entity_profile_reference import NlpSaftEntityProfileReference
from .nlp_saft_entity_profile_related import NlpSaftEntityProfileRelated
from .nlp_saft_identifier import NlpSaftIdentifier
from .proto2bridge_message_set import Proto2BridgeMessageSet


class NlpSaftEntityProfile(UniversalBaseModel):
    """
    An entity profile contains a summary of the information about a single unique entity. Next available index: 46.
    """

    alternate: typing.Optional[typing.List[NlpSaftEntityProfileAlternate]] = None
    annotations: typing.Optional[Proto2BridgeMessageSet] = pydantic.Field(default=None)
    """
    Generic annotations.
    """

    attribute: typing.Optional[typing.List[NlpSaftEntityProfileAttribute]] = pydantic.Field(default=None)
    """
    List of attributes for the entity.
    """

    canonical_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="canonicalName"),
        pydantic.Field(alias="canonicalName", description="Canonical entity name."),
    ] = None
    """
    Canonical entity name.
    """

    collection_score_type: typing_extensions.Annotated[
        typing.Optional[NlpSaftEntityProfileCollectionScoreType],
        FieldMetadata(alias="collectionScoreType"),
        pydantic.Field(alias="collectionScoreType"),
    ] = None
    disambiguation: typing.Optional[str] = pydantic.Field(default=None)
    """
    Disambiguation phrase. The combination of entity name and disambiguation phrase should be unique within the corpus.
    """

    embedding: typing.Optional[typing.List[float]] = pydantic.Field(default=None)
    """
    Entity embeding vector, representing the entity in a dense low-dimensional embedding space.
    """

    frame: typing.Optional[str] = pydantic.Field(default=None)
    """
    Profile frame in binary SLING encoding.
    """

    gender: typing.Optional[NlpSaftEntityProfileGender] = pydantic.Field(default=None)
    """
    Gender of the entity.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique global id for entity.
    """

    identifier: typing.Optional[typing.List[NlpSaftIdentifier]] = pydantic.Field(default=None)
    """
    External identifiers for entity.
    """

    keyword: typing.Optional[typing.List[NlpSaftEntityProfileKeyword]] = None
    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Freebase MID for entity. This field should be the same as FREEBASE_MID identifier for the entity profile.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Representative name for entity.
    """

    name_language: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="nameLanguage"),
        pydantic.Field(alias="nameLanguage", description="Language for the name and disambiguation."),
    ] = None
    """
    Language for the name and disambiguation.
    """

    nature: typing.Optional[NlpSaftEntityProfileNature] = pydantic.Field(default=None)
    """
    Nature of the entity.
    """

    reference: typing.Optional[typing.List[NlpSaftEntityProfileReference]] = None
    related: typing.Optional[typing.List[NlpSaftEntityProfileRelated]] = None
    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Entity type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
