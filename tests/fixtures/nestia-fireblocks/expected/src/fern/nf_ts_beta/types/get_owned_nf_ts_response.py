

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.paging import Paging
from ...types.token_ownership_response import TokenOwnershipResponse


class GetOwnedNfTsResponse(UniversalBaseModel):
    paging: typing.Optional[Paging] = None
    data: typing.Optional[typing.List[TokenOwnershipResponse]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
