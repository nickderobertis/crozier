

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_address import AeAddress
from .ae_creditor_creditor_agent_scheme_name import AeCreditorCreditorAgentSchemeName


class AeCreditorCreditorAgent(UniversalBaseModel):
    """
    Refers to the Financial Institution.
    """

    scheme_name: typing_extensions.Annotated[
        AeCreditorCreditorAgentSchemeName,
        FieldMetadata(alias="SchemeName"),
        pydantic.Field(
            alias="SchemeName",
            description="The identification scheme for uniquely identifying the Agent.\n\n* BICFI: The BIC/SWIFT Code\n* Other: Identifier based on non-SWIFT payment system or local market scheme.",
        ),
    ]
    """
    The identification scheme for uniquely identifying the Agent.
    
    * BICFI: The BIC/SWIFT Code
    * Other: Identifier based on non-SWIFT payment system or local market scheme.
    """

    identification: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="Identification"),
        pydantic.Field(
            alias="Identification",
            description="Identifier that can be the BIC/SWIFT code or target payment scheme identifier.",
        ),
    ]
    """
    Identifier that can be the BIC/SWIFT code or target payment scheme identifier.
    """

    name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Name"),
        pydantic.Field(
            alias="Name",
            description="Name by which an agent is known and which is usually used to identify that agent.",
        ),
    ] = None
    """
    Name by which an agent is known and which is usually used to identify that agent.
    """

    postal_address: typing_extensions.Annotated[
        typing.Optional[AeAddress], FieldMetadata(alias="PostalAddress"), pydantic.Field(alias="PostalAddress")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
