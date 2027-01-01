

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .unsupported_media_type_error_body_meta import UnsupportedMediaTypeErrorBodyMeta


class UnsupportedMediaTypeErrorBody(UniversalBaseModel):
    """
    Unsupported media type
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Error title
    """

    status: typing.Optional[str] = None
    detail: typing.Optional[str] = pydantic.Field(default=None)
    """
    Detailed description of the error
    """

    meta: typing.Optional[UnsupportedMediaTypeErrorBodyMeta] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
