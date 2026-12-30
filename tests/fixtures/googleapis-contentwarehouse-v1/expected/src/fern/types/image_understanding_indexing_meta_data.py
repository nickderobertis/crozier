

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ImageUnderstandingIndexingMetaData(UniversalBaseModel):
    """
    Meta data useful to annotation Label and Feature with extra information.
    """

    float_value: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="floatValue"), pydantic.Field(alias="floatValue")
    ] = None
    name: typing.Optional[str] = None
    string_value: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="stringValue"), pydantic.Field(alias="stringValue")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
