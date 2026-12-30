

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EvaluationInput(UniversalBaseModel):
    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the evaluation is enabled
    """

    is_critical: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isCritical"),
        pydantic.Field(alias="isCritical", description="Whether this is a critical evaluation"),
    ] = None
    """
    Whether this is a critical evaluation
    """

    params: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    JSON parameters for the evaluation
    """

    evaluation_template_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="evaluationTemplateId"),
        pydantic.Field(alias="evaluationTemplateId", description="ID of the associated evaluation template"),
    ]
    """
    ID of the associated evaluation template
    """

    scenario_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="scenarioId"),
        pydantic.Field(alias="scenarioId", description="Optional ID of the associated scenario"),
    ] = None
    """
    Optional ID of the associated scenario
    """

    evaluation_group_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="evaluationGroupId"),
        pydantic.Field(alias="evaluationGroupId", description="Optional ID of the associated evaluation group"),
    ] = None
    """
    Optional ID of the associated evaluation group
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
