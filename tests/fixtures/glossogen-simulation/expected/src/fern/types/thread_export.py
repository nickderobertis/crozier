

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .thread_export_meta import ThreadExportMeta
from .thread_export_request import ThreadExportRequest


class ThreadExport(UniversalBaseModel):
    """
    Full export: provenance ``meta`` plus a drop-in provider ``request`` body.
    """

    meta: ThreadExportMeta
    request: ThreadExportRequest

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
