

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .result_problem_error import ResultProblemError


class ResultProblemResult(UniversalBaseModel):
    """
    Represents the operation outcome with success status, messages, and errors
    """

    is_success: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSuccess"),
        pydantic.Field(alias="isSuccess", description="Indicates whether the operation completed successfully"),
    ] = None
    """
    Indicates whether the operation completed successfully
    """

    messages: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Collection of informational or diagnostic messages from the operation
    """

    errors: typing.Optional[typing.List[ResultProblemError]] = pydantic.Field(default=None)
    """
    Collection of domain or technical errors encountered during the operation
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
