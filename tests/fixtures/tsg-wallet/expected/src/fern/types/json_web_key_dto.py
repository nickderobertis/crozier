

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class JsonWebKeyDto(UniversalBaseModel):
    alg: typing.Optional[str] = None
    crv: typing.Optional[str] = None
    e: typing.Optional[str] = None
    ext: typing.Optional[bool] = None
    key_ops: typing.Optional[typing.List[str]] = None
    kid: typing.Optional[str] = None
    kty: str
    n: typing.Optional[str] = None
    use: typing.Optional[str] = None
    x: typing.Optional[str] = None
    y: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
