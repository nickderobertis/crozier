

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .param_spec_info import ParamSpecInfo


class ModelInfo(UniversalBaseModel):
    """
    Registry descriptor as seen by clients (opendpd.core.registry.ModelDescriptor).
    """

    constraints: typing.Optional[str] = None
    devices_tested: typing.List[str]
    display_name: str
    evidence: typing.Optional[str] = None
    execution_semantics: str
    export_formats: typing.List[str]
    family: str
    key: str
    legacy_backbone: str
    lookahead_note: str
    lookahead_samples: typing.Optional[int] = None
    params: typing.List[ParamSpecInfo]
    reference: typing.Optional[str] = None
    roles: typing.List[str]
    status: str
    training_method: str
    weights_from: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
