

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .csr_parameters_extensions import CsrParametersExtensions
from .csr_parameters_subject import CsrParametersSubject


class CsrParameters(UniversalBaseModel):
    """
    Parameters used to create the CSR
    """

    subject: typing.Optional[CsrParametersSubject] = pydantic.Field(default=None)
    """
    CSR Subject
    """

    extensions: typing.Optional[CsrParametersExtensions] = pydantic.Field(default=None)
    """
    X.509 extensions.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
