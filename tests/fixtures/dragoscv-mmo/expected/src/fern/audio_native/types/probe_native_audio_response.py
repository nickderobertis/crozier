

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .probe_native_audio_response_product import ProbeNativeAudioResponseProduct


class ProbeNativeAudioResponse(UniversalBaseModel):
    ok: bool
    product: ProbeNativeAudioResponseProduct
    version: str
    platform: str
    headless: bool
    available: bool
    reason: typing.Optional[str] = None
    capabilities: typing.List[str]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
