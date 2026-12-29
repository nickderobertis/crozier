

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .charge import Charge


class ChargeList(UniversalBaseModel):
    data: typing.Optional[typing.List[Charge]] = None
    has_more: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether more results exist beyond this page
    """

    total_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total number of matching charges
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    API URL for this list
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
