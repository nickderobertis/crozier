

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .operation_display import OperationDisplay
from .operation_properties import OperationProperties


class Operation(UniversalBaseModel):
    """
    Operations.
    """

    display: typing.Optional[OperationDisplay] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the operation.
    """

    origin: typing.Optional[str] = pydantic.Field(default=None)
    """
    Origin of the operation.
    """

    properties: typing.Optional[OperationProperties] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
