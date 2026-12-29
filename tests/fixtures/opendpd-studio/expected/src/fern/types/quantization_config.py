

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class QuantizationConfig(UniversalBaseModel):
    enabled: typing.Optional[bool] = None
    label: typing.Optional[str] = None
    n_bits_a: typing.Optional[int] = None
    n_bits_w: typing.Optional[int] = None
    pretrained_checkpoint_artifact_id: typing.Optional[str] = None
    pretrained_checkpoint_sha256: typing.Optional[str] = None
    pretrained_run_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
