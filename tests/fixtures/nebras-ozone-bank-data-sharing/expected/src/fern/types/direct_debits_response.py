

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cbuae_direct_debit import CbuaeDirectDebit
from .meta import Meta


class DirectDebitsResponse(UniversalBaseModel):
    """
    The properties of a direct debit.
    """

    data: typing.Optional[typing.List[CbuaeDirectDebit]] = pydantic.Field(default=None)
    """
    Primary data for the resource.
    """

    meta: typing.Optional[Meta] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
