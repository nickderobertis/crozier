

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .raw_certificate_data_authentication_type import RawCertificateDataAuthenticationType


class RawCertificateData(UniversalBaseModel):
    """
    Raw Certificate Data.
    """

    authentication_type: typing_extensions.Annotated[
        typing.Optional[RawCertificateDataAuthenticationType],
        FieldMetadata(alias="authenticationType"),
        pydantic.Field(alias="authenticationType", description="The authentication type."),
    ] = None
    """
    The authentication type.
    """

    certificate: str = pydantic.Field()
    """
    The base64 encoded certificate raw data.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
