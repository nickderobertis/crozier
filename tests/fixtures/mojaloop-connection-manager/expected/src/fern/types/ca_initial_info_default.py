

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ca_initial_info_default_signature_algorithm import CaInitialInfoDefaultSignatureAlgorithm
from .ca_initial_info_default_usages_item import CaInitialInfoDefaultUsagesItem


class CaInitialInfoDefault(UniversalBaseModel):
    """
    To be used as default when generating keys, CSRs and certs
    """

    expiry: typing.Optional[str] = pydantic.Field(default=None)
    """
    This should contain a time duration in the form understood by Go's time package ( https://golang.org/pkg/time/#ParseDuration ). This unfortunately means that the maximum unit of time that can be used here is the hour. Example 8760h ( = 1 year ). Default: "87600h", // 10 years
    """

    usages: typing.Optional[typing.List[CaInitialInfoDefaultUsagesItem]] = pydantic.Field(default=None)
    """
    Key usages
    """

    signature_algorithm: typing.Optional[CaInitialInfoDefaultSignatureAlgorithm] = pydantic.Field(default=None)
    """
    Signature algorithm to use when signing certificates.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
