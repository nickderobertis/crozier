

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .failed_validation import FailedValidation
from .indexed_failed_validations import IndexedFailedValidations


class ProblemDetails(UniversalBaseModel):
    """
    See [RFC 7807: Problem Details for HTTP APIs](https://tools.ietf.org/html/rfc7807)
    """

    type: typing.Optional[str] = None
    title: typing.Optional[str] = None
    status: typing.Optional[int] = pydantic.Field(default=None)
    """
    HTTP Status code.
    """

    detail: typing.Optional[str] = pydantic.Field(default=None)
    """
    Message detailing the problem.
    """

    instance: typing.Optional[str] = pydantic.Field(default=None)
    """
    generated problem instance number to correlate with logs
    """

    failed_validation: typing_extensions.Annotated[
        typing.Optional[typing.List[FailedValidation]],
        FieldMetadata(alias="failedValidation"),
        pydantic.Field(alias="failedValidation", description="Array of failed validation rules."),
    ] = None
    """
    Array of failed validation rules.
    """

    failed_validations: typing_extensions.Annotated[
        typing.Optional[typing.List[IndexedFailedValidations]],
        FieldMetadata(alias="failedValidations"),
        pydantic.Field(alias="failedValidations", description="Array of indexed failed validation rules."),
    ] = None
    """
    Array of indexed failed validation rules.
    """

    max_batch_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxBatchSize"),
        pydantic.Field(alias="maxBatchSize", description="Maximum processable batch size."),
    ] = None
    """
    Maximum processable batch size.
    """

    batch_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="batchSize"),
        pydantic.Field(alias="batchSize", description="Batch size sent when batch is too large."),
    ] = None
    """
    Batch size sent when batch is too large.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
