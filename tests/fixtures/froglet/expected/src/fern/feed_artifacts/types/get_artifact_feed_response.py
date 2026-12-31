

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.ledger_artifact import LedgerArtifact


class GetArtifactFeedResponse(UniversalBaseModel):
    artifacts: typing.List[LedgerArtifact]
    active_offer_hashes: typing.List[str] = pydantic.Field()
    """
    Complete deterministic snapshot of exact signed Offer hashes active at response time. Consumers use this higher-layer projection to expire publication health when a revision is paused or unpublished; it is not a Kernel tombstone.
    """

    cursor_type: str = pydantic.Field()
    """
    Cursor type identifier (always `artifact_sequence`).
    """

    cursor_semantics: str = pydantic.Field()
    """
    Human-readable description of cursor semantics.
    """

    applied_cursor: int = pydantic.Field()
    """
    The cursor value applied for this response.
    """

    page_size: int = pydantic.Field()
    """
    Number of artifacts returned in this page.
    """

    has_more: bool = pydantic.Field()
    """
    Whether more artifacts are available beyond this page.
    """

    next_cursor: typing.Optional[int] = pydantic.Field(default=None)
    """
    Cursor to pass on the next request. Present only when `has_more` is `true`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
