

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityActionsAppInfoSourceDataMediaProviderSourceData(UniversalBaseModel):
    """
    The MEDIA_PROVIDER source can further specify information about the content served by the app.
    """

    provider_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="providerKey"),
        pydantic.Field(
            alias="providerKey",
            description="The unique provider key/enumeration string as used in KG. See also /base/mediaasset/provider/provider_enumerator.",
        ),
    ] = None
    """
    The unique provider key/enumeration string as used in KG. See also /base/mediaasset/provider/provider_enumerator.
    """

    provider_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="providerType"),
        pydantic.Field(
            alias="providerType",
            description="The type of content served by the App. See also chrome.dongle.pints.ProviderType.",
        ),
    ] = None
    """
    The type of content served by the App. See also chrome.dongle.pints.ProviderType.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
