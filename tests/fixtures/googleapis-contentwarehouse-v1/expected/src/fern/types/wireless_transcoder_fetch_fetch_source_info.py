

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class WirelessTranscoderFetchFetchSourceInfo(UniversalBaseModel):
    """
    To tag which fetcher satisfied this fetch request with optional detail.
    """

    detail: typing.Optional[str] = pydantic.Field(default=None)
    """
    Provides fetcher-specific detail about how source satisfied the request.
    """

    source: typing.Optional[str] = pydantic.Field(default=None)
    """
    The fetcher that ultimately satisfied this fetch request.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
