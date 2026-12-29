

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .eval_result_type import EvalResultType


class EvaluationResult(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Unique identifier for the evaluation result
    """

    created_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="Timestamp when the evaluation result was created"),
    ]
    """
    Timestamp when the evaluation result was created
    """

    call_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="callId"),
        pydantic.Field(alias="callId", description="ID of the associated call"),
    ] = None
    """
    ID of the associated call
    """

    evaluation_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="evaluationId"),
        pydantic.Field(alias="evaluationId", description="ID of the associated evaluation"),
    ]
    """
    ID of the associated evaluation
    """

    result: str = pydantic.Field()
    """
    Result of the evaluation
    """

    success: bool = pydantic.Field()
    """
    Whether the evaluation was successful
    """

    seconds_from_start: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="secondsFromStart"),
        pydantic.Field(
            alias="secondsFromStart", description="Number of seconds from the start when this evaluation occurred"
        ),
    ] = None
    """
    Number of seconds from the start when this evaluation occurred
    """

    duration: typing.Optional[float] = pydantic.Field(default=None)
    """
    Duration of the evaluation in seconds
    """

    type: EvalResultType = pydantic.Field()
    """
    Type of the evaluation result
    """

    details: str = pydantic.Field()
    """
    Detailed information about the evaluation result
    """

    evaluation_template_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="evaluationTemplateId"),
        pydantic.Field(alias="evaluationTemplateId", description="ID of the associated evaluation template"),
    ] = None
    """
    ID of the associated evaluation template
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
