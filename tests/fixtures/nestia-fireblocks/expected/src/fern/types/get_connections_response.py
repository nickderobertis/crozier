

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .paging import Paging
from .session_dto import SessionDto


class GetConnectionsResponse(UniversalBaseModel):
    data: typing.List[SessionDto] = pydantic.Field()
    """
    Array with the requested Web3 connection's data
    """

    paging: typing.Optional[Paging] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
