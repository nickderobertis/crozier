

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class OperationDisplay(UniversalBaseModel):
    """
    Operation display properties.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description of the operation to be performed.
    """

    operation: typing.Optional[str] = pydantic.Field(default=None)
    """
    Operation to be performed on the resource.
    """

    provider: typing.Optional[str] = pydantic.Field(default=None)
    """
    Provider name.
    """

    resource: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type of resource in which the operation is performed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
