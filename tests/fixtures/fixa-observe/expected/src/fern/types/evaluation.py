

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Evaluation(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Unique identifier for the evaluation
    """

    created_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="Creation timestamp of the evaluation"),
    ]
    """
    Creation timestamp of the evaluation
    """

    enabled: bool = pydantic.Field()
    """
    Whether the evaluation is enabled
    """

    is_critical: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isCritical"),
        pydantic.Field(alias="isCritical", description="Whether this is a critical evaluation"),
    ]
    """
    Whether this is a critical evaluation
    """

    params: typing.Dict[str, typing.Any] = pydantic.Field()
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

    agent_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="agentId"),
        pydantic.Field(alias="agentId", description="Optional ID of the associated agent"),
    ] = None
    """
    Optional ID of the associated agent
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
