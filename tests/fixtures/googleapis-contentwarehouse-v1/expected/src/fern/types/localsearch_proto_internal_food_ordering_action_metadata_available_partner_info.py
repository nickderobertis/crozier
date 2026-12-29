

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LocalsearchProtoInternalFoodOrderingActionMetadataAvailablePartnerInfo(UniversalBaseModel):
    """
    Includes all partners that are either open now or supporting order ahead.
    """

    available_partner_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="availablePartnerId"),
        pydantic.Field(alias="availablePartnerId", description="Available partner's id."),
    ] = None
    """
    Available partner's id.
    """

    log_only: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="logOnly"),
        pydantic.Field(alias="logOnly", description="Indicates whether the partner is log only."),
    ] = None
    """
    Indicates whether the partner is log only.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
