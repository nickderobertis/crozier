

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .activity_create_request_correct_answer import ActivityCreateRequestCorrectAnswer
from .activity_create_request_type import ActivityCreateRequestType
from .activity_create_request_validation_strategy import ActivityCreateRequestValidationStrategy


class ActivityCreateRequest(UniversalBaseModel):
    type: ActivityCreateRequestType
    question: str
    options: typing.Optional[typing.List[str]] = None
    correct_answer: typing_extensions.Annotated[
        ActivityCreateRequestCorrectAnswer,
        FieldMetadata(alias="correctAnswer"),
        pydantic.Field(alias="correctAnswer", description="Respuesta o respuestas correctas para la validación."),
    ]
    """
    Respuesta o respuestas correctas para la validación.
    """

    validation_strategy: typing_extensions.Annotated[
        ActivityCreateRequestValidationStrategy,
        FieldMetadata(alias="validationStrategy"),
        pydantic.Field(alias="validationStrategy"),
    ]
    explanation: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
