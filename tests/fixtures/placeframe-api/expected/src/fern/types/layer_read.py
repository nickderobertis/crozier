

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LayerRead(UniversalBaseModel):
    id: str
    created_at: dt.datetime = pydantic.Field()
    """
    datetime with the constraint that the value must have timezone info
    """

    updated_at: dt.datetime = pydantic.Field()
    """
    datetime with the constraint that the value must have timezone info
    """

    name: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
