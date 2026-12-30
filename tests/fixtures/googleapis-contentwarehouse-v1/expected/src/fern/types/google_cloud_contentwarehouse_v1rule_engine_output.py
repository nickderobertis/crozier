

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1action_executor_output import GoogleCloudContentwarehouseV1ActionExecutorOutput
from .google_cloud_contentwarehouse_v1rule_evaluator_output import GoogleCloudContentwarehouseV1RuleEvaluatorOutput


class GoogleCloudContentwarehouseV1RuleEngineOutput(UniversalBaseModel):
    """
    Records the output of Rule Engine including rule evaluation and actions result.
    """

    action_executor_output: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1ActionExecutorOutput],
        FieldMetadata(alias="actionExecutorOutput"),
        pydantic.Field(
            alias="actionExecutorOutput",
            description="Output from Action Executor containing rule and corresponding actions execution result.",
        ),
    ] = None
    """
    Output from Action Executor containing rule and corresponding actions execution result.
    """

    document_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="documentName"),
        pydantic.Field(
            alias="documentName", description="Name of the document against which the rules and actions were evaluated."
        ),
    ] = None
    """
    Name of the document against which the rules and actions were evaluated.
    """

    rule_evaluator_output: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1RuleEvaluatorOutput],
        FieldMetadata(alias="ruleEvaluatorOutput"),
        pydantic.Field(
            alias="ruleEvaluatorOutput",
            description="Output from Rule Evaluator containing matched, unmatched and invalid rules.",
        ),
    ] = None
    """
    Output from Rule Evaluator containing matched, unmatched and invalid rules.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
