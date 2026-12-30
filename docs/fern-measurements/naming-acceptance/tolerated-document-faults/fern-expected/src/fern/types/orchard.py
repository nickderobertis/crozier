

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ledger import Ledger
from .season import Season


class Orchard(UniversalBaseModel):
    kind: str
    name: str
    pickers: typing.Optional[typing.List[typing.Any]] = None
    rows: typing.Optional[int] = pydantic.Field(default=None)
    """
    Decoded twice: ââ rows.
    """

    ledger: typing.Optional[Ledger] = None
    season: typing.Optional[Season] = None
    variety: typing.Optional[typing.Any] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
