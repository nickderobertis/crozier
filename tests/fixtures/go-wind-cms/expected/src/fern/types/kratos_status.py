

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class KratosStatus(UniversalBaseModel):
    """
    Kratos错误返回
    """

    code: typing.Optional[int] = pydantic.Field(default=None)
    """
    错误码
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    错误消息
    """

    reason: typing.Optional[str] = pydantic.Field(default=None)
    """
    错误原因
    """

    metadata: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    元数据
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
