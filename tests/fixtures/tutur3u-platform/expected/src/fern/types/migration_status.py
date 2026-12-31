

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .contact_data_layer_status import ContactDataLayerStatus
from .migration_status_backend import MigrationStatusBackend
from .migration_status_frontend_targets_item import MigrationStatusFrontendTargetsItem
from .migration_status_route_ownership import MigrationStatusRouteOwnership


class MigrationStatus(UniversalBaseModel):
    backend: MigrationStatusBackend
    contact_data: typing_extensions.Annotated[
        ContactDataLayerStatus, FieldMetadata(alias="contactData"), pydantic.Field(alias="contactData")
    ]
    environment: str
    frontend_targets: typing_extensions.Annotated[
        typing.List[MigrationStatusFrontendTargetsItem],
        FieldMetadata(alias="frontendTargets"),
        pydantic.Field(alias="frontendTargets"),
    ]
    ok: bool
    route_ownership: typing_extensions.Annotated[
        MigrationStatusRouteOwnership, FieldMetadata(alias="routeOwnership"), pydantic.Field(alias="routeOwnership")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
