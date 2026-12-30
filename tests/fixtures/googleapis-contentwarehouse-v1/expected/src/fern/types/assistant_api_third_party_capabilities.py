

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_third_party_capabilities_data_sharing_restrictions import (
    AssistantApiThirdPartyCapabilitiesDataSharingRestrictions,
)


class AssistantApiThirdPartyCapabilities(UniversalBaseModel):
    data_sharing_restrictions: typing_extensions.Annotated[
        typing.Optional[AssistantApiThirdPartyCapabilitiesDataSharingRestrictions],
        FieldMetadata(alias="dataSharingRestrictions"),
        pydantic.Field(
            alias="dataSharingRestrictions",
            description="Restrictions for the device to share any data with third party apps. See details in go/atv-dsc.",
        ),
    ] = None
    """
    Restrictions for the device to share any data with third party apps. See details in go/atv-dsc.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
