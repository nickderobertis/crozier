

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ContactDto(UniversalBaseModel):
    data_governance_role_type_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DataGovernanceRoleTypeID"),
        pydantic.Field(
            alias="DataGovernanceRoleTypeID",
            description="The data governance role assigned to this contact if and only if the context has a data governance role (in context of TechnicalAssurance). The value is kept absent in all other cases.",
        ),
    ] = None
    """
    The data governance role assigned to this contact if and only if the context has a data governance role (in context of TechnicalAssurance). The value is kept absent in all other cases.
    """

    email_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="EmailAddress"),
        pydantic.Field(
            alias="EmailAddress",
            description="Contact email address. Property may be left empty where it is inappropriate to provide personally identifiable information.",
        ),
    ] = None
    """
    Contact email address. Property may be left empty where it is inappropriate to provide personally identifiable information.
    """

    name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Name"),
        pydantic.Field(
            alias="Name",
            description="Name of the individual contact. Property may be left empty where it is inappropriate to provide personally identifiable information.",
        ),
    ] = None
    """
    Name of the individual contact. Property may be left empty where it is inappropriate to provide personally identifiable information.
    """

    organisation_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="OrganisationID"),
        pydantic.Field(alias="OrganisationID", description="Reference to the company the contact is associated with."),
    ] = None
    """
    Reference to the company the contact is associated with.
    """

    phone_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PhoneNumber"),
        pydantic.Field(
            alias="PhoneNumber",
            description="Contact phone number. Property may be left empty where it is inappropriate to provide personally identifiable information.",
        ),
    ] = None
    """
    Contact phone number. Property may be left empty where it is inappropriate to provide personally identifiable information.
    """

    role_type_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="RoleTypeID"),
        pydantic.Field(
            alias="RoleTypeID",
            description="The identifier of a reference value for the role of the contact within the associated organization, such as Account owner, Sales Representative, Technical Support, Project Manager, Party Chief, Client Representative, Senior Observer.",
        ),
    ] = None
    """
    The identifier of a reference value for the role of the contact within the associated organization, such as Account owner, Sales Representative, Technical Support, Project Manager, Party Chief, Client Representative, Senior Observer.
    """

    workflow_persona_type_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="WorkflowPersonaTypeID"),
        pydantic.Field(
            alias="WorkflowPersonaTypeID",
            description="The persona in context of workflows associated with this contact, as used in TechnicalAssurance.",
        ),
    ] = None
    """
    The persona in context of workflows associated with this contact, as used in TechnicalAssurance.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
