

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .update_permissions_request_data_comment import UpdatePermissionsRequestDataComment
from .update_permissions_request_data_create import UpdatePermissionsRequestDataCreate
from .update_permissions_request_data_delete import UpdatePermissionsRequestDataDelete
from .update_permissions_request_data_explain import UpdatePermissionsRequestDataExplain
from .update_permissions_request_data_read import UpdatePermissionsRequestDataRead
from .update_permissions_request_data_update import UpdatePermissionsRequestDataUpdate


class UpdatePermissionsRequestData(UniversalBaseModel):
    collection: typing.Optional[str] = pydantic.Field(default=None)
    """
    What collection this permission applies to.
    """

    comment: typing.Optional[UpdatePermissionsRequestDataComment] = pydantic.Field(default=None)
    """
    If the user can post comments.
    """

    create: typing.Optional[UpdatePermissionsRequestDataCreate] = pydantic.Field(default=None)
    """
    If the user can create items.
    """

    delete: typing.Optional[UpdatePermissionsRequestDataDelete] = pydantic.Field(default=None)
    """
    If the user can update items.
    """

    explain: typing.Optional[UpdatePermissionsRequestDataExplain] = pydantic.Field(default=None)
    """
    If the user is required to leave a comment explaining what was changed.
    """

    read: typing.Optional[UpdatePermissionsRequestDataRead] = pydantic.Field(default=None)
    """
    If the user can read items.
    """

    role: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unique identifier of the role this permission applies to.
    """

    read_field_blacklist: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Explicitly denies read access for specific fields.
    """

    status: typing.Optional[str] = pydantic.Field(default=None)
    """
    What status this permission applies to.
    """

    status_blacklist: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Explicitly denies specific statuses to be used.
    """

    update: typing.Optional[UpdatePermissionsRequestDataUpdate] = pydantic.Field(default=None)
    """
    If the user can update items.
    """

    write_field_blacklist: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Explicitly denies write access for specific fields.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
