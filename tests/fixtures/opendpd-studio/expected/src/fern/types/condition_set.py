

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .condition import Condition


class ConditionSet(UniversalBaseModel):
    """
    The data card. ``card_sha256`` covers everything but ``created_at`` and itself.
    """

    card_sha256: typing.Optional[str] = None
    conditions: typing.List[Condition]
    created_at: typing.Optional[dt.datetime] = None
    device: str
    dimension: str
    held_out_policy: typing.Optional[str] = None
    schema_version: typing.Optional[int] = None
    set_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
