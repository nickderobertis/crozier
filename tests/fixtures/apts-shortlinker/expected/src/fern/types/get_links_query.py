

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetLinksQuery(UniversalBaseModel):
    created_after: typing.Optional[str] = None
    created_before: typing.Optional[str] = None
    only_active: typing.Optional[bool] = None
    only_expired: typing.Optional[bool] = None
    page: typing.Optional[int] = None
    page_size: typing.Optional[int] = None
    search: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
