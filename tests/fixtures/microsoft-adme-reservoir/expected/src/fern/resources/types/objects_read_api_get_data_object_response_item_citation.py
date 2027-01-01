

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class ObjectsReadApiGetDataObjectResponseItemCitation(UniversalBaseModel):
    creation: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Creation"),
        pydantic.Field(alias="Creation", description="Creation date of the object."),
    ] = None
    """
    Creation date of the object.
    """

    format: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Format"),
        pydantic.Field(alias="Format", description="Identify the software that produces the object."),
    ] = None
    """
    Identify the software that produces the object.
    """

    originator: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Originator"),
        pydantic.Field(alias="Originator", description="Creator of the object."),
    ] = None
    """
    Creator of the object.
    """

    title: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Title"),
        pydantic.Field(alias="Title", description="User friendly name of the object."),
    ] = None
    """
    User friendly name of the object.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
