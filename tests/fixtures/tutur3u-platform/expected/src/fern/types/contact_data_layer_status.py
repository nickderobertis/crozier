

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .contact_data_layer_status_missing_item import ContactDataLayerStatusMissingItem


class ContactDataLayerStatus(UniversalBaseModel):
    configured: bool = pydantic.Field()
    """
    True only when the Rust backend has a valid Supabase URL and service-role credential configured for the contact data adapter.
    """

    missing: typing.List[ContactDataLayerStatusMissingItem] = pydantic.Field()
    """
    Logical settings still required before the Rust contact data adapter can own profile hydration and inquiry persistence.
    """

    supabase_origin: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="supabaseOrigin"), pydantic.Field(alias="supabaseOrigin")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
