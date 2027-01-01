

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .teams_app_distribution_method import TeamsAppDistributionMethod


class TeamsApp(UniversalBaseModel):
    distribution_method: typing_extensions.Annotated[
        typing.Optional[TeamsAppDistributionMethod],
        FieldMetadata(alias="distributionMethod"),
        pydantic.Field(alias="distributionMethod", description="The method of distribution for the app. Read-only"),
    ] = None
    """
    The method of distribution for the app. Read-only
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(
            alias="displayName",
            description="The name of the catalog app provided by the app developer in the Microsoft Teams zip app package",
        ),
    ] = None
    """
    The name of the catalog app provided by the app developer in the Microsoft Teams zip app package
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    external_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="externalId"),
        pydantic.Field(
            alias="externalId",
            description="The ID of the catalog provided by the app developer in the Microsoft Teams zip app package",
        ),
    ] = None
    """
    The ID of the catalog provided by the app developer in the Microsoft Teams zip app package
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier for an entity. Read-only
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
