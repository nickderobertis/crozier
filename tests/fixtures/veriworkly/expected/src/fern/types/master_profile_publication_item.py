

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MasterProfilePublicationItem(UniversalBaseModel):
    id: typing.Optional[str] = None
    title: typing.Optional[str] = None
    publisher: typing.Optional[str] = None
    date: typing.Optional[str] = pydantic.Field(default=None)
    """
    YYYY-MM
    """

    website: typing.Optional[str] = None
    description: typing.Optional[str] = None
    show_link: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="showLink"), pydantic.Field(alias="showLink")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
