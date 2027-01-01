

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .error_error_code import ErrorErrorCode
from .error_error_details import ErrorErrorDetails


class ErrorError(UniversalBaseModel):
    code: ErrorErrorCode = pydantic.Field()
    """
    The row of `x-insula-errors` this refusal is. Branch on it; the sentence may change.
    """

    details: ErrorErrorDetails = pydantic.Field()
    """
    What a developer reads about the refusal. `hint` is on every refusal; the other keys depend on the code, and a code may carry keys this schema does not name.
    """

    message: str = pydantic.Field()
    """
    The fixed sentence of the code, for the person who asked.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
