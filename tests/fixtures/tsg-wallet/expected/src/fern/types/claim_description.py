

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .base_display import BaseDisplay


class ClaimDescription(UniversalBaseModel):
    path: typing.List[typing.Optional[str]]
    mandatory: typing.Optional[bool] = None
    display: typing.Optional[typing.List[BaseDisplay]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
