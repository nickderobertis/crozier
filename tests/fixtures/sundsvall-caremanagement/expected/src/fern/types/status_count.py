

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class StatusCount(UniversalBaseModel):
    """
    Number of errands in a given status
    """

    status: typing.Optional[str] = pydantic.Field(default=None)
    """
    Status
    """

    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of errands in the status
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
