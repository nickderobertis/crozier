

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_answers_any_type import KnowledgeAnswersAnyType
from .knowledge_answers_attribute_type import KnowledgeAnswersAttributeType
from .knowledge_answers_boolean_type import KnowledgeAnswersBooleanType
from .knowledge_answers_collection_type import KnowledgeAnswersCollectionType
from .knowledge_answers_compound_type import KnowledgeAnswersCompoundType
from .knowledge_answers_date_type import KnowledgeAnswersDateType
from .knowledge_answers_dependency_type import KnowledgeAnswersDependencyType
from .knowledge_answers_duration_type import KnowledgeAnswersDurationType
from .knowledge_answers_entity_type import KnowledgeAnswersEntityType
from .knowledge_answers_measurement_type import KnowledgeAnswersMeasurementType
from .knowledge_answers_normalized_string_type import KnowledgeAnswersNormalizedStringType
from .knowledge_answers_number_type import KnowledgeAnswersNumberType
from .knowledge_answers_opaque_type import KnowledgeAnswersOpaqueType
from .knowledge_answers_plexity_requirement import KnowledgeAnswersPlexityRequirement
from .knowledge_answers_polar_question_type import KnowledgeAnswersPolarQuestionType
from .knowledge_answers_semantic_type import KnowledgeAnswersSemanticType
from .knowledge_answers_state_of_affairs_type import KnowledgeAnswersStateOfAffairsType
from .knowledge_answers_string_type import KnowledgeAnswersStringType
from .knowledge_answers_time_zone_type import KnowledgeAnswersTimeZoneType
from .knowledge_answers_tracking_number_type import KnowledgeAnswersTrackingNumberType
from .knowledge_answers_value_type_input_composition_config import KnowledgeAnswersValueTypeInputCompositionConfig


class KnowledgeAnswersValueType(UniversalBaseModel):
    """
    Specifies the allowed type(s) that a value can have, e.g. for a Slot. For example, having both entity_type and string_type present in a ValueType field of a Slot means that the Slot can take _either_ an an EntityType _or_ StringType as a value, and nothing else. It may be helpful to think of this proto as being called something like AllAllowedValueTypes. To enforce a component-specific contract (go/contract-based-conformance) for allowed type(s), we add a repeated field view_specific_${x} for the type ${x}. For example, if we want a slot that can hold any type by default, but can only hold an integer when checking against the P2_LWA contract, then the following should be added to MeaningCatalog: slot { name: "integer_only_slot" type { // The default view has no sub_type or other options. number_type {} // The P2_LWA view specifies INTEGER sub_type. view_specific_number_types { sub_type: INTEGER component_specific_contracts: P2_LWA } } } See go/view-based-options-for-valuetype for more information. Next tag id: 26 LINT.IfChange
    """

    any_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersAnyType],
        FieldMetadata(alias="anyType"),
        pydantic.Field(
            alias="anyType",
            description='This type is meant to accept "any" type and allow any and all composition. As such, it should not be used for any composition algorithms, e.g. in Loose Parser. See more detailed discussion at go/any-type-in-mrf. This type may appear on an answer_type, implying that the output of that Meaning Schema is allowed to nest in any other slot. However, support for this is NOT implemented in Loose Parser due to risk of overcomposition, but the MRF Conformance checker allows for this. If you are thinking of using this, please contact mrf-team@.',
        ),
    ] = None
    """
    This type is meant to accept "any" type and allow any and all composition. As such, it should not be used for any composition algorithms, e.g. in Loose Parser. See more detailed discussion at go/any-type-in-mrf. This type may appear on an answer_type, implying that the output of that Meaning Schema is allowed to nest in any other slot. However, support for this is NOT implemented in Loose Parser due to risk of overcomposition, but the MRF Conformance checker allows for this. If you are thinking of using this, please contact mrf-team@.
    """

    attribute_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersAttributeType],
        FieldMetadata(alias="attributeType"),
        pydantic.Field(alias="attributeType"),
    ] = None
    boolean_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersBooleanType],
        FieldMetadata(alias="booleanType"),
        pydantic.Field(alias="booleanType"),
    ] = None
    collection_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersCollectionType],
        FieldMetadata(alias="collectionType"),
        pydantic.Field(alias="collectionType"),
    ] = None
    compound_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersCompoundType],
        FieldMetadata(alias="compoundType"),
        pydantic.Field(alias="compoundType"),
    ] = None
    date_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersDateType], FieldMetadata(alias="dateType"), pydantic.Field(alias="dateType")
    ] = None
    dependency_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersDependencyType],
        FieldMetadata(alias="dependencyType"),
        pydantic.Field(
            alias="dependencyType",
            description="Used for configuring dynamic types to allow for type transparency. See: go/type-dependencies",
        ),
    ] = None
    """
    Used for configuring dynamic types to allow for type transparency. See: go/type-dependencies
    """

    duration_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersDurationType],
        FieldMetadata(alias="durationType"),
        pydantic.Field(alias="durationType"),
    ] = None
    entity_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersEntityType],
        FieldMetadata(alias="entityType"),
        pydantic.Field(alias="entityType"),
    ] = None
    input_composition_config: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersValueTypeInputCompositionConfig],
        FieldMetadata(alias="inputCompositionConfig"),
        pydantic.Field(
            alias="inputCompositionConfig",
            description="When specified on a slot's type, restricts composition based on the enum value. This does not mean anything when the value type is to be interpreted as an output_type.",
        ),
    ] = None
    """
    When specified on a slot's type, restricts composition based on the enum value. This does not mean anything when the value type is to be interpreted as an output_type.
    """

    measurement_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersMeasurementType],
        FieldMetadata(alias="measurementType"),
        pydantic.Field(alias="measurementType"),
    ] = None
    normalized_string_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersNormalizedStringType],
        FieldMetadata(alias="normalizedStringType"),
        pydantic.Field(
            alias="normalizedStringType",
            description="Note that normalized_string_type is NOT supported in the loose parser. A slot with this type will cause the intent to not be parsed.",
        ),
    ] = None
    """
    Note that normalized_string_type is NOT supported in the loose parser. A slot with this type will cause the intent to not be parsed.
    """

    number_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersNumberType],
        FieldMetadata(alias="numberType"),
        pydantic.Field(alias="numberType"),
    ] = None
    opaque_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueType],
        FieldMetadata(alias="opaqueType"),
        pydantic.Field(alias="opaqueType"),
    ] = None
    plexity_requirement: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersPlexityRequirement],
        FieldMetadata(alias="plexityRequirement"),
        pydantic.Field(alias="plexityRequirement"),
    ] = None
    polar_question_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersPolarQuestionType],
        FieldMetadata(alias="polarQuestionType"),
        pydantic.Field(alias="polarQuestionType"),
    ] = None
    semantic_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersSemanticType],
        FieldMetadata(alias="semanticType"),
        pydantic.Field(alias="semanticType"),
    ] = None
    state_of_affairs_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersStateOfAffairsType],
        FieldMetadata(alias="stateOfAffairsType"),
        pydantic.Field(alias="stateOfAffairsType"),
    ] = None
    string_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersStringType],
        FieldMetadata(alias="stringType"),
        pydantic.Field(alias="stringType"),
    ] = None
    timezone_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersTimeZoneType],
        FieldMetadata(alias="timezoneType"),
        pydantic.Field(alias="timezoneType"),
    ] = None
    tracking_number_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersTrackingNumberType],
        FieldMetadata(alias="trackingNumberType"),
        pydantic.Field(alias="trackingNumberType"),
    ] = None
    view_specific_number_types: typing_extensions.Annotated[
        typing.Optional[typing.List[KnowledgeAnswersNumberType]],
        FieldMetadata(alias="viewSpecificNumberTypes"),
        pydantic.Field(
            alias="viewSpecificNumberTypes",
            description='LINT.IfChange Contract-specific typing (go/view-based-options-for-valuetype). NOTE: To facilitate writing macros for view-specific filtering, all view-specific fields should be named with the format "view_specific_${singular_field}s" -- e.g., for the singular field |number_type|, the view-specific repeated field is |view_specific_number_types|. LINT.ThenChange( //depot/google3/nlp/meaning/remodel/meaning_remodeling_utils.cc:ViewSpecificTypes, //depot/google3/nlp/meaning/analyzer/checks/component_specific_contracts_checks.cc:ViewSpecificTypes)',
        ),
    ] = None
    """
    LINT.IfChange Contract-specific typing (go/view-based-options-for-valuetype). NOTE: To facilitate writing macros for view-specific filtering, all view-specific fields should be named with the format "view_specific_${singular_field}s" -- e.g., for the singular field |number_type|, the view-specific repeated field is |view_specific_number_types|. LINT.ThenChange( //depot/google3/nlp/meaning/remodel/meaning_remodeling_utils.cc:ViewSpecificTypes, //depot/google3/nlp/meaning/analyzer/checks/component_specific_contracts_checks.cc:ViewSpecificTypes)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
