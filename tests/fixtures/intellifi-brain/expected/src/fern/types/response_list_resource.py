

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ResponseListResource(UniversalBaseModel):
    status: typing.Optional[int] = pydantic.Field(default=None)
    """
    Status code
    """

    total: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total items in the list
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
