

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Pagination(UniversalBaseModel):
    offset: typing.Optional[int] = None
    limit: typing.Optional[int] = None
    total: typing.Optional[int] = None
    next: typing.Optional[str] = pydantic.Field(default=None)
    """
    Link to the next subset of resources qualified.
    Empty if no more resources are to be returned.
    """

    previous: typing.Optional[str] = pydantic.Field(default=None)
    """
    Link to the previous subset of resources qualified.
    Empty if current subset is the first subset returned.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
