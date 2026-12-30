

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_local_business_type import NlpSemanticParsingLocalBusinessType
from .nlp_semantic_parsing_local_contact_location import NlpSemanticParsingLocalContactLocation
from .nlp_semantic_parsing_local_hotel_type import NlpSemanticParsingLocalHotelType
from .nlp_semantic_parsing_local_hyper_reliable_data import NlpSemanticParsingLocalHyperReliableData
from .nlp_semantic_parsing_local_implicit_local_category import NlpSemanticParsingLocalImplicitLocalCategory
from .nlp_semantic_parsing_local_local_result_id import NlpSemanticParsingLocalLocalResultId
from .nlp_semantic_parsing_local_location_element_alias_location import (
    NlpSemanticParsingLocalLocationElementAliasLocation,
)
from .nlp_semantic_parsing_local_location_element_directional_modifier import (
    NlpSemanticParsingLocalLocationElementDirectionalModifier,
)
from .nlp_semantic_parsing_local_location_element_source import NlpSemanticParsingLocalLocationElementSource
from .nlp_semantic_parsing_local_location_element_type import NlpSemanticParsingLocalLocationElementType
from .nlp_semantic_parsing_personal_reference_annotation import NlpSemanticParsingPersonalReferenceAnnotation
from .nlp_semantic_parsing_saft_mention_annotation import NlpSemanticParsingSaftMentionAnnotation
from .personalization_maps_alias_icon import PersonalizationMapsAliasIcon


class NlpSemanticParsingLocalLocationElement(UniversalBaseModel):
    """
    Next ID: 26 LINT.IfChange
    """

    alias_icon: typing_extensions.Annotated[
        typing.Optional[typing.List[PersonalizationMapsAliasIcon]],
        FieldMetadata(alias="aliasIcon"),
        pydantic.Field(
            alias="aliasIcon",
            description="For elements with a NICKNAME alias location, this field will hold all matching alias icons, which are used in search to resolve the location.",
        ),
    ] = None
    """
    For elements with a NICKNAME alias location, this field will hold all matching alias icons, which are used in search to resolve the location.
    """

    alias_location: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalLocationElementAliasLocation],
        FieldMetadata(alias="aliasLocation"),
        pydantic.Field(
            alias="aliasLocation",
            description="The following fields (alias_location, qref_location, and saft_location) should have at most one non-empty value between them.",
        ),
    ] = None
    """
    The following fields (alias_location, qref_location, and saft_location) should have at most one non-empty value between them.
    """

    business_type: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalBusinessType],
        FieldMetadata(alias="businessType"),
        pydantic.Field(alias="businessType", description="Set only when type is BUSINESS_NAME or BUSINESS_CATEGORY."),
    ] = None
    """
    Set only when type is BUSINESS_NAME or BUSINESS_CATEGORY.
    """

    contact_location: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalContactLocation],
        FieldMetadata(alias="contactLocation"),
        pydantic.Field(alias="contactLocation"),
    ] = None
    dialog_referents: typing_extensions.Annotated[
        typing.Optional[typing.List["NlpSemanticParsingModelsDialogReferentsDialogReferents"]],
        FieldMetadata(alias="dialogReferents"),
        pydantic.Field(
            alias="dialogReferents",
            description="This will hold semantics from the dialog_referents subgrammar with offsets and indices relating to a list of results shown to the user. This field is repeated while in the future we could support multiple item list selection. i.e. [the starbucks] where multiple entries in the results will be indicated here",
        ),
    ] = None
    """
    This will hold semantics from the dialog_referents subgrammar with offsets and indices relating to a list of results shown to the user. This field is repeated while in the future we could support multiple item list selection. i.e. [the starbucks] where multiple entries in the results will be indicated here
    """

    directional_modifier: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalLocationElementDirectionalModifier],
        FieldMetadata(alias="directionalModifier"),
        pydantic.Field(alias="directionalModifier", description="Set only when type is DIRECTIONAL_MODIFIER."),
    ] = None
    """
    Set only when type is DIRECTIONAL_MODIFIER.
    """

    generic_location: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="genericLocation"),
        pydantic.Field(
            alias="genericLocation",
            description="DEPRECATED. See basic_location.element.type == LOCATION_REFERENT to determine this instead. Populated by a type VISITED local action, this field is used to indicate a location element is a general-case $PT_visited_location string.",
        ),
    ] = None
    """
    DEPRECATED. See basic_location.element.type == LOCATION_REFERENT to determine this instead. Populated by a type VISITED local action, this field is used to indicate a location element is a general-case $PT_visited_location string.
    """

    hotel_type: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalHotelType],
        FieldMetadata(alias="hotelType"),
        pydantic.Field(alias="hotelType", description="Set only when business_type is hotel."),
    ] = None
    """
    Set only when business_type is hotel.
    """

    hyper_reliable_data: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalHyperReliableData],
        FieldMetadata(alias="hyperReliableData"),
        pydantic.Field(alias="hyperReliableData"),
    ] = None
    implicit_local_category: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalImplicitLocalCategory],
        FieldMetadata(alias="implicitLocalCategory"),
        pydantic.Field(alias="implicitLocalCategory"),
    ] = None
    local_result_id: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalLocalResultId],
        FieldMetadata(alias="localResultId"),
        pydantic.Field(
            alias="localResultId",
            description="A field used to store the ID of a specific location entity, especially one not extracted via QRef. For example, - a location selected by the users via a dialog follow-up query like [the second one]. Will only be populated in the LocalSemanticsServlet, not in the grammar. - a location resolved based on a full search, e.g., following the geocoding step for a directions query. This field is also used by NoramlizeLocationForFingerprinting as the canonical place to store FeatureIds.",
        ),
    ] = None
    """
    A field used to store the ID of a specific location entity, especially one not extracted via QRef. For example, - a location selected by the users via a dialog follow-up query like [the second one]. Will only be populated in the LocalSemanticsServlet, not in the grammar. - a location resolved based on a full search, e.g., following the geocoding step for a directions query. This field is also used by NoramlizeLocationForFingerprinting as the canonical place to store FeatureIds.
    """

    num_bytes: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numBytes"), pydantic.Field(alias="numBytes")
    ] = None
    number: typing.Optional[int] = pydantic.Field(default=None)
    """
    Represents zip codes, street numbers, etc. that were detected directly by the grammar (and not, e.g., by QRef). DEPRECATED. We ran into problems with zip codes having leading zeroes. Now we store numbers only in the text field.
    """

    personal_reference_location: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingPersonalReferenceAnnotation],
        FieldMetadata(alias="personalReferenceLocation"),
        pydantic.Field(
            alias="personalReferenceLocation",
            description="A collection of QRefAnnotations repesenting Reference and Resolution data for Personal References. See go/copley-local and go/copley-annotator.",
        ),
    ] = None
    """
    A collection of QRefAnnotations repesenting Reference and Resolution data for Personal References. See go/copley-local and go/copley-annotator.
    """

    qref_location: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingQRefAnnotation"],
        FieldMetadata(alias="qrefLocation"),
        pydantic.Field(alias="qrefLocation"),
    ] = None
    saft_location: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingSaftMentionAnnotation],
        FieldMetadata(alias="saftLocation"),
        pydantic.Field(alias="saftLocation"),
    ] = None
    source: typing.Optional[NlpSemanticParsingLocalLocationElementSource] = None
    start_byte: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="startByte"),
        pydantic.Field(
            alias="startByte",
            description="The byte span, in the raw query, which corresponds to this location element.",
        ),
    ] = None
    """
    The byte span, in the raw query, which corresponds to this location element.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    A string representation of the location element. Typical, this field will be populated by the MakeLocationElementFn semantic function with the substring of the raw_query defined by start_byte and num_bytes. However, the field can also be populated explicitly in the grammar, in which case MakeLocationElementFn leaves it alone.
    """

    transit_line_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="transitLineNumber"),
        pydantic.Field(
            alias="transitLineNumber",
            description="Train number associated with /collection/geo/transit_line. Populated when user requests specific instance of a transit line. For example, long distance trains in India have two numbers for each train, one for up direction and other for down. And user use these numbers in queries along with name to specify the specific trip of the train. More details in go/number-transit-line-queries.",
        ),
    ] = None
    """
    Train number associated with /collection/geo/transit_line. Populated when user requests specific instance of a transit line. For example, long distance trains in India have two numbers for each train, one for up direction and other for down. And user use these numbers in queries along with name to specify the specific trip of the train. More details in go/number-transit-line-queries.
    """

    type: typing.Optional[NlpSemanticParsingLocalLocationElementType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_q_ref_annotation import NlpSemanticParsingQRefAnnotation
from .nlp_semantic_parsing_models_dialog_referents_dialog_referents import (
    NlpSemanticParsingModelsDialogReferentsDialogReferents,
)

update_forward_refs(
    NlpSemanticParsingLocalLocationElement,
    NlpSemanticParsingModelsDialogReferentsDialogReferents=NlpSemanticParsingModelsDialogReferentsDialogReferents,
    NlpSemanticParsingQRefAnnotation=NlpSemanticParsingQRefAnnotation,
)
