

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetApiV2ValetudoConfigInterfacesMqttResponseConnectionTls(UniversalBaseModel):
    enabled: bool
    ca: typing.Optional[str] = pydantic.Field(default=None)
    """
    This may optionally contain a CA certificate as a multi-line string. Filesystem paths are not supported.
    """

    ignore_certificate_errors: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="ignoreCertificateErrors"),
        pydantic.Field(
            alias="ignoreCertificateErrors",
            description="This option might be required when using a self-signed cert. Note that you will be exposing yourself to MITM attacks.",
        ),
    ] = None
    """
    This option might be required when using a self-signed cert. Note that you will be exposing yourself to MITM attacks.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
