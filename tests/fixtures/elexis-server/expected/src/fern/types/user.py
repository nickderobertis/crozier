

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class User(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    The unique identifier / username of the user.
    """

    first_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="firstName"),
        pydantic.Field(alias="firstName", description="The first name of the user."),
    ] = None
    """
    The first name of the user.
    """

    family_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="familyName"),
        pydantic.Field(alias="familyName", description="The family name of the user."),
    ] = None
    """
    The family name of the user.
    """

    email: str = pydantic.Field()
    """
    The email of the user.
    """

    associated_contact_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="associatedContactId"),
        pydantic.Field(
            alias="associatedContactId",
            description="The id of the associated contact, if used during create `firstName`, `familyName` and `email` are ignored.",
        ),
    ] = None
    """
    The id of the associated contact, if used during create `firstName`, `familyName` and `email` are ignored.
    """

    roles: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The access roles assigned to the user.
    """

    groups: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The groups this user belongs to.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
