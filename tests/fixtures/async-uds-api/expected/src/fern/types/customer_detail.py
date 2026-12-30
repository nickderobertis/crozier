

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .customer import Customer
from .tag_model import TagModel


class CustomerDetail(Customer):
    """
    Customer information.
    """

    tags: typing.Optional[typing.List[TagModel]] = pydantic.Field(default=None)
    """
    Customer tags list.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
