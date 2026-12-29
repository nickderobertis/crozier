

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ApiResponsePostNewLinkData(UniversalBaseModel):
    code: typing.Optional[str] = None
    expires_at: typing.Optional[str] = None
    force: typing.Optional[bool] = None
    password: typing.Optional[str] = None
    target: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
