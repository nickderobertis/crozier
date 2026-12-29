

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .interceptor_hook import InterceptorHook
from .interceptor_mode import InterceptorMode
from .interceptor_type import InterceptorType


class Interceptor(UniversalBaseModel):
    interceptor_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="interceptorId"), pydantic.Field(alias="interceptorId")
    ] = None
    name: typing.Optional[str] = None
    version: typing.Optional[str] = None
    description: typing.Optional[str] = None
    type: typing.Optional[InterceptorType] = None
    hooks: typing.Optional[typing.List[InterceptorHook]] = None
    mode: typing.Optional[InterceptorMode] = None
    fail_open: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="failOpen"), pydantic.Field(alias="failOpen")
    ] = None
    enabled: typing.Optional[bool] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
