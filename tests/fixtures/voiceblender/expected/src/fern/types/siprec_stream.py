

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SiprecStream(UniversalBaseModel):
    label: typing.Optional[str] = None
    leg_stream_id: typing.Optional[str] = None
    participant_id: typing.Optional[str] = None
    participant_aor: typing.Optional[str] = None
    participant_name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
