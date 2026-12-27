

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .attribute_resource import AttributeResource
from .protection_level import ProtectionLevel


class DataAttributeProperties(UniversalBaseModel):
    label: str = pydantic.Field()
    """
    Friendly name of the the Attribute
    """

    visible: bool = pydantic.Field()
    """
    Boolean determining if the Attribute is visible and can be displayed, otherwise it should be hidden to the user.
    """

    group: typing.Optional[str] = pydantic.Field(default=None)
    """
    Group of the Attribute, used for the logical grouping of the Attribute
    """

    required: bool = pydantic.Field()
    """
    Boolean determining if the Attribute is required. If true, the Attribute must be provided.
    """

    read_only: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="readOnly"),
        pydantic.Field(
            alias="readOnly",
            description="Boolean determining if the Attribute is read only. If true, the Attribute content cannot be changed.",
        ),
    ]
    """
    Boolean determining if the Attribute is read only. If true, the Attribute content cannot be changed.
    """

    list_: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="list"),
        pydantic.Field(
            alias="list", description="Boolean determining if the Attribute contains list of values in the content"
        ),
    ]
    """
    Boolean determining if the Attribute contains list of values in the content
    """

    multi_select: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="multiSelect"),
        pydantic.Field(
            alias="multiSelect", description="Boolean determining if the Attribute can have multiple values"
        ),
    ]
    """
    Boolean determining if the Attribute can have multiple values
    """

    protection_level: typing_extensions.Annotated[
        typing.Optional[ProtectionLevel],
        FieldMetadata(alias="protectionLevel"),
        pydantic.Field(alias="protectionLevel", description="Protection level of the attribute content"),
    ] = None
    """
    Protection level of the attribute content
    """

    resource: typing.Optional[AttributeResource] = pydantic.Field(default=None)
    """
    Resource of the attribute, relevant if the attribute has Resource content type
    """

    extensible_list: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="extensibleList"),
        pydantic.Field(
            alias="extensibleList",
            description="Boolean determining if a list Attribute can have values other than predefined options",
        ),
    ]
    """
    Boolean determining if a list Attribute can have values other than predefined options
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
