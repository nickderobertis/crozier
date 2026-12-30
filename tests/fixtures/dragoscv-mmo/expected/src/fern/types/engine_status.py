

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .engine_status_id import EngineStatusId


class EngineStatus(UniversalBaseModel):
    id: EngineStatusId
    ready: bool
    installed: bool
    capabilities: typing.List[str]
    version: typing.Optional[str] = None
    device: typing.Optional[typing.Dict[str, typing.Any]] = None
    install_hint: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="installHint"), pydantic.Field(alias="installHint")
    ] = None
    error: typing.Optional[str] = None
    extra: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
