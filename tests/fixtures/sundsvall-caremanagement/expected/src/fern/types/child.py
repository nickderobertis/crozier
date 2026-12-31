

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .child_residence_extent import ChildResidenceExtent


class Child(UniversalBaseModel):
    """
    A child included in the financial assistance application.
    """

    party_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="partyId"),
        pydantic.Field(alias="partyId", description="Party id (personId GUID) of the child"),
    ] = None
    """
    Party id (personId GUID) of the child
    """

    first_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="firstName"),
        pydantic.Field(alias="firstName", description="First name"),
    ] = None
    """
    First name
    """

    last_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lastName"), pydantic.Field(alias="lastName", description="Last name")
    ] = None
    """
    Last name
    """

    school_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="schoolName"),
        pydantic.Field(alias="schoolName", description="Name of the child's school"),
    ] = None
    """
    Name of the child's school
    """

    residence_extent: typing_extensions.Annotated[
        typing.Optional[ChildResidenceExtent],
        FieldMetadata(alias="residenceExtent"),
        pydantic.Field(alias="residenceExtent", description="Extent of residence in the home"),
    ] = None
    """
    Extent of residence in the home
    """

    days_in_home: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="daysInHome"),
        pydantic.Field(alias="daysInHome", description="Number of days per month the child lives in the home"),
    ] = None
    """
    Number of days per month the child lives in the home
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
