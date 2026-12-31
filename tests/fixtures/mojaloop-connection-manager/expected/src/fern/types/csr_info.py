

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .csr_info_extensions import CsrInfoExtensions
from .csr_info_subject import CsrInfoSubject


class CsrInfo(UniversalBaseModel):
    """
    CSR contents and info
    """

    subject: typing.Optional[CsrInfoSubject] = None
    extensions: typing.Optional[CsrInfoExtensions] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
