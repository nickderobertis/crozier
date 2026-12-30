

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .richsnippets_data_object_attribute import RichsnippetsDataObjectAttribute
from .richsnippets_data_object_source import RichsnippetsDataObjectSource


class RichsnippetsDataObject(UniversalBaseModel):
    """
    Next ID: 11
    """

    access_key: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="AccessKey"), pydantic.Field(alias="AccessKey")
    ] = None
    attribute: typing.Optional[typing.List[RichsnippetsDataObjectAttribute]] = None
    source: typing.Optional[RichsnippetsDataObjectSource] = None
    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The object type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
