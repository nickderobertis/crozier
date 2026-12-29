

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .validation_result_item import ValidationResultItem
from .validation_status import ValidationStatus


class ValidationResultsResponse(UniversalBaseModel):
    """
    Schema for validation results response.
    """

    job_id: str = pydantic.Field()
    """
    Job ID
    """

    status: ValidationStatus = pydantic.Field()
    """
    Job status
    """

    results: typing.List[ValidationResultItem] = pydantic.Field()
    """
    Validation results
    """

    summary: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    Summary statistics
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
