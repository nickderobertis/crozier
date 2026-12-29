

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .environment import Environment
from .safety_policy import SafetyPolicy


class ComputerUse(UniversalBaseModel):
    """
    Tool to support computer use.
    """

    environment: typing.Optional[Environment] = pydantic.Field(default=None)
    """
    Required. The environment being operated.
    """

    excluded_predefined_functions: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="excludedPredefinedFunctions"),
        pydantic.Field(
            alias="excludedPredefinedFunctions",
            description="Optional. By default, [predefined functions](https://cloud.google.com/vertex-ai/generative-ai/docs/computer-use#supported-actions) are included in the final model call. Some of them can be explicitly excluded from being automatically included. This can serve two purposes: 1. Using a more restricted / different action space. 2. Improving the definitions / instructions of predefined functions.",
        ),
    ] = None
    """
    Optional. By default, [predefined functions](https://cloud.google.com/vertex-ai/generative-ai/docs/computer-use#supported-actions) are included in the final model call. Some of them can be explicitly excluded from being automatically included. This can serve two purposes: 1. Using a more restricted / different action space. 2. Improving the definitions / instructions of predefined functions.
    """

    enable_prompt_injection_detection: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enablePromptInjectionDetection"),
        pydantic.Field(
            alias="enablePromptInjectionDetection",
            description="Optional. Enables the prompt injection detection check on computer-use request.",
        ),
    ] = None
    """
    Optional. Enables the prompt injection detection check on computer-use request.
    """

    disabled_safety_policies: typing_extensions.Annotated[
        typing.Optional[typing.List[SafetyPolicy]],
        FieldMetadata(alias="disabledSafetyPolicies"),
        pydantic.Field(
            alias="disabledSafetyPolicies",
            description="Optional. Disabled safety policies for computer use. This field is not supported in Vertex AI.",
        ),
    ] = None
    """
    Optional. Disabled safety policies for computer use. This field is not supported in Vertex AI.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
