

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .application_id import ApplicationId


class ApplicationList(UniversalBaseModel):
    """
    The properties of the application list.
    """

    application_list_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="applicationListName"),
        pydantic.Field(alias="applicationListName", description="The descriptive label for the application list."),
    ] = None
    """
    The descriptive label for the application list.
    """

    is_default: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDefault"),
        pydantic.Field(
            alias="isDefault", description="Specifies whether the application list is the default application list."
        ),
    ] = None
    """
    Specifies whether the application list is the default application list.
    """

    application_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[ApplicationId]],
        FieldMetadata(alias="applicationIds"),
        pydantic.Field(alias="applicationIds", description="The list of IDs for the applications."),
    ] = None
    """
    The list of IDs for the applications.
    """

    application_category_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="applicationCategoryIds"),
        pydantic.Field(alias="applicationCategoryIds", description="The list of IDs for the application categories."),
    ] = None
    """
    The list of IDs for the application categories.
    """

    created_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="The date and time that the application list was created."),
    ] = None
    """
    The date and time that the application list was created.
    """

    modified_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="modifiedAt"),
        pydantic.Field(alias="modifiedAt", description="The date and time that the application list was modified."),
    ] = None
    """
    The date and time that the application list was modified.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
