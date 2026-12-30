

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantGroundingRankerEndpointGroundingProviderFeatures(UniversalBaseModel):
    """
    Features to be extracted from Endpoint GP for ranking in HGR. Next ID: 2
    """

    is_user_confirmed: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isUserConfirmed"),
        pydantic.Field(
            alias="isUserConfirmed",
            description="Proxy signal which tells whether the user provided a confirmation to a prompt or not. See http://shortn/_XnZAJBIiwG for more details.",
        ),
    ] = None
    """
    Proxy signal which tells whether the user provided a confirmation to a prompt or not. See http://shortn/_XnZAJBIiwG for more details.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
