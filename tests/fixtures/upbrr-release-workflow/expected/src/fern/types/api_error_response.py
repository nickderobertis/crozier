

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .operation_failure import OperationFailure


class ApiErrorResponse(UniversalBaseModel):
    error: str = pydantic.Field()
    """
    Safe human-readable error summary.
    """

    failure: typing.Optional[OperationFailure] = pydantic.Field(default=None)
    """
    Optional structured workflow failure metadata.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
