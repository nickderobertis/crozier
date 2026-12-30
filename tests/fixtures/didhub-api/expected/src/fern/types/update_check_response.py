

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class UpdateCheckResponse(UniversalBaseModel):
    current_version: typing_extensions.Annotated[
        str, FieldMetadata(alias="currentVersion"), pydantic.Field(alias="currentVersion")
    ]
    latest_version: typing_extensions.Annotated[
        str, FieldMetadata(alias="latestVersion"), pydantic.Field(alias="latestVersion")
    ]
    update_available: typing_extensions.Annotated[
        bool, FieldMetadata(alias="updateAvailable"), pydantic.Field(alias="updateAvailable")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
