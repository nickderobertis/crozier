

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ContentServiceV1SearchPostHit(UniversalBaseModel):
    """
    搜索命中条目（最小字段集）
    """

    post_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="postId"),
        pydantic.Field(alias="postId", description="帖子 ID（用于后续 GetPost 详情查询）"),
    ] = None
    """
    帖子 ID（用于后续 GetPost 详情查询）
    """

    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    语言代码
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    标题（来自翻译，用于搜索结果展示）
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
