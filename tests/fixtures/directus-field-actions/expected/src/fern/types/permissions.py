

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .permissions_action import PermissionsAction


class Permissions(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unique identifier for the permission.
    """

    collection: typing.Optional[str] = pydantic.Field(default=None)
    """
    What collection this permission applies to.
    """

    action: typing.Optional[PermissionsAction] = pydantic.Field(default=None)
    """
    What action this permission applies to.
    """

    permissions: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    JSON structure containing the permissions checks for this permission.
    """

    validation: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    JSON structure containing the validation checks for this permission.
    """

    presets: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    JSON structure containing the preset value for created/updated items.
    """

    fields: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    CSV of fields that the user is allowed to interact with.
    """

    policy: typing.Optional[typing.Any] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
