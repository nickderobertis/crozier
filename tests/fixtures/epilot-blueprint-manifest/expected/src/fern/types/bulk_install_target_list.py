

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .bulk_install_target import BulkInstallTarget


class BulkInstallTargetList(UniversalBaseModel):
    results: typing.Optional[typing.List[BulkInstallTarget]] = None
    next_cursor: typing.Optional[str] = pydantic.Field(default=None)
    """
    Opaque cursor for the next page. Absent on the last page.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(BulkInstallTargetList)
