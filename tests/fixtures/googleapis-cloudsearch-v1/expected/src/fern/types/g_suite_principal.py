

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GSuitePrincipal(UniversalBaseModel):
    gsuite_domain: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="gsuiteDomain"),
        pydantic.Field(
            alias="gsuiteDomain",
            description="This principal represents all users of the Google Workspace domain of the customer.",
        ),
    ] = None
    """
    This principal represents all users of the Google Workspace domain of the customer.
    """

    gsuite_group_email: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gsuiteGroupEmail"),
        pydantic.Field(
            alias="gsuiteGroupEmail", description="This principal references a Google Workspace group name."
        ),
    ] = None
    """
    This principal references a Google Workspace group name.
    """

    gsuite_user_email: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gsuiteUserEmail"),
        pydantic.Field(
            alias="gsuiteUserEmail", description="This principal references a Google Workspace user account."
        ),
    ] = None
    """
    This principal references a Google Workspace user account.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
