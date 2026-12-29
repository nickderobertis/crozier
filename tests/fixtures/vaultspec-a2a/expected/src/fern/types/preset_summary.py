

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .authoring_capability import AuthoringCapability
from .document_capability import DocumentCapability
from .preset_origin import PresetOrigin
from .topology_type import TopologyType


class PresetSummary(UniversalBaseModel):
    """
    One discovered team preset and whether it is actually runnable.

    A preset whose TOML is missing or invalid is still listed with
    ``loadable=False`` and an ``unavailable_reason`` so the Rust backend sees the
    truthful set rather than a listing that omits or crashes on it. Descriptive
    fields are populated only when the preset loaded.
    """

    id: str
    loadable: bool
    unavailable_reason: typing.Optional[str] = None
    display_name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    topology: typing.Optional[TopologyType] = None
    worker_count: typing.Optional[int] = None
    required_roles: typing.Optional[typing.List[str]] = None
    authoring_capability: typing.Optional[AuthoringCapability] = None
    is_mock: typing.Optional[bool] = None
    origin: typing.Optional[PresetOrigin] = None
    supported_capabilities: typing.Optional[typing.List[DocumentCapability]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
