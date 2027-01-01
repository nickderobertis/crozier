

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ReviewAttributes(UniversalBaseModel):
    content: str = pydantic.Field()
    """
    Review's content
    """

    rate: float = pydantic.Field()
    """
    User's rate to this product
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Review's creation date
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Review's last update date
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
