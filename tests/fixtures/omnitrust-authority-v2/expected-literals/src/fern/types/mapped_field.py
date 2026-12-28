

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .extension_value_encoding import ExtensionValueEncoding
from .field_source import FieldSource
from .general_name_type import GeneralNameType


class Base(UniversalBaseModel):
    order: typing.Optional[int] = pydantic.Field(default=None)
    """
    Ordering index for fields of the same type (e.g. RDN components); ascending
    """

    source: typing.Optional[FieldSource] = pydantic.Field(default=None)
    """
    Provenance of the value when reconciling CSR vs platform-projected values
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class MappedField_Rdn(Base):
    """
    Describes a single target field within an object; concrete type is determined by fieldType
    """

    field_type: typing_extensions.Annotated[
        typing.Literal["rdn"], FieldMetadata(alias="fieldType"), pydantic.Field(alias="fieldType")
    ] = "rdn"
    rdn: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class MappedField_San(Base):
    """
    Describes a single target field within an object; concrete type is determined by fieldType
    """

    field_type: typing_extensions.Annotated[
        typing.Literal["san"], FieldMetadata(alias="fieldType"), pydantic.Field(alias="fieldType")
    ] = "san"
    general_name_type: typing_extensions.Annotated[
        GeneralNameType, FieldMetadata(alias="generalNameType"), pydantic.Field(alias="generalNameType")
    ]
    other_name_oid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="otherNameOid"), pydantic.Field(alias="otherNameOid")
    ] = None
    other_name_value_encoding: typing_extensions.Annotated[
        typing.Optional[ExtensionValueEncoding],
        FieldMetadata(alias="otherNameValueEncoding"),
        pydantic.Field(alias="otherNameValueEncoding"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class MappedField_Extension(Base):
    """
    Describes a single target field within an object; concrete type is determined by fieldType
    """

    field_type: typing_extensions.Annotated[
        typing.Literal["extension"], FieldMetadata(alias="fieldType"), pydantic.Field(alias="fieldType")
    ] = "extension"
    extension_oid: typing_extensions.Annotated[
        str, FieldMetadata(alias="extensionOid"), pydantic.Field(alias="extensionOid")
    ]
    critical_overridable: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="criticalOverridable"), pydantic.Field(alias="criticalOverridable")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class MappedField_KeyUsage(Base):
    value: "KeyUsageMappedField"
    field_type: typing_extensions.Annotated[
        typing.Literal["keyUsage"], FieldMetadata(alias="fieldType"), pydantic.Field(alias="fieldType")
    ] = "keyUsage"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True


class MappedField_ExtendedKeyUsage(Base):
    value: "ExtendedKeyUsageMappedField"
    field_type: typing_extensions.Annotated[
        typing.Literal["extendedKeyUsage"], FieldMetadata(alias="fieldType"), pydantic.Field(alias="fieldType")
    ] = "extendedKeyUsage"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True


MappedField = typing_extensions.Annotated[
    typing.Union[
        MappedField_Rdn, MappedField_San, MappedField_Extension, MappedField_KeyUsage, MappedField_ExtendedKeyUsage
    ],
    pydantic.Field(discriminator="field_type"),
]
from .extended_key_usage_mapped_field import ExtendedKeyUsageMappedField
from .key_usage_mapped_field import KeyUsageMappedField

update_forward_refs(
    MappedField_KeyUsage,
    ExtendedKeyUsageMappedField=ExtendedKeyUsageMappedField,
    KeyUsageMappedField=KeyUsageMappedField,
    MappedField=MappedField,
)
update_forward_refs(
    MappedField_ExtendedKeyUsage,
    ExtendedKeyUsageMappedField=ExtendedKeyUsageMappedField,
    KeyUsageMappedField=KeyUsageMappedField,
    MappedField=MappedField,
)
