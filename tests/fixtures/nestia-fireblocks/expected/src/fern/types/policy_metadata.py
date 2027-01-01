

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PolicyMetadata(UniversalBaseModel):
    """
    Policy related metadata
    """

    edited_by: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="editedBy"),
        pydantic.Field(alias="editedBy", description="The user id of the user who last edited the policy"),
    ] = None
    """
    The user id of the user who last edited the policy
    """

    edited_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="editedAt"),
        pydantic.Field(alias="editedAt", description="The timestamp of the last edit of the policy"),
    ] = None
    """
    The timestamp of the last edit of the policy
    """

    published_by: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="publishedBy"),
        pydantic.Field(alias="publishedBy", description="The user id of the user who last published the policy"),
    ] = None
    """
    The user id of the user who last published the policy
    """

    published_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="publishedAt"),
        pydantic.Field(alias="publishedAt", description="The timestamp of the last publish of the policy"),
    ] = None
    """
    The timestamp of the last publish of the policy
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
