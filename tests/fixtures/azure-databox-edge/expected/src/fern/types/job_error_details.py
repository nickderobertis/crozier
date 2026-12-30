

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .job_error_item import JobErrorItem


class JobErrorDetails(UniversalBaseModel):
    """
    The job error information containing the list of job errors.
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The code intended for programmatic access.
    """

    error_details: typing_extensions.Annotated[
        typing.Optional[typing.List[JobErrorItem]],
        FieldMetadata(alias="errorDetails"),
        pydantic.Field(alias="errorDetails", description="The error details."),
    ] = None
    """
    The error details.
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    The message that describes the error in detail.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
