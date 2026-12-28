

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .attribute_callback import AttributeCallback
from .attribute_version import AttributeVersion


class GroupAttributeV3(UniversalBaseModel):
    """
    Group attribute and its content represents dynamic list of additional attributes retrieved by callback. Its content can not be edited and is not send in requests to store.
    """

    schema_version: typing_extensions.Annotated[
        AttributeVersion,
        FieldMetadata(alias="schemaVersion"),
        pydantic.Field(alias="schemaVersion", description="Version of the Attribute"),
    ]
    """
    Version of the Attribute
    """

    uuid_: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="uuid"),
        pydantic.Field(alias="uuid", description="UUID of the Attribute for unique identification"),
    ]
    """
    UUID of the Attribute for unique identification
    """

    name: str = pydantic.Field()
    """
    Name of the Attribute that is used for identification
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional description of the Attribute, should contain helper text on what is expected
    """

    content: typing.Optional[typing.List["BaseAttributeDto"]] = pydantic.Field(default=None)
    """
    List of all different types of attributes
    """

    version: typing.Optional[int] = None
    attribute_callback: typing_extensions.Annotated[
        typing.Optional[AttributeCallback],
        FieldMetadata(alias="attributeCallback"),
        pydantic.Field(
            alias="attributeCallback",
            description="Optional definition of callback for getting the content of the Attribute based on the action",
        ),
    ] = None
    """
    Optional definition of callback for getting the content of the Attribute based on the action
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .base_attribute_dto import BaseAttributeDto
from .base_attribute_dto_v3 import BaseAttributeDtoV3

update_forward_refs(GroupAttributeV3, BaseAttributeDto=BaseAttributeDto, BaseAttributeDtoV3=BaseAttributeDtoV3)
