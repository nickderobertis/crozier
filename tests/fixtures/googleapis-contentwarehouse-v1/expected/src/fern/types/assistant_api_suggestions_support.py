

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_feature_specific_action_support import AssistantApiFeatureSpecificActionSupport
from .assistant_api_suggestions_support_display_target_support import AssistantApiSuggestionsSupportDisplayTargetSupport
from .assistant_api_suggestions_support_escape_hatch_supported import AssistantApiSuggestionsSupportEscapeHatchSupported


class AssistantApiSuggestionsSupport(UniversalBaseModel):
    """
    Next ID: 18
    """

    click_impersonation_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="clickImpersonationSupported"),
        pydantic.Field(
            alias="clickImpersonationSupported",
            description="Whether client supports user impersonation on suggestion chip click. go/suggestion-click-impersonation",
        ),
    ] = None
    """
    Whether client supports user impersonation on suggestion chip click. go/suggestion-click-impersonation
    """

    debug_data_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="debugDataSupported"),
        pydantic.Field(
            alias="debugDataSupported", description="Whether client supports suggestions debug data to be displayed."
        ),
    ] = None
    """
    Whether client supports suggestions debug data to be displayed.
    """

    drl_history_chip_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="drlHistoryChipSupported"),
        pydantic.Field(
            alias="drlHistoryChipSupported",
            description="Whether DRL history chip is supported. Related bug: http://b/241837879, http://b/171854732 Design doc: http://go/panthera-history-chip-dd DRL history chip was originally rolled out to Panthera in http://google3/googledata/experiments/mobile/agsa/studies/agsa_nga/opa_panthera_one_input_ui_launch.gcl?l=55&rcl=384682900. We plan to roll it out to NGA and TNG. drl_history_chip_supported bit specifies whether the client support (and should have) DRL history chip.",
        ),
    ] = None
    """
    Whether DRL history chip is supported. Related bug: http://b/241837879, http://b/171854732 Design doc: http://go/panthera-history-chip-dd DRL history chip was originally rolled out to Panthera in http://google3/googledata/experiments/mobile/agsa/studies/agsa_nga/opa_panthera_one_input_ui_launch.gcl?l=55&rcl=384682900. We plan to roll it out to NGA and TNG. drl_history_chip_supported bit specifies whether the client support (and should have) DRL history chip.
    """

    escape_hatch_supported: typing_extensions.Annotated[
        typing.Optional[AssistantApiSuggestionsSupportEscapeHatchSupported],
        FieldMetadata(alias="escapeHatchSupported"),
        pydantic.Field(
            alias="escapeHatchSupported",
            description="Whether client supports escape hatches aka post execution suggestions go/nga-escape-hatch-prd",
        ),
    ] = None
    """
    Whether client supports escape hatches aka post execution suggestions go/nga-escape-hatch-prd
    """

    executed_text_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="executedTextSupported"),
        pydantic.Field(
            alias="executedTextSupported",
            description="Whether the client can rewrite suggestion query text into executed text, if the latter is present. If this feature is disabled, the rewrite happens in Assistant Server.",
        ),
    ] = None
    """
    Whether the client can rewrite suggestion query text into executed text, if the latter is present. If this feature is disabled, the rewrite happens in Assistant Server.
    """

    execution_context_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="executionContextSupported"),
        pydantic.Field(
            alias="executionContextSupported",
            description="Whether the client supports passing back `execution_context` from |assistant.api.client_op.SuggestionProcessingParams| when the suggestion is clicked or spoken.",
        ),
    ] = None
    """
    Whether the client supports passing back `execution_context` from |assistant.api.client_op.SuggestionProcessingParams| when the suggestion is clicked or spoken.
    """

    feature_specific_action_support: typing_extensions.Annotated[
        typing.Optional[AssistantApiFeatureSpecificActionSupport],
        FieldMetadata(alias="featureSpecificActionSupport"),
        pydantic.Field(
            alias="featureSpecificActionSupport",
            description="Whether the client supports features in |SuggestionFeatureSpecificAction|.",
        ),
    ] = None
    """
    Whether the client supports features in |SuggestionFeatureSpecificAction|.
    """

    feature_specific_app_actions_notification_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="featureSpecificAppActionsNotificationSupported"),
        pydantic.Field(
            alias="featureSpecificAppActionsNotificationSupported",
            description="Whether the client supports handling App Actions' notification when the suggestion is clicked. This will allow the server to populate the `app_actions_notification_data` extension field from |SuggestionFeatureSpecificAction| proto message.",
        ),
    ] = None
    """
    Whether the client supports handling App Actions' notification when the suggestion is clicked. This will allow the server to populate the `app_actions_notification_data` extension field from |SuggestionFeatureSpecificAction| proto message.
    """

    multi_step_try_saying_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="multiStepTrySayingSupported"),
        pydantic.Field(
            alias="multiStepTrySayingSupported",
            description="Whether the multi-step try saying suggestion feature is supported. dd: go/tng-multi-step-simplified",
        ),
    ] = None
    """
    Whether the multi-step try saying suggestion feature is supported. dd: go/tng-multi-step-simplified
    """

    rule_id_in_execution_context_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="ruleIdInExecutionContextSupported"),
        pydantic.Field(
            alias="ruleIdInExecutionContextSupported",
            description="Whether the rule_id field in the execution_context is supported. This is a temporary workaround to be able to identify clicks on Person entity suggestions on Sabrina and is expected to be eventually deprecated. TODO(b/185517153) : Deprecate (but do not delete) once click tracking is correctly sent up from the Katniss client.",
        ),
    ] = None
    """
    Whether the rule_id field in the execution_context is supported. This is a temporary workaround to be able to identify clicks on Person entity suggestions on Sabrina and is expected to be eventually deprecated. TODO(b/185517153) : Deprecate (but do not delete) once click tracking is correctly sent up from the Katniss client.
    """

    show_executed_text_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="showExecutedTextSupported"),
        pydantic.Field(
            alias="showExecutedTextSupported",
            description="Whether the client can show executed_text after the click on the suggestion chip. Must be set to false on TNG. TNG disregards |SuggestionProcessingParams.show_executed_text| field and always treats it as if |show_executed_text=true|.",
        ),
    ] = None
    """
    Whether the client can show executed_text after the click on the suggestion chip. Must be set to false on TNG. TNG disregards |SuggestionProcessingParams.show_executed_text| field and always treats it as if |show_executed_text=true|.
    """

    show_translation_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="showTranslationSupported"),
        pydantic.Field(
            alias="showTranslationSupported",
            description="Whether the client can show chip as (text | translation). go/lang-partner-doc",
        ),
    ] = None
    """
    Whether the client can show chip as (text | translation). go/lang-partner-doc
    """

    supported_display_targets: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiSuggestionsSupportDisplayTargetSupport]],
        FieldMetadata(alias="supportedDisplayTargets"),
        pydantic.Field(
            alias="supportedDisplayTargets",
            description="A list of suggestions display targets supported by this client. If unset only DEFAULT SuggestionDisplayTarget is supported.",
        ),
    ] = None
    """
    A list of suggestions display targets supported by this client. If unset only DEFAULT SuggestionDisplayTarget is supported.
    """

    widget_data_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="widgetDataSupported"),
        pydantic.Field(
            alias="widgetDataSupported", description="Whether client supports widget suggestion chip to be displayed."
        ),
    ] = None
    """
    Whether client supports widget suggestion chip to be displayed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
