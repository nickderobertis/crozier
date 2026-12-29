

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class FailureHandlingConfig(UniversalBaseModel):
    """
    Configuration for handling different types of failures during data source processing.
    """

    skip_list_failures: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to skip failed batches/lists and continue processing
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
