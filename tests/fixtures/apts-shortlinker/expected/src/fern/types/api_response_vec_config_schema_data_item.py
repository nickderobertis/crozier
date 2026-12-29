

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .action_type import ActionType
from .enum_option import EnumOption
from .value_type import ValueType


class ApiResponseVecConfigSchemaDataItem(UniversalBaseModel):
    """
    配置项的 schema 元信息
    """

    action: typing.Optional[ActionType] = None
    category: typing.Optional[str] = None
    default_value: str
    description: str
    editable: bool
    enum_options: typing.Optional[typing.List[EnumOption]] = None
    key: str
    order: int = pydantic.Field()
    """
    排序顺序（基于 Forge registry 中定义的顺序）
    """

    requires_restart: bool
    value_type: ValueType

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
