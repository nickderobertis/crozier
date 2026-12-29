

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EvaluationTemplate(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Unique identifier for the evaluation template
    """

    name: str = pydantic.Field()
    """
    Name of the evaluation template
    """

    description: str = pydantic.Field()
    """
    Description of the evaluation template
    """

    params: typing.List[str] = pydantic.Field()
    """
    Parameters for the evaluation
    """

    scenario_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="scenarioId"),
        pydantic.Field(alias="scenarioId", description="Associated scenario ID"),
    ] = None
    """
    Associated scenario ID
    """

    tool_call_expected_result: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="toolCallExpectedResult"),
        pydantic.Field(alias="toolCallExpectedResult", description="Expected result for tool call"),
    ] = None
    """
    Expected result for tool call
    """

    agent_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="agentId"),
        pydantic.Field(alias="agentId", description="Associated agent ID"),
    ] = None
    """
    Associated agent ID
    """

    evaluation_group_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="evaluationGroupId"),
        pydantic.Field(alias="evaluationGroupId", description="Associated evaluation group ID"),
    ] = None
    """
    Associated evaluation group ID
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
