

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ProposedHighlight(UniversalBaseModel):
    """
    The proposed new bullet for an `enrich` proposal — text only. The target work entry is the
    server-owned `targetWorkId`/`targetLabel` on the proposal envelope, so an owner edits the bullet
    text but can never re-point the merge to a different role (invariant 2).
    """

    text: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
