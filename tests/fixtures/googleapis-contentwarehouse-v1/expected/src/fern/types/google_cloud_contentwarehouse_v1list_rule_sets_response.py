

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1rule_set import GoogleCloudContentwarehouseV1RuleSet


class GoogleCloudContentwarehouseV1ListRuleSetsResponse(UniversalBaseModel):
    """
    Response message for RuleSetService.ListRuleSets.
    """

    next_page_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextPageToken"),
        pydantic.Field(
            alias="nextPageToken",
            description="A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages.",
        ),
    ] = None
    """
    A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages.
    """

    rule_sets: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudContentwarehouseV1RuleSet]],
        FieldMetadata(alias="ruleSets"),
        pydantic.Field(alias="ruleSets", description="The rule sets from the specified parent."),
    ] = None
    """
    The rule sets from the specified parent.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
