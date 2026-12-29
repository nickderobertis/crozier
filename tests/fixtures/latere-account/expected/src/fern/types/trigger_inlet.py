

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .trigger_inlet_kind import TriggerInletKind


class TriggerInlet(UniversalBaseModel):
    address: typing.Optional[str] = pydantic.Field(default=None)
    """
    The address of a trigger of kind `mail`; a link's secret is never listed.
    """

    issued_at: dt.datetime
    kind: TriggerInletKind
    trigger_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
