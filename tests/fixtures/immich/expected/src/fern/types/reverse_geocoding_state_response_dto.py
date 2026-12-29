

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ReverseGeocodingStateResponseDto(UniversalBaseModel):
    last_import_file_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastImportFileName"),
        pydantic.Field(alias="lastImportFileName", description="Last import file name"),
    ] = None
    """
    Last import file name
    """

    last_update: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastUpdate"),
        pydantic.Field(alias="lastUpdate", description="Last update timestamp"),
    ] = None
    """
    Last update timestamp
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
