

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_answers_intent_query_identifier import KnowledgeAnswersIntentQueryIdentifier
from .nlp_meaning_component_specific_contracts import NlpMeaningComponentSpecificContracts
from .nlp_meaning_meaning_remodelings import NlpMeaningMeaningRemodelings


class KnowledgeAnswersEntityType(UniversalBaseModel):
    """
    An EntityType configures a value whose type is intended to be an entity. Entities may be specified using either the collection(s) to which they belong, or explicitly via a list of KG-ids. Both collections and ids can be specified, in which case the type will be the union of the id(s) and all mids within the collection(s). Next available tag: 10
    """

    collection: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    This field specifies that containing entity must be: - in *any* 'collection' if 'in_all_collections' is false (default) - in *every* 'collection' if 'in_all_collections' is true. The collection field contains strings of the form '/collection/'. If no collections are specified, this value can be filled with any entity. A collection specified as an empty string has a special meaning for Aqua induction, which is that the type includes all entities.
    """

    component_specific_contracts: typing_extensions.Annotated[
        typing.Optional[NlpMeaningComponentSpecificContracts],
        FieldMetadata(alias="componentSpecificContracts"),
        pydantic.Field(
            alias="componentSpecificContracts",
            description="Contains data about the contracts that this ValueType level is available for. For more information see go/contract-based-conformance.",
        ),
    ] = None
    """
    Contains data about the contracts that this ValueType level is available for. For more information see go/contract-based-conformance.
    """

    excluded_collection: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="excludedCollection"),
        pydantic.Field(
            alias="excludedCollection",
            description="The entity that this value is filled with must not be any of these collections (denoted by a /collection/* id). This restriction does not affect parsing; it is used only to filter attributes in the extraction flow.",
        ),
    ] = None
    """
    The entity that this value is filled with must not be any of these collections (denoted by a /collection/* id). This restriction does not affect parsing; it is used only to filter attributes in the extraction flow.
    """

    id: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The entity that this value is filled with must be one of the following explicitly specified KG-ids.
    """

    identifier: typing.Optional[typing.List[KnowledgeAnswersIntentQueryIdentifier]] = pydantic.Field(default=None)
    """
    The entity that this value is filled with must be of the explicit type and/or contain the explicitly specified id. This field can not be used for kg mids, which should directly use the id field above.
    """

    in_all_collections: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="inAllCollections"), pydantic.Field(alias="inAllCollections")
    ] = None
    include_geolocation_data: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="includeGeolocationData"),
        pydantic.Field(
            alias="includeGeolocationData",
            description="If this is set to true for a slot and the entity is a location, the latitude and longitude will be available in variables $SlotName_Latitude and $SlotName_Longitude, respectively. The latitude and longitude data comes from KG.",
        ),
    ] = None
    """
    If this is set to true for a slot and the entity is a location, the latitude and longitude will be available in variables $SlotName_Latitude and $SlotName_Longitude, respectively. The latitude and longitude data comes from KG.
    """

    remodelings: typing.Optional[NlpMeaningMeaningRemodelings] = pydantic.Field(default=None)
    """
    Contains data about current schema remodelings at this ValueType level. For more information see go/meaning-remodeling-framework.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
