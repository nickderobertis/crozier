

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .thread_export_meta_format import ThreadExportMetaFormat


class ThreadExportMeta(UniversalBaseModel):
    """
    Provenance describing which agent/run/round the exported thread came from.
    """

    run_id: str
    agent_id: str
    role_name: str
    model: str
    provider: str
    cutoff_round: typing.Optional[int] = None
    rounds_covered: str
    num_messages: int
    format: ThreadExportMetaFormat
    thinking_included: bool
    tools_flattened: bool
    exported_at: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
