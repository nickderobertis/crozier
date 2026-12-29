

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class HungergamesV1ListLeaderboardRequest(UniversalBaseModel):
    limit: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum number of entries. Defaults to 25.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
