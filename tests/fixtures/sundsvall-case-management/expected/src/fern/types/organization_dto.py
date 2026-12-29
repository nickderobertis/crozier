

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .stakeholder_dto import StakeholderDto


class OrganizationDto(StakeholderDto):
    """
    Organization model
    """

    organization_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="organizationName"),
        pydantic.Field(alias="organizationName", description="Organization name"),
    ]
    """
    Organization name
    """

    organization_number: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="organizationNumber"),
        pydantic.Field(alias="organizationNumber", description="Organization number with 10 or 12 digits."),
    ]
    """
    Organization number with 10 or 12 digits.
    """

    authorized_signatory: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="authorizedSignatory"),
        pydantic.Field(alias="authorizedSignatory", description="The authorized signatory"),
    ] = None
    """
    The authorized signatory
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
