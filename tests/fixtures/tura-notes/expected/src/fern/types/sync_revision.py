

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SyncRevision(UniversalBaseModel):
    id: str
    note: str
    parents: typing.List[str]
    device: str = pydantic.Field()
    """
    Client-asserted causal device identity, not an authentication identity.
    """

    path: str = pydantic.Field()
    """
    Workspace-relative visible Markdown path. Every historical path must remain within the credential scope.
    """

    content: typing.Optional[str] = pydantic.Field(default=None)
    """
    BLAKE3 of exact original bytes, or null for a tombstone.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
