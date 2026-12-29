

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .s3error_array import S3ErrorArray


class S3DetailsModel(UniversalBaseModel):
    query_url: typing.Optional[str] = None
    error_url: typing.Optional[str] = None
    errors: typing.Optional[S3ErrorArray] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
