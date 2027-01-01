

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .changelog_entry_type import ChangelogEntryType
from .changelog_pr_ref import ChangelogPrRef


class ChangelogEntry(UniversalBaseModel):
    id: str
    version: str = pydantic.Field()
    """
    Semantic version string, unique across entries.
    """

    title: str
    summary: typing.Optional[str] = None
    type: ChangelogEntryType
    published_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="publishedAt"), pydantic.Field(alias="publishedAt")
    ]
    github_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="githubUrl"), pydantic.Field(alias="githubUrl")
    ] = None
    added: typing.Optional[typing.List[str]] = None
    improved: typing.Optional[typing.List[str]] = None
    fixed: typing.Optional[typing.List[str]] = None
    breaking: typing.Optional[typing.List[str]] = None
    security: typing.Optional[typing.List[str]] = None
    tags: typing.Optional[typing.List[str]] = None
    pr_refs: typing_extensions.Annotated[
        typing.Optional[typing.List[ChangelogPrRef]], FieldMetadata(alias="prRefs"), pydantic.Field(alias="prRefs")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
