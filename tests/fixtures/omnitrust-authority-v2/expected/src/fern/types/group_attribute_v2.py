

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .attribute_callback import AttributeCallback


class GroupAttributeV2(UniversalBaseModel):
    """
    Group attribute and its content represents dynamic list of additional attributes retrieved by callback. Its content can not be edited and is not send in requests to store.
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

    version: int = pydantic.Field()
    """
    Version of the attribute
    """

    content: typing.Optional[typing.List["BaseAttributeDtoV2"]] = pydantic.Field(default=None)
    """
    List of all different types of attributes
    """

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


from .base_attribute_dto_v2 import BaseAttributeDtoV2

update_forward_refs(GroupAttributeV2, BaseAttributeDtoV2=BaseAttributeDtoV2)
