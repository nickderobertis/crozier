

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ca_initial_info_csr import CaInitialInfoCsr
from .ca_initial_info_default import CaInitialInfoDefault


class CaInitialInfo(UniversalBaseModel):
    """
    CA initial parameters
    """

    default: typing.Optional[CaInitialInfoDefault] = pydantic.Field(default=None)
    """
    To be used as default when generating keys, CSRs and certs
    """

    csr: CaInitialInfoCsr = pydantic.Field()
    """
    CA root certificate parameters
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
