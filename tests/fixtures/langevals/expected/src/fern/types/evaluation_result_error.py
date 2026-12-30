

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EvaluationResultError(UniversalBaseModel):
    """
    Evaluation result marking an entry that failed to be processed due to an error.
    """

    error_type: str = pydantic.Field()
    """
    The type of the exception
    """

    message: str = pydantic.Field()
    """
    Error message
    """

    traceback: typing.List[str] = pydantic.Field()
    """
    Traceback information for debugging
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
