

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ca_csr_dn import CaCsrDn
from .ca_csr_key import CaCsrKey


class CaInitialInfoCsr(UniversalBaseModel):
    """
    CA root certificate parameters
    """

    hosts: typing.List[str] = pydantic.Field()
    """
    List of hostnames.
    """

    names: typing.List[CaCsrDn] = pydantic.Field()
    """
    List of DN names.
    """

    key: CaCsrKey

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
