

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_calendar_event import AssistantApiCoreTypesCalendarEvent
from .assistant_api_core_types_calendar_event_wrapper import AssistantApiCoreTypesCalendarEventWrapper
from .assistant_api_core_types_device_id import AssistantApiCoreTypesDeviceId
from .assistant_api_core_types_device_user_identity import AssistantApiCoreTypesDeviceUserIdentity
from .assistant_api_core_types_message_notification import AssistantApiCoreTypesMessageNotification
from .assistant_productivity_list_item import AssistantProductivityListItem
from .assistant_verticals_homeautomation_proto_home_automation_device import (
    AssistantVerticalsHomeautomationProtoHomeAutomationDevice,
)
from .knowledge_answers_intent_query_coreference import KnowledgeAnswersIntentQueryCoreference
from .knowledge_answers_intent_query_simple_value import KnowledgeAnswersIntentQuerySimpleValue
from .knowledge_answers_sensitivity_sensitivity import KnowledgeAnswersSensitivitySensitivity
from .nlp_semantic_parsing_app_annotation import NlpSemanticParsingAppAnnotation
from .nlp_semantic_parsing_datetime_duration import NlpSemanticParsingDatetimeDuration
from .nlp_semantic_parsing_datetime_time_zone import NlpSemanticParsingDatetimeTimeZone
from .nlp_semantic_parsing_models_media_audio import NlpSemanticParsingModelsMediaAudio
from .nlp_semantic_parsing_models_media_cast_device_annotation import NlpSemanticParsingModelsMediaCastDeviceAnnotation
from .nlp_semantic_parsing_models_media_media_annotation import NlpSemanticParsingModelsMediaMediaAnnotation
from .nlp_semantic_parsing_models_money_money import NlpSemanticParsingModelsMoneyMoney
from .nlp_semantic_parsing_models_narrative_news_news_provider import NlpSemanticParsingModelsNarrativeNewsNewsProvider
from .nlp_semantic_parsing_models_on_device import NlpSemanticParsingModelsOnDevice
from .nlp_semantic_parsing_models_person_person import NlpSemanticParsingModelsPersonPerson
from .nlp_semantic_parsing_models_recurrence import NlpSemanticParsingModelsRecurrence
from .nlp_semantic_parsing_models_shopping_assistant_merchant import NlpSemanticParsingModelsShoppingAssistantMerchant
from .nlp_semantic_parsing_models_shopping_assistant_offer import NlpSemanticParsingModelsShoppingAssistantOffer
from .nlp_semantic_parsing_models_shopping_assistant_product import NlpSemanticParsingModelsShoppingAssistantProduct
from .nlp_semantic_parsing_models_shopping_assistant_product_expression import (
    NlpSemanticParsingModelsShoppingAssistantProductExpression,
)
from .nlp_semantic_parsing_models_shopping_assistant_store import NlpSemanticParsingModelsShoppingAssistantStore
from .nlp_semantic_parsing_number_number import NlpSemanticParsingNumberNumber
from .nlp_semantic_parsing_personal_intelligence_entity import NlpSemanticParsingPersonalIntelligenceEntity
from .quality_actions_reminder import QualityActionsReminder
from .quality_actions_timer import QualityActionsTimer
from .quality_genie_complex_queries_complex_queries_output_rewrite import (
    QualityGenieComplexQueriesComplexQueriesOutputRewrite,
)
from .quality_qrewrite_calendar_reference import QualityQrewriteCalendarReference
from .repository_webref_component_reference import RepositoryWebrefComponentReference


class KnowledgeAnswersIntentQueryArgumentValue(UniversalBaseModel):
    """
    A message representing the value of an argument. All types in the "value" oneof should have a corresponding field in the ValueType or OpaqueType protos defined in knowledge/answers/config/value.proto. This is specified by annotating each ArgumentValue type with options of the form (value_type_name) = A unit test ensure that this field is set and is valid for all types in ArgumentValue. A small number of special cases (such as funcall and simple_value) are allowed to omit the annotation. See intent_query_proto_test.cc for details. Note: If you are trying to add a new OpaqueType, stop; OpaqueType is deprecated, refer to go/opaque_type for details. If you think this is the only way to implement your feature, attend an office hours (go/meaning-help) and discuss with the MRF team. Next Id: 41
    """

    aog_slot: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingProtoActionsOnGoogleAogSlot"],
        FieldMetadata(alias="aogSlot"),
        pydantic.Field(
            alias="aogSlot",
            description="Custom type used by actions-on-google in-dialog queries. See go/3p-custom-intents-wrt-meaning-catalog",
        ),
    ] = None
    """
    Custom type used by actions-on-google in-dialog queries. See go/3p-custom-intents-wrt-meaning-catalog
    """

    app_annotation: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingAppAnnotation],
        FieldMetadata(alias="appAnnotation"),
        pydantic.Field(alias="appAnnotation", description="Device actions custom types."),
    ] = None
    """
    Device actions custom types.
    """

    audio: typing.Optional[NlpSemanticParsingModelsMediaAudio] = None
    calendar_event: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesCalendarEvent],
        FieldMetadata(alias="calendarEvent"),
        pydantic.Field(alias="calendarEvent", description="Calendar custom types. Details in go/cal-ref."),
    ] = None
    """
    Calendar custom types. Details in go/cal-ref.
    """

    calendar_event_wrapper: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesCalendarEventWrapper],
        FieldMetadata(alias="calendarEventWrapper"),
        pydantic.Field(alias="calendarEventWrapper", description="Details in go/multi-account-event-representation."),
    ] = None
    """
    Details in go/multi-account-event-representation.
    """

    calendar_reference: typing_extensions.Annotated[
        typing.Optional[QualityQrewriteCalendarReference],
        FieldMetadata(alias="calendarReference"),
        pydantic.Field(alias="calendarReference"),
    ] = None
    complex_queries_rewrite: typing_extensions.Annotated[
        typing.Optional[QualityGenieComplexQueriesComplexQueriesOutputRewrite],
        FieldMetadata(alias="complexQueriesRewrite"),
        pydantic.Field(
            alias="complexQueriesRewrite",
            description="Custom type used by Complex Queries. This is populated based on the output of the RPC to the Complex Queries Boq node.",
        ),
    ] = None
    """
    Custom type used by Complex Queries. This is populated based on the output of the RPC to the Complex Queries Boq node.
    """

    component_reference: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefComponentReference],
        FieldMetadata(alias="componentReference"),
        pydantic.Field(
            alias="componentReference",
            description="Component reference between WebrefEntity and Mention. This should only ever be set in argument values in WebrefEntities (e.g. in a QueryJoin). The processing expectation is that the value including the component reference is discarded altogether and replaced by reference target. Use QueryJoinToMeaningStructConverter to perform the replacement. An example value parallel to this reference may exist, but it's meant purely for human consumption and should not be used.",
        ),
    ] = None
    """
    Component reference between WebrefEntity and Mention. This should only ever be set in argument values in WebrefEntities (e.g. in a QueryJoin). The processing expectation is that the value including the component reference is discarded altogether and replaced by reference target. Use QueryJoinToMeaningStructConverter to perform the replacement. An example value parallel to this reference may exist, but it's meant purely for human consumption and should not be used.
    """

    coreference: typing.Optional[KnowledgeAnswersIntentQueryCoreference] = pydantic.Field(default=None)
    """
    A value that is a coreference or variable binding to some other part of the tree. See go/mrf-variables.
    """

    date_time: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingDatetimeDateTime"],
        FieldMetadata(alias="dateTime"),
        pydantic.Field(
            alias="dateTime",
            description="*** Opaque types that are likely to become fully supported: *** Represents: date and time expressions. Annotated by: datetime subgrammar.",
        ),
    ] = None
    """
    *** Opaque types that are likely to become fully supported: *** Represents: date and time expressions. Annotated by: datetime subgrammar.
    """

    device: typing.Optional[NlpSemanticParsingModelsMediaCastDeviceAnnotation] = pydantic.Field(default=None)
    """
    Media custom types. For example use, see go/valyrian-media-dd.
    """

    device_id: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesDeviceId],
        FieldMetadata(alias="deviceId"),
        pydantic.Field(alias="deviceId", description="DeviceId custom types. Details in go/reply-broadcast"),
    ] = None
    """
    DeviceId custom types. Details in go/reply-broadcast
    """

    device_user_identity: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesDeviceUserIdentity],
        FieldMetadata(alias="deviceUserIdentity"),
        pydantic.Field(
            alias="deviceUserIdentity", description="DeviceUserIdentity custom types. Details in go/reply-broadcast"
        ),
    ] = None
    """
    DeviceUserIdentity custom types. Details in go/reply-broadcast
    """

    duration: typing.Optional[NlpSemanticParsingDatetimeDuration] = pydantic.Field(default=None)
    """
    Represents: duration expressions (e.g. 5 minutes). Annotated by: datetime subgrammar.
    """

    funcall: typing.Optional["KnowledgeAnswersIntentQueryFunctionCall"] = pydantic.Field(default=None)
    """
    *** Fully supported types *** An argument can also be a function call.
    """

    home_automation_device: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsHomeautomationProtoHomeAutomationDevice],
        FieldMetadata(alias="homeAutomationDevice"),
        pydantic.Field(
            alias="homeAutomationDevice",
            description="HomeAutomation custom types. Details in go/smarthome_with_monastery.",
        ),
    ] = None
    """
    HomeAutomation custom types. Details in go/smarthome_with_monastery.
    """

    location: typing.Optional["NlpSemanticParsingLocalLocation"] = pydantic.Field(default=None)
    """
    Represents: location expressions. Annotated by: location subgrammar.
    """

    media: typing.Optional[NlpSemanticParsingModelsMediaMediaAnnotation] = None
    message_notification: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesMessageNotification],
        FieldMetadata(alias="messageNotification"),
        pydantic.Field(
            alias="messageNotification",
            description="Custom type used by tap-to-read for embedding a MessageNotification message in a GetMessageContent intent.",
        ),
    ] = None
    """
    Custom type used by tap-to-read for embedding a MessageNotification message in a GetMessageContent intent.
    """

    money: typing.Optional[NlpSemanticParsingModelsMoneyMoney] = pydantic.Field(default=None)
    """
    Represents: money expressions (e.g. 25$). Annotated by: number subgrammar.
    """

    narrative_news_provider: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsNarrativeNewsNewsProvider],
        FieldMetadata(alias="narrativeNewsProvider"),
        pydantic.Field(
            alias="narrativeNewsProvider",
            description="Custom type used by NarrativeNews. This is populated by the narrative news provider annotator, and it differs semantically from a mid for a news brand in that it doesn't refer to the field of widely known news brands but rather but to the specific audio news RSS feeds that the narrative news feature serves. (There is of course substantial overlap between those two concepts)",
        ),
    ] = None
    """
    Custom type used by NarrativeNews. This is populated by the narrative news provider annotator, and it differs semantically from a mid for a news brand in that it doesn't refer to the field of widely known news brands but rather but to the specific audio news RSS feeds that the narrative news feature serves. (There is of course substantial overlap between those two concepts)
    """

    number: typing.Optional[NlpSemanticParsingNumberNumber] = pydantic.Field(default=None)
    """
    Represents: number expressions. Annotated by: number subgrammar.
    """

    on_device: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsOnDevice],
        FieldMetadata(alias="onDevice"),
        pydantic.Field(
            alias="onDevice",
            description="OnDevice custom types. Device on which an intent should be fulfilled. Differs semantically from device fields used by Media and HomeAutomation: this is annotated by the on_device subgrammar, and will not output any metadata beyond what the subgrammar outputs. See go/on_device_induction_quality.",
        ),
    ] = None
    """
    OnDevice custom types. Device on which an intent should be fulfilled. Differs semantically from device fields used by Media and HomeAutomation: this is annotated by the on_device subgrammar, and will not output any metadata beyond what the subgrammar outputs. See go/on_device_induction_quality.
    """

    person: typing.Optional[NlpSemanticParsingModelsPersonPerson] = pydantic.Field(default=None)
    """
    Represents: structured person names, including common names and personal contacts. Annotated by: go/person-subgrammar.
    """

    personal_intelligence_entity: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingPersonalIntelligenceEntity],
        FieldMetadata(alias="personalIntelligenceEntity"),
        pydantic.Field(
            alias="personalIntelligenceEntity",
            description="Entity parsed from manual grammar interpretation in the Personal Intelligence domain.",
        ),
    ] = None
    """
    Entity parsed from manual grammar interpretation in the Personal Intelligence domain.
    """

    productivity_list_item: typing_extensions.Annotated[
        typing.Optional[AssistantProductivityListItem],
        FieldMetadata(alias="productivityListItem"),
        pydantic.Field(alias="productivityListItem"),
    ] = None
    recurrence: typing.Optional[NlpSemanticParsingModelsRecurrence] = pydantic.Field(default=None)
    """
    Represents: intervals of recurrence for repeated tasks. See go/recurrence-subgrammar Annotated by: recurrence subgrammar.
    """

    reminder: typing.Optional[QualityActionsReminder] = None
    sensitive_value: typing_extensions.Annotated[
        typing.Optional["KnowledgeAnswersIntentQuerySensitiveArgumentValueGuard"],
        FieldMetadata(alias="sensitiveValue"),
        pydantic.Field(
            alias="sensitiveValue", description="Sensitive value, see go/sensitive-intents and go/a4w-multi-turn-dialog"
        ),
    ] = None
    """
    Sensitive value, see go/sensitive-intents and go/a4w-multi-turn-dialog
    """

    sensitivity: typing.Optional[typing.List[KnowledgeAnswersSensitivitySensitivity]] = pydantic.Field(default=None)
    """
    Argument level query sensitivities. 1) Statically defined Sensitivity is copied from IntentSlot at serving time so it can be propagated along with FunctionCall to places where the Intent Catalog is not available. See go/sensitive-intents for details. 2) For the same reason, contextual sensitivites (eg., from AttentionalEntity mentions) are populated here too. See go/tagging-sensitive-ae for details.
    """

    shopping_merchant: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsShoppingAssistantMerchant],
        FieldMetadata(alias="shoppingMerchant"),
        pydantic.Field(alias="shoppingMerchant"),
    ] = None
    shopping_offer: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsShoppingAssistantOffer],
        FieldMetadata(alias="shoppingOffer"),
        pydantic.Field(alias="shoppingOffer", description="Shopping custom types. See go/sopa-attentional."),
    ] = None
    """
    Shopping custom types. See go/sopa-attentional.
    """

    shopping_product: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsShoppingAssistantProduct],
        FieldMetadata(alias="shoppingProduct"),
        pydantic.Field(alias="shoppingProduct"),
    ] = None
    shopping_product_expression: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsShoppingAssistantProductExpression],
        FieldMetadata(alias="shoppingProductExpression"),
        pydantic.Field(alias="shoppingProductExpression"),
    ] = None
    shopping_store: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsShoppingAssistantStore],
        FieldMetadata(alias="shoppingStore"),
        pydantic.Field(alias="shoppingStore"),
    ] = None
    simple_value: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQuerySimpleValue],
        FieldMetadata(alias="simpleValue"),
        pydantic.Field(
            alias="simpleValue",
            description="When literal is a datetime, it's really just an ISO 8601 datetime string. This case will eventually be replaced with the date_time field, which is more expressive and can also represent recurrences, ranges, etc. Likewise, simple_value will replace the other types of simple values that literal is currently being used to represent.",
        ),
    ] = None
    """
    When literal is a datetime, it's really just an ISO 8601 datetime string. This case will eventually be replaced with the date_time field, which is more expressive and can also represent recurrences, ranges, etc. Likewise, simple_value will replace the other types of simple values that literal is currently being used to represent.
    """

    timer: typing.Optional[QualityActionsTimer] = pydantic.Field(default=None)
    """
    Productivity custom types. Team: go/productivity-assistance.
    """

    timezone: typing.Optional[NlpSemanticParsingDatetimeTimeZone] = pydantic.Field(default=None)
    """
    Represents: timezone expressions (e.g. Eastern Daylight Time). Annotated by: datetime subgrammar.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_proto_actions_on_google_aog_slot import NlpSemanticParsingProtoActionsOnGoogleAogSlot
from .nlp_semantic_parsing_proto_actions_on_google_slot_list import NlpSemanticParsingProtoActionsOnGoogleSlotList
from .nlp_semantic_parsing_proto_actions_on_google_slot_map import NlpSemanticParsingProtoActionsOnGoogleSlotMap
from .nlp_semantic_parsing_datetime_absolute_date_time import NlpSemanticParsingDatetimeAbsoluteDateTime
from .nlp_semantic_parsing_datetime_date_time import NlpSemanticParsingDatetimeDateTime
from .nlp_semantic_parsing_datetime_date_time_property import NlpSemanticParsingDatetimeDateTimeProperty
from .nlp_semantic_parsing_datetime_fetched_relative_date_time import NlpSemanticParsingDatetimeFetchedRelativeDateTime
from .nlp_semantic_parsing_datetime_range import NlpSemanticParsingDatetimeRange
from .nlp_semantic_parsing_datetime_recurrent import NlpSemanticParsingDatetimeRecurrent
from .nlp_semantic_parsing_datetime_relative_date_time import NlpSemanticParsingDatetimeRelativeDateTime
from .nlp_semantic_parsing_datetime_resolution_properties import NlpSemanticParsingDatetimeResolutionProperties
from .nlp_semantic_parsing_datetime_shifted_relative_date_time import NlpSemanticParsingDatetimeShiftedRelativeDateTime
from .knowledge_answers_intent_query_argument import KnowledgeAnswersIntentQueryArgument
from .knowledge_answers_intent_query_function_call import KnowledgeAnswersIntentQueryFunctionCall
from .knowledge_answers_intent_query_function_call_signals import KnowledgeAnswersIntentQueryFunctionCallSignals
from .knowledge_answers_intent_query_sensitive_argument_value_guard import (
    KnowledgeAnswersIntentQuerySensitiveArgumentValueGuard,
)
from .nlp_semantic_parsing_local_compound_location import NlpSemanticParsingLocalCompoundLocation
from .nlp_semantic_parsing_local_location import NlpSemanticParsingLocalLocation
from .nlp_semantic_parsing_local_vicinity_location import NlpSemanticParsingLocalVicinityLocation

update_forward_refs(
    KnowledgeAnswersIntentQueryArgumentValue,
    KnowledgeAnswersIntentQueryArgument=KnowledgeAnswersIntentQueryArgument,
    KnowledgeAnswersIntentQueryFunctionCall=KnowledgeAnswersIntentQueryFunctionCall,
    KnowledgeAnswersIntentQueryFunctionCallSignals=KnowledgeAnswersIntentQueryFunctionCallSignals,
    KnowledgeAnswersIntentQuerySensitiveArgumentValueGuard=KnowledgeAnswersIntentQuerySensitiveArgumentValueGuard,
    NlpSemanticParsingDatetimeAbsoluteDateTime=NlpSemanticParsingDatetimeAbsoluteDateTime,
    NlpSemanticParsingDatetimeDateTime=NlpSemanticParsingDatetimeDateTime,
    NlpSemanticParsingDatetimeDateTimeProperty=NlpSemanticParsingDatetimeDateTimeProperty,
    NlpSemanticParsingDatetimeFetchedRelativeDateTime=NlpSemanticParsingDatetimeFetchedRelativeDateTime,
    NlpSemanticParsingDatetimeRange=NlpSemanticParsingDatetimeRange,
    NlpSemanticParsingDatetimeRecurrent=NlpSemanticParsingDatetimeRecurrent,
    NlpSemanticParsingDatetimeRelativeDateTime=NlpSemanticParsingDatetimeRelativeDateTime,
    NlpSemanticParsingDatetimeResolutionProperties=NlpSemanticParsingDatetimeResolutionProperties,
    NlpSemanticParsingDatetimeShiftedRelativeDateTime=NlpSemanticParsingDatetimeShiftedRelativeDateTime,
    NlpSemanticParsingLocalCompoundLocation=NlpSemanticParsingLocalCompoundLocation,
    NlpSemanticParsingLocalLocation=NlpSemanticParsingLocalLocation,
    NlpSemanticParsingLocalVicinityLocation=NlpSemanticParsingLocalVicinityLocation,
    NlpSemanticParsingProtoActionsOnGoogleAogSlot=NlpSemanticParsingProtoActionsOnGoogleAogSlot,
    NlpSemanticParsingProtoActionsOnGoogleSlotList=NlpSemanticParsingProtoActionsOnGoogleSlotList,
    NlpSemanticParsingProtoActionsOnGoogleSlotMap=NlpSemanticParsingProtoActionsOnGoogleSlotMap,
)
