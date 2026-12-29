

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class HungergamesV1ListSeasonsRequest(UniversalBaseModel):
    next: typing.Optional[str] = pydantic.Field(default=None)
    """
    Cursor from a previous response for pagination.
    """

    limit: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum number of seasons. Defaults to 20.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
