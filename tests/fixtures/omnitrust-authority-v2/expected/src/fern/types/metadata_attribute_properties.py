

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .protection_level import ProtectionLevel


class MetadataAttributeProperties(UniversalBaseModel):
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

    global_: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="global"),
        pydantic.Field(alias="global", description="Boolean determining if the Metadata is a global metadata."),
    ] = None
    """
    Boolean determining if the Metadata is a global metadata.
    """

    overwrite: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Boolean determining if the new metadata content should overwrite (replace) existing content instead of appending.
    """

    protection_level: typing_extensions.Annotated[
        typing.Optional[ProtectionLevel],
        FieldMetadata(alias="protectionLevel"),
        pydantic.Field(alias="protectionLevel", description="Protection level of the attribute content"),
    ] = None
    """
    Protection level of the attribute content
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
