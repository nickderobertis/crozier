

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class S3Error(UniversalBaseModel):
    error_call: typing.Optional[str] = None
    count: typing.Optional[int] = None
    bucket_name: typing.Optional[str] = None
    request_prefix: typing.Optional[str] = None
    status_code: typing.Optional[int] = None
    status_text: typing.Optional[str] = None
    role_arn: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
