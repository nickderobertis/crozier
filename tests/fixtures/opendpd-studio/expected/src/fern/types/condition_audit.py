

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ConditionAudit(UniversalBaseModel):
    """
    What the workspace says about a condition's dataset at report time (the card holds the rest).
    """

    condition_id: str
    dataset_id: str
    n_samples: typing.Optional[int] = None
    origin: str
    raw_sha256: typing.Optional[str] = None
    train_samples: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
