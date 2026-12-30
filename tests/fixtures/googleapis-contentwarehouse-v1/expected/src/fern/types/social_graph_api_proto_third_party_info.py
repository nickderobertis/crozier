

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SocialGraphApiProtoThirdPartyInfo(UniversalBaseModel):
    client_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clientName"),
        pydantic.Field(
            alias="clientName",
            description="Not to be used. We have since moved to a lookup string at read time approach as opposed to storing data at write time. b/146072927",
        ),
    ] = None
    """
    Not to be used. We have since moved to a lookup string at read time approach as opposed to storing data at write time. b/146072927
    """

    project_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="projectNumber"),
        pydantic.Field(
            alias="projectNumber",
            description="Project number of the third party application performing the delete to be looked up via ClientAuthConfig during display time for users to know the current name of an application which has deleted contact data.",
        ),
    ] = None
    """
    Project number of the third party application performing the delete to be looked up via ClientAuthConfig during display time for users to know the current name of an application which has deleted contact data.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
