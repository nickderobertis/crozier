

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .workspace_ai_credits_included import WorkspaceAiCreditsIncluded
from .workspace_ai_credits_payg import WorkspaceAiCreditsPayg
from .workspace_ai_credits_response_balance_scope import WorkspaceAiCreditsResponseBalanceScope
from .workspace_billing_json_value import WorkspaceBillingJsonValue


class WorkspaceAiCreditsResponse(UniversalBaseModel):
    total_allocated: typing_extensions.Annotated[
        float, FieldMetadata(alias="totalAllocated"), pydantic.Field(alias="totalAllocated")
    ]
    total_used: typing_extensions.Annotated[float, FieldMetadata(alias="totalUsed"), pydantic.Field(alias="totalUsed")]
    remaining: float
    bonus_credits: typing_extensions.Annotated[
        float, FieldMetadata(alias="bonusCredits"), pydantic.Field(alias="bonusCredits")
    ]
    percent_used: typing_extensions.Annotated[
        float, FieldMetadata(alias="percentUsed"), pydantic.Field(alias="percentUsed")
    ]
    included: WorkspaceAiCreditsIncluded
    payg: WorkspaceAiCreditsPayg
    period_start: typing_extensions.Annotated[
        typing.Optional[WorkspaceBillingJsonValue],
        FieldMetadata(alias="periodStart"),
        pydantic.Field(alias="periodStart"),
    ] = None
    period_end: typing_extensions.Annotated[
        typing.Optional[WorkspaceBillingJsonValue], FieldMetadata(alias="periodEnd"), pydantic.Field(alias="periodEnd")
    ] = None
    tier: str
    allowed_models: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="allowedModels"), pydantic.Field(alias="allowedModels")
    ]
    allowed_features: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="allowedFeatures"), pydantic.Field(alias="allowedFeatures")
    ]
    default_image_model: typing_extensions.Annotated[
        str, FieldMetadata(alias="defaultImageModel"), pydantic.Field(alias="defaultImageModel")
    ]
    default_language_model: typing_extensions.Annotated[
        str, FieldMetadata(alias="defaultLanguageModel"), pydantic.Field(alias="defaultLanguageModel")
    ]
    daily_limit: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="dailyLimit"), pydantic.Field(alias="dailyLimit")
    ] = None
    daily_used: typing_extensions.Annotated[float, FieldMetadata(alias="dailyUsed"), pydantic.Field(alias="dailyUsed")]
    max_output_tokens: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="maxOutputTokens"), pydantic.Field(alias="maxOutputTokens")
    ] = None
    balance_scope: typing_extensions.Annotated[
        WorkspaceAiCreditsResponseBalanceScope,
        FieldMetadata(alias="balanceScope"),
        pydantic.Field(alias="balanceScope"),
    ]
    seat_count: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="seatCount"), pydantic.Field(alias="seatCount")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
