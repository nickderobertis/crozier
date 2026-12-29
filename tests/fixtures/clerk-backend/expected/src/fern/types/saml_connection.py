

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .saml_connection_attribute_mapping import SamlConnectionAttributeMapping
from .saml_connection_object import SamlConnectionObject


class SamlConnection(UniversalBaseModel):
    object: SamlConnectionObject
    id: str
    name: str
    domain: str
    idp_entity_id: typing.Optional[str] = None
    idp_sso_url: typing.Optional[str] = None
    idp_certificate: typing.Optional[str] = None
    idp_metadata_url: typing.Optional[str] = None
    idp_metadata: typing.Optional[str] = None
    acs_url: str
    sp_entity_id: str
    sp_metadata_url: str
    attribute_mapping: typing.Optional[SamlConnectionAttributeMapping] = None
    active: bool
    provider: str
    user_count: int
    sync_user_attributes: bool
    allow_subdomains: typing.Optional[bool] = None
    allow_idp_initiated: typing.Optional[bool] = None
    created_at: int = pydantic.Field()
    """
    Unix timestamp of creation.
    """

    updated_at: int = pydantic.Field()
    """
    Unix timestamp of last update.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
