

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class NewsV1ListNewsRequest(UniversalBaseModel):
    page_size: typing.Optional[int] = pydantic.Field(default=None)
    """
    The maximum number of news to return. The service may return fewer than
     this value.
     If unspecified, at most 15 news will be returned.
     The maximum value is 50; values above 50 will be coerced to 50.
    """

    page_token: typing.Optional[str] = pydantic.Field(default=None)
    """
    A page token, received from a previous `ListBooks` call.
     Provide this to retrieve the subsequent page.
    
     When paginating, all other parameters provided to `ListBooks` must match
     the call that provided the page token.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
