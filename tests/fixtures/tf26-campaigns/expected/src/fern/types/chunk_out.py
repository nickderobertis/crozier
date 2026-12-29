

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ChunkOut(UniversalBaseModel):
    """
    One retrieved passage, with the link that proves it.
    """

    score: float
    cite_url: str = pydantic.Field()
    """
    Openable: page#anchor, or form.pdf#page=7.
    """

    text: str
    bank: typing.Optional[str] = None
    title: typing.Optional[str] = None
    doc_kind: typing.Optional[str] = None
    source_type: typing.Optional[str] = None
    campaign_end: typing.Optional[str] = None
    from_vision: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Read by OCR from a scanned page. The UI should mark it, and the agent should hedge on exact figures taken from it.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
