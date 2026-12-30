

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_answers_opaque_aog_type import KnowledgeAnswersOpaqueAogType
from .knowledge_answers_opaque_app_annotation_type import KnowledgeAnswersOpaqueAppAnnotationType
from .knowledge_answers_opaque_audio_type import KnowledgeAnswersOpaqueAudioType
from .knowledge_answers_opaque_calendar_event_type import KnowledgeAnswersOpaqueCalendarEventType
from .knowledge_answers_opaque_calendar_event_wrapper_type import KnowledgeAnswersOpaqueCalendarEventWrapperType
from .knowledge_answers_opaque_calendar_reference_type import KnowledgeAnswersOpaqueCalendarReferenceType
from .knowledge_answers_opaque_complex_queries_rewrite_type import KnowledgeAnswersOpaqueComplexQueriesRewriteType
from .knowledge_answers_opaque_component_reference_index_type import KnowledgeAnswersOpaqueComponentReferenceIndexType
from .knowledge_answers_opaque_device_id_type import KnowledgeAnswersOpaqueDeviceIdType
from .knowledge_answers_opaque_device_type import KnowledgeAnswersOpaqueDeviceType
from .knowledge_answers_opaque_device_user_identity_type import KnowledgeAnswersOpaqueDeviceUserIdentityType
from .knowledge_answers_opaque_home_automation_device_type import KnowledgeAnswersOpaqueHomeAutomationDeviceType
from .knowledge_answers_opaque_location_type import KnowledgeAnswersOpaqueLocationType
from .knowledge_answers_opaque_media_type import KnowledgeAnswersOpaqueMediaType
from .knowledge_answers_opaque_message_notification_type import KnowledgeAnswersOpaqueMessageNotificationType
from .knowledge_answers_opaque_money_type import KnowledgeAnswersOpaqueMoneyType
from .knowledge_answers_opaque_news_provider_type import KnowledgeAnswersOpaqueNewsProviderType
from .knowledge_answers_opaque_on_device_type import KnowledgeAnswersOpaqueOnDeviceType
from .knowledge_answers_opaque_person_type import KnowledgeAnswersOpaquePersonType
from .knowledge_answers_opaque_personal_intelligence_entity_type import (
    KnowledgeAnswersOpaquePersonalIntelligenceEntityType,
)
from .knowledge_answers_opaque_productivity_list_item_type import KnowledgeAnswersOpaqueProductivityListItemType
from .knowledge_answers_opaque_recurrence_type import KnowledgeAnswersOpaqueRecurrenceType
from .knowledge_answers_opaque_reminder_type import KnowledgeAnswersOpaqueReminderType
from .knowledge_answers_opaque_shopping_merchant_type import KnowledgeAnswersOpaqueShoppingMerchantType
from .knowledge_answers_opaque_shopping_offer_type import KnowledgeAnswersOpaqueShoppingOfferType
from .knowledge_answers_opaque_shopping_product_expression_type import (
    KnowledgeAnswersOpaqueShoppingProductExpressionType,
)
from .knowledge_answers_opaque_shopping_product_type import KnowledgeAnswersOpaqueShoppingProductType
from .knowledge_answers_opaque_shopping_store_type import KnowledgeAnswersOpaqueShoppingStoreType
from .knowledge_answers_opaque_timer_type import KnowledgeAnswersOpaqueTimerType
from .nlp_meaning_component_specific_contracts import NlpMeaningComponentSpecificContracts
from .nlp_meaning_meaning_remodelings import NlpMeaningMeaningRemodelings


class KnowledgeAnswersOpaqueType(UniversalBaseModel):
    """
    Note: OpaqueType is deprecated and addition of new fields is not allowed. Refer to go/opaque_type for details. If you think this is the only way to implement your feature, attend an office hours (go/meaning-help) and discuss with the MRF team. An OpaqueType configures a value whose type is only interpretable by _specific_ clients of the intent catalog. This means horizontal 'features' like pretty printing, correct logging, intent blacklisting and signal aggregation will not work for opaque value types. It has a field for each type in IntentQuery that is not covered by a non-opaque type (specifically: protocol messages). The fields are themselves messages declared in this file. The specific opaque value types must be empty messages. If you find a need to add any fields to these messages, make them non-opaque and implement all of the code to treat them as first class types. It is allowable for a value to have more than one of the opaque types. See http://go/opaque-type-for-value-type. LINT.IfChange Next Id: 32
    """

    aog_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueAogType], FieldMetadata(alias="aogType"), pydantic.Field(alias="aogType")
    ] = None
    app_annotation_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueAppAnnotationType],
        FieldMetadata(alias="appAnnotationType"),
        pydantic.Field(alias="appAnnotationType"),
    ] = None
    audio_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueAudioType],
        FieldMetadata(alias="audioType"),
        pydantic.Field(alias="audioType"),
    ] = None
    calendar_event_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueCalendarEventType],
        FieldMetadata(alias="calendarEventType"),
        pydantic.Field(alias="calendarEventType"),
    ] = None
    calendar_event_wrapper_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueCalendarEventWrapperType],
        FieldMetadata(alias="calendarEventWrapperType"),
        pydantic.Field(alias="calendarEventWrapperType"),
    ] = None
    calendar_reference_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueCalendarReferenceType],
        FieldMetadata(alias="calendarReferenceType"),
        pydantic.Field(alias="calendarReferenceType"),
    ] = None
    complex_queries_rewrite_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueComplexQueriesRewriteType],
        FieldMetadata(alias="complexQueriesRewriteType"),
        pydantic.Field(alias="complexQueriesRewriteType"),
    ] = None
    component_reference_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueComponentReferenceIndexType],
        FieldMetadata(alias="componentReferenceType"),
        pydantic.Field(alias="componentReferenceType"),
    ] = None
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

    device_id_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueDeviceIdType],
        FieldMetadata(alias="deviceIdType"),
        pydantic.Field(alias="deviceIdType"),
    ] = None
    device_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueDeviceType],
        FieldMetadata(alias="deviceType"),
        pydantic.Field(alias="deviceType"),
    ] = None
    device_user_identity_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueDeviceUserIdentityType],
        FieldMetadata(alias="deviceUserIdentityType"),
        pydantic.Field(alias="deviceUserIdentityType"),
    ] = None
    home_automation_device_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueHomeAutomationDeviceType],
        FieldMetadata(alias="homeAutomationDeviceType"),
        pydantic.Field(alias="homeAutomationDeviceType"),
    ] = None
    location_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueLocationType],
        FieldMetadata(alias="locationType"),
        pydantic.Field(alias="locationType"),
    ] = None
    media_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueMediaType],
        FieldMetadata(alias="mediaType"),
        pydantic.Field(alias="mediaType"),
    ] = None
    message_notification_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueMessageNotificationType],
        FieldMetadata(alias="messageNotificationType"),
        pydantic.Field(alias="messageNotificationType"),
    ] = None
    money_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueMoneyType],
        FieldMetadata(alias="moneyType"),
        pydantic.Field(alias="moneyType"),
    ] = None
    narrative_news_provider_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueNewsProviderType],
        FieldMetadata(alias="narrativeNewsProviderType"),
        pydantic.Field(alias="narrativeNewsProviderType"),
    ] = None
    on_device_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueOnDeviceType],
        FieldMetadata(alias="onDeviceType"),
        pydantic.Field(alias="onDeviceType"),
    ] = None
    person_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaquePersonType],
        FieldMetadata(alias="personType"),
        pydantic.Field(alias="personType"),
    ] = None
    personal_intelligence_entity_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaquePersonalIntelligenceEntityType],
        FieldMetadata(alias="personalIntelligenceEntityType"),
        pydantic.Field(alias="personalIntelligenceEntityType"),
    ] = None
    productivity_list_item_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueProductivityListItemType],
        FieldMetadata(alias="productivityListItemType"),
        pydantic.Field(alias="productivityListItemType"),
    ] = None
    recurrence_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueRecurrenceType],
        FieldMetadata(alias="recurrenceType"),
        pydantic.Field(alias="recurrenceType"),
    ] = None
    reminder_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueReminderType],
        FieldMetadata(alias="reminderType"),
        pydantic.Field(alias="reminderType"),
    ] = None
    remodelings: typing.Optional[NlpMeaningMeaningRemodelings] = pydantic.Field(default=None)
    """
    Contains data about current schema remodelings at this ValueType level. For more information see go/meaning-remodeling-framework.
    """

    shopping_merchant_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueShoppingMerchantType],
        FieldMetadata(alias="shoppingMerchantType"),
        pydantic.Field(alias="shoppingMerchantType"),
    ] = None
    shopping_offer_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueShoppingOfferType],
        FieldMetadata(alias="shoppingOfferType"),
        pydantic.Field(alias="shoppingOfferType"),
    ] = None
    shopping_product_expression_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueShoppingProductExpressionType],
        FieldMetadata(alias="shoppingProductExpressionType"),
        pydantic.Field(alias="shoppingProductExpressionType"),
    ] = None
    shopping_product_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueShoppingProductType],
        FieldMetadata(alias="shoppingProductType"),
        pydantic.Field(alias="shoppingProductType"),
    ] = None
    shopping_store_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueShoppingStoreType],
        FieldMetadata(alias="shoppingStoreType"),
        pydantic.Field(alias="shoppingStoreType"),
    ] = None
    timer_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersOpaqueTimerType],
        FieldMetadata(alias="timerType"),
        pydantic.Field(alias="timerType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
