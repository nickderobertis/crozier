

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PolicyRequestModificationRequestModelModificationModel_AddComment(UniversalBaseModel):
    command: typing.Literal["add_comment"] = "add_comment"
    comment_text: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PolicyRequestModificationRequestModelModificationModel_UpdateChange(UniversalBaseModel):
    command: typing.Literal["update_change"] = "update_change"
    policy_document: typing.Dict[str, typing.Any]
    change_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


PolicyRequestModificationRequestModelModificationModel = typing_extensions.Annotated[
    typing.Union[
        PolicyRequestModificationRequestModelModificationModel_AddComment,
        PolicyRequestModificationRequestModelModificationModel_UpdateChange,
    ],
    pydantic.Field(discriminator="command"),
]
