

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .payee_base import PayeeBase
from .supplementary_data import SupplementaryData


class Authorization2AllOf2(UniversalBaseModel):
    supplementary_data: typing.Optional[SupplementaryData] = None
    payee: typing.Optional[PayeeBase] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
