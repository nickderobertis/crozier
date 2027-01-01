

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .transport_kind import TransportKind
from .transport_preference_mode import TransportPreferenceMode


class TransportPreference(UniversalBaseModel):
    transport: TransportKind
    mode: TransportPreferenceMode

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
