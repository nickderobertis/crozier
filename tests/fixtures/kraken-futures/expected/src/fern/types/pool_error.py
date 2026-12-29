

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PoolError(UniversalBaseModel):
    severity: str = pydantic.Field()
    """
    Severity of the error
    """

    error_class: str = pydantic.Field()
    """
    Class of the error
    """

    type: str = pydantic.Field()
    """
    Type of the error
    """

    msg: str = pydantic.Field()
    """
    Message associated with the error
    """

    value: str = pydantic.Field()
    """
    Value related to the error
    """

    field: str = pydantic.Field()
    """
    Field related to the error
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
