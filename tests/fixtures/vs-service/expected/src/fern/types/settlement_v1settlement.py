

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .settlement_v1attachment import SettlementV1Attachment
from .settlement_v1member import SettlementV1Member
from .settlement_v1role import SettlementV1Role
from .settlement_v1settlement_created_at import SettlementV1SettlementCreatedAt
from .settlement_v1settlement_imperial_favor import SettlementV1SettlementImperialFavor
from .settlement_v1settlement_type import SettlementV1SettlementType
from .settlement_v1settlement_updated_at import SettlementV1SettlementUpdatedAt
from .settlement_v1tag_reference import SettlementV1TagReference
from .settlement_v1vector2 import SettlementV1Vector2


class SettlementV1Settlement(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    type: typing.Optional[SettlementV1SettlementType] = None
    description: typing.Optional[str] = None
    diplomacy: typing.Optional[str] = None
    leader: typing.Optional[SettlementV1Member] = pydantic.Field(default=None)
    """
    Deprecated: use members with the "owner" role instead. Populated with the first owner for compatibility.
    """

    members: typing.Optional[typing.List[SettlementV1Member]] = None
    attachments: typing.Optional[typing.List[SettlementV1Attachment]] = None
    coordinates: typing.Optional[SettlementV1Vector2] = None
    created_at: typing.Optional[SettlementV1SettlementCreatedAt] = None
    updated_at: typing.Optional[SettlementV1SettlementUpdatedAt] = None
    imperial_favor: typing.Optional[SettlementV1SettlementImperialFavor] = None
    tags: typing.Optional[typing.List[SettlementV1TagReference]] = pydantic.Field(default=None)
    """
    (OPTIONAL) 
    """

    roles: typing.Optional[typing.List[SettlementV1Role]] = pydantic.Field(default=None)
    """
    (OPTIONAL) Custom roles defined for this settlement. Empty when roles are disabled.
    """

    roles_enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether custom roles are enabled by moderation.
    """

    contact_info: typing.Optional[str] = pydantic.Field(default=None)
    """
    (OPTIONAL) Public contact information for the settlement (free text).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
