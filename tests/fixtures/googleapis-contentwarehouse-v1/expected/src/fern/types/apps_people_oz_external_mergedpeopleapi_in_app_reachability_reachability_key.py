

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_in_app_reachability_reachability_key_key_type import (
    AppsPeopleOzExternalMergedpeopleapiInAppReachabilityReachabilityKeyKeyType,
)


class AppsPeopleOzExternalMergedpeopleapiInAppReachabilityReachabilityKey(UniversalBaseModel):
    """
    Information pertaining to how this reachable state was established.
    """

    key_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiInAppReachabilityReachabilityKeyKeyType],
        FieldMetadata(alias="keyType"),
        pydantic.Field(alias="keyType"),
    ] = None
    key_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="keyValue"),
        pydantic.Field(
            alias="keyValue",
            description="The value of the key by which the user said they may be reachable. E.g., the phone number.",
        ),
    ] = None
    """
    The value of the key by which the user said they may be reachable. E.g., the phone number.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
