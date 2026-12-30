

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .model_spec import ModelSpec


class DpdReference(UniversalBaseModel):
    checkpoint_artifact_id: typing.Optional[str] = None
    checkpoint_sha256: typing.Optional[str] = None
    model: typing.Optional[ModelSpec] = None
    run_id: str
    transfer: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
