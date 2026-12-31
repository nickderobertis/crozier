

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BulkInstallCounts(UniversalBaseModel):
    """
    Tally of target rows by status. Recomputed from target rows on each transition.
    """

    queued: typing.Optional[int] = None
    in_progress: typing.Optional[int] = None
    success: typing.Optional[int] = None
    partial_success: typing.Optional[int] = None
    failed: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
