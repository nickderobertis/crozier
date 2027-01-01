

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .claim import Claim


class ClaimListResponse(UniversalBaseModel):
    items: typing.Optional[typing.List[Claim]] = None
    total: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total number of claims
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
