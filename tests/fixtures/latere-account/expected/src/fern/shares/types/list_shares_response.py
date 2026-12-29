

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.share import Share


class ListSharesResponse(UniversalBaseModel):
    items: typing.List[Share]
    next_cursor: typing.Optional[str] = pydantic.Field(default=None)
    """
    Present when another page follows.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
