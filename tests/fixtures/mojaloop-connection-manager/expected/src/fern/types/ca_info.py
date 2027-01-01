

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .validation_list import ValidationList
from .validation_state import ValidationState


class CaInfo(UniversalBaseModel):
    root_certificate: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rootCertificate"),
        pydantic.Field(alias="rootCertificate", description="PEM-encoded certificate"),
    ] = None
    """
    PEM-encoded certificate
    """

    intermediate_chain: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="intermediateChain"),
        pydantic.Field(alias="intermediateChain", description="PEM-encoded certificate"),
    ] = None
    """
    PEM-encoded certificate
    """

    private_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="privateKey"),
        pydantic.Field(alias="privateKey", description="PEM-encoded private key"),
    ] = None
    """
    PEM-encoded private key
    """

    validations: typing.Optional[ValidationList] = None
    validation_state: typing_extensions.Annotated[
        typing.Optional[ValidationState],
        FieldMetadata(alias="validationState"),
        pydantic.Field(alias="validationState"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
