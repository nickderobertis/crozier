

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MigrationCutoverGatesCounts(UniversalBaseModel):
    accepted_removal: typing_extensions.Annotated[
        int, FieldMetadata(alias="acceptedRemoval"), pydantic.Field(alias="acceptedRemoval")
    ]
    backend_owned: typing_extensions.Annotated[
        int, FieldMetadata(alias="backendOwned"), pydantic.Field(alias="backendOwned")
    ]
    backend_route_artifacts: typing_extensions.Annotated[
        int, FieldMetadata(alias="backendRouteArtifacts"), pydantic.Field(alias="backendRouteArtifacts")
    ]
    frontend_owned: typing_extensions.Annotated[
        int, FieldMetadata(alias="frontendOwned"), pydantic.Field(alias="frontendOwned")
    ]
    legacy_next: typing_extensions.Annotated[int, FieldMetadata(alias="legacyNext"), pydantic.Field(alias="legacyNext")]
    migrated: int
    total: int
    unknown_status: typing_extensions.Annotated[
        int, FieldMetadata(alias="unknownStatus"), pydantic.Field(alias="unknownStatus")
    ]
    unmapped: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
