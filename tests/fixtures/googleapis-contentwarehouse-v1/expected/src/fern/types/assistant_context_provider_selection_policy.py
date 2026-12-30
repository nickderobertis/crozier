

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_context_provider_selection_policy_policy_action import (
    AssistantContextProviderSelectionPolicyPolicyAction,
)
from .assistant_context_provider_selection_policy_policy_name import AssistantContextProviderSelectionPolicyPolicyName


class AssistantContextProviderSelectionPolicy(UniversalBaseModel):
    """
    Identifies a business policy used for selecting a given content provider in the form of a name and a resulting scoring action.
    """

    policy_action: typing_extensions.Annotated[
        typing.Optional[AssistantContextProviderSelectionPolicyPolicyAction],
        FieldMetadata(alias="policyAction"),
        pydantic.Field(alias="policyAction", description="Result of applying the policy."),
    ] = None
    """
    Result of applying the policy.
    """

    policy_name: typing_extensions.Annotated[
        typing.Optional[AssistantContextProviderSelectionPolicyPolicyName],
        FieldMetadata(alias="policyName"),
        pydantic.Field(alias="policyName", description="Name of the policy."),
    ] = None
    """
    Name of the policy.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
