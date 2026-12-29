

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AeServiceInitiationSponsoredTppInformation(UniversalBaseModel):
    """
    The Sponsored TPP is:
    * A TPP that itself has no direct Open Banking API integrations.
    * A TPP that is using the integration of another TPP that does have direct Open Banking API integrations.
    """

    name: typing_extensions.Annotated[
        str, FieldMetadata(alias="Name"), pydantic.Field(alias="Name", description="The Sponsored TPP Name")
    ]
    """
    The Sponsored TPP Name
    """

    identification: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="Identification"),
        pydantic.Field(alias="Identification", description="The Sponsored TPP Identification"),
    ]
    """
    The Sponsored TPP Identification
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
