

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cbuae_account import CbuaeAccount
from .meta import Meta


class AccountsResponse(UniversalBaseModel):
    """
    A descriptor for an account.
    This is a composite object that may be expanded in the future to support
    additional account types for new API standards and account types.
    """

    data: typing.Optional[typing.List[CbuaeAccount]] = pydantic.Field(default=None)
    """
    Primary data for the resource
    """

    meta: typing.Optional[Meta] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
