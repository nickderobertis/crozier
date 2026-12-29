

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_delegated_group_id import SocialGraphApiProtoDelegatedGroupId


class AppsPeopleOzExternalMergedpeopleapiDelegatedGroupInfo(UniversalBaseModel):
    """
    Information related to delegated group that this contact belongs to.
    """

    delegated_group_id: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoDelegatedGroupId],
        FieldMetadata(alias="delegatedGroupId"),
        pydantic.Field(
            alias="delegatedGroupId", description="Required. The additional id specifically for a delegated group."
        ),
    ] = None
    """
    Required. The additional id specifically for a delegated group.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
