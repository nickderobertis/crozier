

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .additional_subscription_info_solace_deployed_environments_item_solace_topics_object import (
    AdditionalSubscriptionInfoSolaceDeployedEnvironmentsItemSolaceTopicsObject,
)
from .additional_subscription_info_solace_deployed_environments_item_solace_ur_ls_item import (
    AdditionalSubscriptionInfoSolaceDeployedEnvironmentsItemSolaceUrLsItem,
)


class AdditionalSubscriptionInfoSolaceDeployedEnvironmentsItem(UniversalBaseModel):
    environment_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="environmentName"), pydantic.Field(alias="environmentName")
    ] = None
    environment_display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="environmentDisplayName"),
        pydantic.Field(alias="environmentDisplayName"),
    ] = None
    organization_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="organizationName"), pydantic.Field(alias="organizationName")
    ] = None
    solace_ur_ls: typing_extensions.Annotated[
        typing.Optional[typing.List[AdditionalSubscriptionInfoSolaceDeployedEnvironmentsItemSolaceUrLsItem]],
        FieldMetadata(alias="solaceURLs"),
        pydantic.Field(alias="solaceURLs"),
    ] = None
    solace_topics_object: typing_extensions.Annotated[
        typing.Optional[AdditionalSubscriptionInfoSolaceDeployedEnvironmentsItemSolaceTopicsObject],
        FieldMetadata(alias="SolaceTopicsObject"),
        pydantic.Field(alias="SolaceTopicsObject"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
