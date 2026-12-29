

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_lsp_client_diagnostics_properties import EventLspClientDiagnosticsProperties
from .event_lsp_client_diagnostics_type import EventLspClientDiagnosticsType


class EventLspClientDiagnostics(UniversalBaseModel):
    type: EventLspClientDiagnosticsType
    properties: EventLspClientDiagnosticsProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
