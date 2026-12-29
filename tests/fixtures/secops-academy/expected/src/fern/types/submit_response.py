

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .attempt_summary import AttemptSummary
from .submit_response_simulation_result import SubmitResponseSimulationResult


class SubmitResponse(UniversalBaseModel):
    correct: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indica si la respuesta fue correcta.
    """

    points_earned: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="pointsEarned"),
        pydantic.Field(
            alias="pointsEarned", description="Puntos de defensa ganados en este intento (0 si incorrecto)."
        ),
    ] = None
    """
    Puntos de defensa ganados en este intento (0 si incorrecto).
    """

    feedback: typing.Optional[str] = pydantic.Field(default=None)
    """
    Retroalimentación narrativa sobre la respuesta.
    """

    simulation_result: typing_extensions.Annotated[
        typing.Optional[SubmitResponseSimulationResult],
        FieldMetadata(alias="simulationResult"),
        pydantic.Field(alias="simulationResult", description="Resultado de la simulación visual."),
    ] = None
    """
    Resultado de la simulación visual.
    """

    explanation: typing.Optional[str] = pydantic.Field(default=None)
    """
    Explicación detallada de la solución correcta.
    """

    attempt: typing.Optional[AttemptSummary] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
