

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .extension_value_encoding import ExtensionValueEncoding
from .general_name_type import GeneralNameType


class SanMappedField(UniversalBaseModel):
    """
    Maps an attribute value to a Subject Alternative Name entry
    """

    general_name_type: typing_extensions.Annotated[
        GeneralNameType,
        FieldMetadata(alias="generalNameType"),
        pydantic.Field(alias="generalNameType", description="SAN type"),
    ]
    """
    SAN type
    """

    other_name_oid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="otherNameOid"),
        pydantic.Field(
            alias="otherNameOid", description="OID of the otherName type; required when generalNameType is OTHER_NAME"
        ),
    ] = None
    """
    OID of the otherName type; required when generalNameType is OTHER_NAME
    """

    other_name_value_encoding: typing_extensions.Annotated[
        typing.Optional[ExtensionValueEncoding],
        FieldMetadata(alias="otherNameValueEncoding"),
        pydantic.Field(
            alias="otherNameValueEncoding",
            description="ASN.1 encoding for the otherName value; required when generalNameType is OTHER_NAME because different OtherName OIDs carry differently-typed values (e.g. UPN → UTF8String)",
        ),
    ] = None
    """
    ASN.1 encoding for the otherName value; required when generalNameType is OTHER_NAME because different OtherName OIDs carry differently-typed values (e.g. UPN → UTF8String)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
