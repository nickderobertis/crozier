

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .software_statement_properties import SoftwareStatementProperties


class Tpp(UniversalBaseModel):
    """
    The TPP record as held by Ozone. If Ozone TPP Connect has been integrated into a directory, the `directoryRecord` provides the TPP's directory record as held by Ozone in base 64 encoded format.
    """

    client_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="clientId"),
        pydantic.Field(
            alias="clientId", description="The client identifier for the TPP as issued by the Trust Framework"
        ),
    ]
    """
    The client identifier for the TPP as issued by the Trust Framework
    """

    tpp_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="tppId"),
        pydantic.Field(alias="tppId", description="The identifier used by the API Hub to uniquely identify the TPP"),
    ]
    """
    The identifier used by the API Hub to uniquely identify the TPP
    """

    tpp_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="tppName"),
        pydantic.Field(alias="tppName", description="The TPP name recorded in the Trust Framework"),
    ]
    """
    The TPP name recorded in the Trust Framework
    """

    obie_tpp_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="obieTppId"),
        pydantic.Field(
            alias="obieTppId",
            description="The UK market TPP identifier. This property is not used for CBUAE and is therefore marked as deprecated.",
        ),
    ] = None
    """
    The UK market TPP identifier. This property is not used for CBUAE and is therefore marked as deprecated.
    """

    software_statement_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="softwareStatementId"),
        pydantic.Field(alias="softwareStatementId", description="The software statement identifier for the Client."),
    ]
    """
    The software statement identifier for the Client.
    """

    obie_software_statement_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="obieSoftwareStatementId"),
        pydantic.Field(
            alias="obieSoftwareStatementId",
            description="The UK market software statement identifier. This property is not used for CBUAE and is therefore marked as deprecated.",
        ),
    ] = None
    """
    The UK market software statement identifier. This property is not used for CBUAE and is therefore marked as deprecated.
    """

    obie_software_statement_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="obieSoftwareStatementName"),
        pydantic.Field(
            alias="obieSoftwareStatementName",
            description="The UK market software statement name. This property is not used for CBUAE and is therefore marked as deprecated.",
        ),
    ] = None
    """
    The UK market software statement name. This property is not used for CBUAE and is therefore marked as deprecated.
    """

    directory_record: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="directoryRecord"),
        pydantic.Field(
            alias="directoryRecord",
            description="The latest copy of the TPP directory record retrieve from the CBUAE Trust Framework directory, encoded as a Base 64 string",
        ),
    ] = None
    """
    The latest copy of the TPP directory record retrieve from the CBUAE Trust Framework directory, encoded as a Base 64 string
    """

    ssa: typing.Optional[str] = pydantic.Field(default=None)
    """
    The encoded Software Statement Assertion. This property is not used for CBUAE and is therefore marked as deprecated.
    """

    decoded_ssa: typing_extensions.Annotated[
        SoftwareStatementProperties, FieldMetadata(alias="decodedSsa"), pydantic.Field(alias="decodedSsa")
    ]
    org_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="orgId"),
        pydantic.Field(alias="orgId", description="The organization identifier for the TPP"),
    ]
    """
    The organization identifier for the TPP
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
