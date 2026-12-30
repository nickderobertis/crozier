

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .control_kind import ControlKind
from .provider_native_control_option_response import ProviderNativeControlOptionResponse


class ProviderNativeControlResponse(UniversalBaseModel):
    control_id: str
    kind: ControlKind
    display_name: str
    options: typing.Optional[typing.List[ProviderNativeControlOptionResponse]] = None
    default_option_id: typing.Optional[str] = None
    description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
