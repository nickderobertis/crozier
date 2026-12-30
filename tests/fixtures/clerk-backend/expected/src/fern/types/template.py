

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .template_object import TemplateObject


class Template(UniversalBaseModel):
    id: typing.Optional[str] = None
    object: typing.Optional[TemplateObject] = pydantic.Field(default=None)
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    instance_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    the id of the instance the template belongs to
    """

    resource_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    whether this is a system (default) or user overridden) template
    """

    template_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    whether this is an email or SMS template
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    user-friendly name of the template
    """

    slug: typing.Optional[str] = pydantic.Field(default=None)
    """
    machine-friendly name of the template
    """

    position: typing.Optional[int] = pydantic.Field(default=None)
    """
    position with the listing of templates
    """

    can_revert: typing.Optional[bool] = pydantic.Field(default=None)
    """
    whether this template can be reverted to the corresponding system default
    """

    can_delete: typing.Optional[bool] = pydantic.Field(default=None)
    """
    whether this template can be deleted
    """

    subject: typing.Optional[str] = pydantic.Field(default=None)
    """
    email subject
    """

    markup: typing.Optional[str] = pydantic.Field(default=None)
    """
    the editor markup used to generate the body of the template
    """

    body: typing.Optional[str] = pydantic.Field(default=None)
    """
    the template body before variable interpolation
    """

    available_variables: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    list of variables that are available for use in the template body
    """

    required_variables: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    list of variables that must be contained in the template body
    """

    from_email_name: typing.Optional[str] = None
    delivered_by_clerk: typing.Optional[bool] = None
    updated_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unix timestamp of last update.
    """

    created_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unix timestamp of creation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
