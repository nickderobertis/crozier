

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VendingConsumerProtoTrustedGenomePolicyTargetRegion(UniversalBaseModel):
    localized_region: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="localizedRegion"),
        pydantic.Field(
            alias="localizedRegion",
            description="Localized name for targeted regions. e.g. San Francisco Bay Area Required.",
        ),
    ] = None
    """
    Localized name for targeted regions. e.g. San Francisco Bay Area Required.
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Associated KG entity mid for region. e.g. /m/06pvr
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
