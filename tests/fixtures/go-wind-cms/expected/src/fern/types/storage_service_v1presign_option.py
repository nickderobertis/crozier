

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class StorageServiceV1PresignOption(UniversalBaseModel):
    """
    预签名选项
    """

    method: typing.Optional[str] = pydantic.Field(default=None)
    """
    预签名使用的 HTTP 方法，例如 PUT 或 POST
    """

    expire_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="expireSeconds"),
        pydantic.Field(alias="expireSeconds", description="预签名有效期（秒）"),
    ] = None
    """
    预签名有效期（秒）
    """

    content_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contentType"),
        pydantic.Field(alias="contentType", description="预签名约束的 Content-Type（可选）"),
    ] = None
    """
    预签名约束的 Content-Type（可选）
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
