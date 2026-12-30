

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .personalization_settings_api_proto_local_discovery_local_discovery_settings_metadata_ui_entry_point import (
    PersonalizationSettingsApiProtoLocalDiscoveryLocalDiscoverySettingsMetadataUiEntryPoint,
)
from .personalization_settings_api_proto_local_discovery_opa_recipes_context import (
    PersonalizationSettingsApiProtoLocalDiscoveryOpaRecipesContext,
)


class PersonalizationSettingsApiProtoLocalDiscoveryLocalDiscoverySettingsMetadata(UniversalBaseModel):
    """
    Metadata related to LocalDiscoverySettings,e.g., dietary_restriction, cuisine and ingredient.
    """

    opa_recipes_context: typing_extensions.Annotated[
        typing.Optional[PersonalizationSettingsApiProtoLocalDiscoveryOpaRecipesContext],
        FieldMetadata(alias="opaRecipesContext"),
        pydantic.Field(alias="opaRecipesContext", description="Contexts regarding the preferences from OPA_RECIPES."),
    ] = None
    """
    Contexts regarding the preferences from OPA_RECIPES.
    """

    ui_entry_point: typing_extensions.Annotated[
        typing.Optional[PersonalizationSettingsApiProtoLocalDiscoveryLocalDiscoverySettingsMetadataUiEntryPoint],
        FieldMetadata(alias="uiEntryPoint"),
        pydantic.Field(
            alias="uiEntryPoint", description="The UI entry point from which the entity preference was set."
        ),
    ] = None
    """
    The UI entry point from which the entity preference was set.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
