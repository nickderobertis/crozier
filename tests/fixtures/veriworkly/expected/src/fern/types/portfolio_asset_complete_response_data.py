

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PortfolioAssetCompleteResponseData(UniversalBaseModel):
    id: typing.Optional[str] = None
    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Public CDN URL. Only returned after a server-side HEAD request against R2 confirms the
    uploaded object's size, content type, and (optionally) checksum match what was declared
    when the upload URL was requested.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
