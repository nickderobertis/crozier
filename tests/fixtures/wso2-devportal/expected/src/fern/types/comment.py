

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .comment_entry_point import CommentEntryPoint
from .commenter_info import CommenterInfo


class Comment(UniversalBaseModel):
    id: typing.Optional[str] = None
    content: str
    created_time: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="createdTime"), pydantic.Field(alias="createdTime")
    ] = None
    created_by: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="createdBy"), pydantic.Field(alias="createdBy")
    ] = None
    updated_time: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="updatedTime"), pydantic.Field(alias="updatedTime")
    ] = None
    category: typing.Optional[str] = None
    parent_comment_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="parentCommentId"), pydantic.Field(alias="parentCommentId")
    ] = None
    entry_point: typing_extensions.Annotated[
        typing.Optional[CommentEntryPoint], FieldMetadata(alias="entryPoint"), pydantic.Field(alias="entryPoint")
    ] = None
    commenter_info: typing_extensions.Annotated[
        typing.Optional[CommenterInfo], FieldMetadata(alias="commenterInfo"), pydantic.Field(alias="commenterInfo")
    ] = None
    replies: typing.Optional["CommentList"] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .comment_list import CommentList

update_forward_refs(Comment, CommentList=CommentList)
