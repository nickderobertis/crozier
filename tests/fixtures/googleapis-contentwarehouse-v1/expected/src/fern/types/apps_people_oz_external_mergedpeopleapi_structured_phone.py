

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_structured_phone_phone_number import (
    AppsPeopleOzExternalMergedpeopleapiStructuredPhonePhoneNumber,
)
from .apps_people_oz_external_mergedpeopleapi_structured_phone_short_code import (
    AppsPeopleOzExternalMergedpeopleapiStructuredPhoneShortCode,
)


class AppsPeopleOzExternalMergedpeopleapiStructuredPhone(UniversalBaseModel):
    """
    This message mirrors the ContactPhoneNumber message in ccc/grand_central/common/types.proto. For various reasons, we cannot take on a direct dependency. See other proto file for most recent documentation.
    """

    formatted_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="formattedType"),
        pydantic.Field(
            alias="formattedType",
            description="The phone formatted type. See docs from mirrored proto: http://google3/ccc/grand_central/common/types.proto?l=128&rcl=241000760",
        ),
    ] = None
    """
    The phone formatted type. See docs from mirrored proto: http://google3/ccc/grand_central/common/types.proto?l=128&rcl=241000760
    """

    phone_number: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiStructuredPhonePhoneNumber],
        FieldMetadata(alias="phoneNumber"),
        pydantic.Field(alias="phoneNumber"),
    ] = None
    short_code: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiStructuredPhoneShortCode],
        FieldMetadata(alias="shortCode"),
        pydantic.Field(alias="shortCode"),
    ] = None
    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type of phone. See docs from mirrored proto: http://google3/ccc/grand_central/common/types.proto?l=125&rcl=241000760
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
