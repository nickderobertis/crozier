

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ca_csr_key_algo import CaCsrKeyAlgo


class CaCsrKey(UniversalBaseModel):
    """
    Key generation parameters
    """

    algo: CaCsrKeyAlgo
    size: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
