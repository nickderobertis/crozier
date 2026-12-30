

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .account_light_list import AccountLightList


class AliasDetail(UniversalBaseModel):
    """
    Details about one alias.
    """

    id: str
    name: str
    validity: int
    owner: str
    enabled: bool
    members: AccountLightList
    created: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
