

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AtsApplicationCv(UniversalBaseModel):
    file: typing.Optional[str] = None
    content_type: typing.Optional[str] = None
    filename: typing.Optional[str] = None
    size: typing.Optional[int] = None
    created_at: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
