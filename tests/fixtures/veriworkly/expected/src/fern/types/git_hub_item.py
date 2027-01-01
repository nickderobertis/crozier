

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .git_hub_item_kind import GitHubItemKind
from .git_hub_item_status import GitHubItemStatus


class GitHubItem(UniversalBaseModel):
    id: typing.Optional[str] = None
    number: typing.Optional[int] = None
    title: typing.Optional[str] = None
    status: typing.Optional[GitHubItemStatus] = None
    kind: typing.Optional[GitHubItemKind] = None
    url: typing.Optional[str] = None
    labels: typing.Optional[typing.List[str]] = None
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
