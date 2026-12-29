

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1action import GoogleCloudContentwarehouseV1Action
from .google_cloud_contentwarehouse_v1rule_trigger_type import GoogleCloudContentwarehouseV1RuleTriggerType


class GoogleCloudContentwarehouseV1Rule(UniversalBaseModel):
    """
    Represents the rule for a content warehouse trigger.
    """

    actions: typing.Optional[typing.List[GoogleCloudContentwarehouseV1Action]] = pydantic.Field(default=None)
    """
    List of actions that are executed when the rule is satisfied.
    """

    condition: typing.Optional[str] = pydantic.Field(default=None)
    """
    Represents the conditional expression to be evaluated. Expression should evaluate to a boolean result. When the condition is true actions are executed. Example: user_role = "hsbc_role_1" AND doc.salary > 20000
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Short description of the rule and its context.
    """

    rule_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ruleId"),
        pydantic.Field(
            alias="ruleId",
            description="ID of the rule. It has to be unique across all the examples. This is managed internally.",
        ),
    ] = None
    """
    ID of the rule. It has to be unique across all the examples. This is managed internally.
    """

    trigger_type: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1RuleTriggerType],
        FieldMetadata(alias="triggerType"),
        pydantic.Field(alias="triggerType", description="Identifies the trigger type for running the policy."),
    ] = None
    """
    Identifies the trigger type for running the policy.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
