

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .sync_revision import SyncRevision


class SyncPage(UniversalBaseModel):
    workspace: str
    revisions: typing.List[SyncRevision]
    heads: typing.Dict[str, str] = pydantic.Field()
    """
    Current heads for notes appearing on this page, possibly later than the page revisions.
    """

    next_cursor: int
    has_more: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
