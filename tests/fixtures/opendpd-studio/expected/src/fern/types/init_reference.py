

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class InitReference(UniversalBaseModel):
    """
    Warm start (S17): the weights of a succeeded run of the same task and model start this training.
    """

    checkpoint_artifact_id: typing.Optional[str] = None
    checkpoint_sha256: typing.Optional[str] = None
    run_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
