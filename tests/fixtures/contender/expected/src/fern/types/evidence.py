

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Evidence(UniversalBaseModel):
    """
    The verbatim source span supporting a proposal, so the owner can trust what enters the
    master. `verified` is True when the server confirmed the snippet appears in the source
    document (best-effort substring check); a non-verbatim snippet is flagged, never gates apply.
    """

    snippet: str
    verified: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
