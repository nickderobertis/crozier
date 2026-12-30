

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TrawlerPolicyData(UniversalBaseModel):
    """
    Trawler can add a policy label to a FetchReply. The two main cases are: - "spam" label added for specific spammer IPs listed in trawler_site_info, which most crawls auto-reject. - "roboted:useragent" (e.g. "roboted:googlebot") if InfoOnlyUserAgents field is set in FetchParams
    """

    extra_data: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ExtraData"),
        pydantic.Field(alias="ExtraData", description="in roboted case, the RobotsInfo"),
    ] = None
    """
    in roboted case, the RobotsInfo
    """

    label: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Label"),
        pydantic.Field(alias="Label", description='"spam" or "roboted:googlebot"'),
    ] = None
    """
    "spam" or "roboted:googlebot"
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
