

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .certificate_list_response_certificates_item import CertificateListResponseCertificatesItem


class CertificateListResponse(UniversalBaseModel):
    certificates: typing.Optional[typing.List[CertificateListResponseCertificatesItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
