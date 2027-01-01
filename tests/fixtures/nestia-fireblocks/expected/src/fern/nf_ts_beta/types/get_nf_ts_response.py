

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.paging import Paging
from ...types.token_response import TokenResponse


class GetNfTsResponse(UniversalBaseModel):
    paging: typing.Optional[Paging] = None
    data: typing.Optional[typing.List[TokenResponse]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
