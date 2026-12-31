

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .create_field_request_meta_width import CreateFieldRequestMetaWidth


class CreateFieldRequestMeta(UniversalBaseModel):
    """
    The meta info.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unique identifier for the field in the `directus_fields` collection.
    """

    collection: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique name of the collection this field is in.
    """

    field: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique name of the field. Field name is unique within the collection.
    """

    special: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Transformation flag for field
    """

    system_interface: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="system-interface"),
        pydantic.Field(
            alias="system-interface",
            description="What interface is used in the admin app to edit the value for this field.",
        ),
    ] = None
    """
    What interface is used in the admin app to edit the value for this field.
    """

    options: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Options for the interface that's used. This format is based on the individual interface.
    """

    display: typing.Optional[str] = pydantic.Field(default=None)
    """
    What display is used in the admin app to display the value for this field.
    """

    display_options: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Options for the display that's used. This format is based on the individual display.
    """

    locked: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If the field can be altered by the end user. Directus system fields have this value set to `true`.
    """

    readonly: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Prevents the user from editing the value in the field.
    """

    hidden: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If this field should be hidden.
    """

    sort: typing.Optional[int] = pydantic.Field(default=None)
    """
    Sort order of this field on the edit page of the admin app.
    """

    width: typing.Optional[CreateFieldRequestMetaWidth] = pydantic.Field(default=None)
    """
    Width of the field on the edit form.
    """

    group: typing.Optional[int] = pydantic.Field(default=None)
    """
    What field group this field is part of.
    """

    translation: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Key value pair of `<language>: <translation>` that allows the user to change the displayed name of the field in the admin app.
    """

    note: typing.Optional[str] = pydantic.Field(default=None)
    """
    A user provided note for the field. Will be rendered alongside the interface on the edit page.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
