

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataPhotosCompareDataDiffData(UniversalBaseModel):
    blue_diff: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="blueDiff"), pydantic.Field(alias="blueDiff")
    ] = None
    green_diff: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="greenDiff"), pydantic.Field(alias="greenDiff")
    ] = None
    red_diff: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="redDiff"), pydantic.Field(alias="redDiff")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
