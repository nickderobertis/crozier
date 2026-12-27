

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ExtensionMappedField(UniversalBaseModel):
    """
    Maps an attribute value to an X.509 extension
    """

    extension_oid: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="extensionOid"),
        pydantic.Field(alias="extensionOid", description="OID of the X.509 extension (dotted-decimal)"),
    ]
    """
    OID of the X.509 extension (dotted-decimal)
    """

    critical_overridable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="criticalOverridable"),
        pydantic.Field(
            alias="criticalOverridable",
            description="Whether the requester may override the default criticality of the extension",
        ),
    ] = None
    """
    Whether the requester may override the default criticality of the extension
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
