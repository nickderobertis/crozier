

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class KnowledgeAnswersSensitivityArgumentEvalPolicy(UniversalBaseModel):
    """
    Policy controlling argument level eval.
    """

    policy_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="policyName"),
        pydantic.Field(
            alias="policyName",
            description="Optional cannery policy name. If it presents then Intent Scrubber will use the corresponding Cannery rule for argument scrubbing and redaction instead. It should only be used for existing complex argment value types such as HomeAutomationDevice.",
        ),
    ] = None
    """
    Optional cannery policy name. If it presents then Intent Scrubber will use the corresponding Cannery rule for argument scrubbing and redaction instead. It should only be used for existing complex argment value types such as HomeAutomationDevice.
    """

    redact_query_span: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="redactQuerySpan"),
        pydantic.Field(alias="redactQuerySpan", description="Redact corresponding span of the string query."),
    ] = None
    """
    Redact corresponding span of the string query.
    """

    replacement: typing.Optional[str] = pydantic.Field(default=None)
    """
    Customized replacement phrase, if missing ${ArgumentName}_REDACTED is used as default.
    """

    scrub_argument_value: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="scrubArgumentValue"),
        pydantic.Field(
            alias="scrubArgumentValue",
            description="Scrub argument value and signals before saving to eval storage. If not set, 1) inherit the policy from the outer argument if there is one (for nested intents); 2) finally default to type based scrubbing: see go/argument-type-scrubbing.",
        ),
    ] = None
    """
    Scrub argument value and signals before saving to eval storage. If not set, 1) inherit the policy from the outer argument if there is one (for nested intents); 2) finally default to type based scrubbing: see go/argument-type-scrubbing.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
