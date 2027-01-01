

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .external_id_overrides import ExternalIdOverrides
from .metadata_overrides import MetadataOverrides
from .release_name_overrides import ReleaseNameOverrides


class ReleaseCorrectionValues(UniversalBaseModel):
    identity: typing_extensions.Annotated[
        ExternalIdOverrides, FieldMetadata(alias="Identity"), pydantic.Field(alias="Identity")
    ]
    metadata: typing_extensions.Annotated[
        MetadataOverrides, FieldMetadata(alias="Metadata"), pydantic.Field(alias="Metadata")
    ]
    release_name: typing_extensions.Annotated[
        ReleaseNameOverrides, FieldMetadata(alias="ReleaseName"), pydantic.Field(alias="ReleaseName")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
