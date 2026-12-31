

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .asset_uid import AssetUid
from .whois import Whois


class WhoisResponse(UniversalBaseModel):
    """
    Whois data.
    """

    whois: typing.Optional[Whois] = None
    asset_uid: typing.Optional[AssetUid] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
