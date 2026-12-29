

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .evaluation import Evaluation
from .evaluation_template import EvaluationTemplate


class EvaluationWithIncludes(Evaluation):
    evaluation_template: typing_extensions.Annotated[
        typing.Optional[EvaluationTemplate],
        FieldMetadata(alias="evaluationTemplate"),
        pydantic.Field(alias="evaluationTemplate"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
