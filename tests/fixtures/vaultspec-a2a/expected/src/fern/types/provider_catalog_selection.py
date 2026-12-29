

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ProviderCatalogSelection(UniversalBaseModel):
    """
    One explicit schema-v1 reference to a served provider catalog entry.
    """

    schema_version: int
    provider_id: str
    execution_mode: str
    catalog_revision: str
    entry_id: str
    controls: typing.Optional[typing.Dict[str, str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
