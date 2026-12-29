

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .activity_type import ActivityType
from .activity_validation_strategy import ActivityValidationStrategy


class Activity(UniversalBaseModel):
    id: typing.Optional[str] = None
    type: typing.Optional[ActivityType] = pydantic.Field(default=None)
    """
    - multiple_choice: pregunta de opción múltiple
    - line_selection: seleccionar líneas seguras o inseguras
    - fill_in: completar un fragmento corto de código
    - order_steps: ordenar pasos de mitigación
    """

    question: typing.Optional[str] = None
    options: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Opciones disponibles (para multiple_choice y order_steps).
    """

    validation_strategy: typing_extensions.Annotated[
        typing.Optional[ActivityValidationStrategy],
        FieldMetadata(alias="validationStrategy"),
        pydantic.Field(alias="validationStrategy"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
