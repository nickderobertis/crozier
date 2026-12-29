

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .brain_page_contradiction import BrainPageContradiction
from .brain_page_fact import BrainPageFact
from .brain_page_links import BrainPageLinks
from .brain_page_take import BrainPageTake
from .brain_page_timeline import BrainPageTimeline


class BrainObjectPage(UniversalBaseModel):
    body: str
    content_hash: typing.Optional[str] = None
    contradictions: typing.List[BrainPageContradiction]
    deleted: bool
    edit_block_reason: typing.Optional[str] = None
    editable: bool
    effective_date: typing.Optional[str] = None
    facts: typing.List[BrainPageFact]
    library_managed: typing.Optional[bool] = pydantic.Field(default=None)
    """
    True when a Brain Source owns the body projection. Use edit_block_reason to select the supported management action.
    """

    links: BrainPageLinks
    meta: typing.Dict[str, typing.Any]
    rendered: str
    slug: str
    subtype: typing.Optional[str] = None
    tags: typing.List[str]
    takes: typing.List[BrainPageTake]
    timelines: typing.List[BrainPageTimeline]
    title: str
    type: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
