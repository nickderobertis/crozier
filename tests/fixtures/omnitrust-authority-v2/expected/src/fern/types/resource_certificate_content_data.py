

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .certificate_type import CertificateType


class ResourceCertificateContentData(UniversalBaseModel):
    """
    Content data for resource object attribute containing certificate content
    """

    uuid_: typing_extensions.Annotated[
        str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid", description="Resource identifier")
    ]
    """
    Resource identifier
    """

    name: str = pydantic.Field()
    """
    Resource name
    """

    certificate_type: typing_extensions.Annotated[
        typing.Optional[CertificateType],
        FieldMetadata(alias="certificateType"),
        pydantic.Field(alias="certificateType", description="Certificate type"),
    ] = None
    """
    Certificate type
    """

    content: typing.Optional[str] = pydantic.Field(default=None)
    """
    Base64 encoded content of the certificate
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
