

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .account_feature import AccountFeature


class CurrentAccount(UniversalBaseModel):
    features: typing.Optional[typing.Dict[str, AccountFeature]] = pydantic.Field(default=None)
    """
    The available features for the Account
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The unique identifier of the Account
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
