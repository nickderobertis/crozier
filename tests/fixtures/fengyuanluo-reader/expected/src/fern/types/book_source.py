

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .book_source_rule_review import BookSourceRuleReview
from .book_source_summary import BookSourceSummary
from .rule_object import RuleObject


class BookSource(BookSourceSummary):
    book_url_pattern: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="bookUrlPattern"), pydantic.Field(alias="bookUrlPattern")
    ] = None
    js_lib: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="jsLib"), pydantic.Field(alias="jsLib")
    ] = None
    enabled_cookie_jar: typing_extensions.Annotated[
        bool, FieldMetadata(alias="enabledCookieJar"), pydantic.Field(alias="enabledCookieJar")
    ]
    event_listener: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="eventListener"), pydantic.Field(alias="eventListener")
    ] = None
    custom_button: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="customButton"), pydantic.Field(alias="customButton")
    ] = None
    concurrent_rate: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="concurrentRate"), pydantic.Field(alias="concurrentRate")
    ] = None
    header: typing.Optional[str] = None
    login_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="loginUrl"), pydantic.Field(alias="loginUrl")
    ] = None
    login_ui: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="loginUi"), pydantic.Field(alias="loginUi")
    ] = None
    login_check_js: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="loginCheckJs"), pydantic.Field(alias="loginCheckJs")
    ] = None
    cover_decode_js: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="coverDecodeJs"), pydantic.Field(alias="coverDecodeJs")
    ] = None
    book_source_comment: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="bookSourceComment"), pydantic.Field(alias="bookSourceComment")
    ] = None
    variable_comment: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="variableComment"), pydantic.Field(alias="variableComment")
    ] = None
    last_update_time: typing_extensions.Annotated[
        int, FieldMetadata(alias="lastUpdateTime"), pydantic.Field(alias="lastUpdateTime")
    ]
    explore_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="exploreUrl"), pydantic.Field(alias="exploreUrl")
    ] = None
    explore_screen: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="exploreScreen"), pydantic.Field(alias="exploreScreen")
    ] = None
    rule_explore: typing_extensions.Annotated[
        typing.Optional[RuleObject], FieldMetadata(alias="ruleExplore"), pydantic.Field(alias="ruleExplore")
    ] = None
    search_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="searchUrl"), pydantic.Field(alias="searchUrl")
    ] = None
    rule_search: typing_extensions.Annotated[
        typing.Optional[RuleObject], FieldMetadata(alias="ruleSearch"), pydantic.Field(alias="ruleSearch")
    ] = None
    rule_book_info: typing_extensions.Annotated[
        typing.Optional[RuleObject], FieldMetadata(alias="ruleBookInfo"), pydantic.Field(alias="ruleBookInfo")
    ] = None
    rule_toc: typing_extensions.Annotated[
        typing.Optional[RuleObject], FieldMetadata(alias="ruleToc"), pydantic.Field(alias="ruleToc")
    ] = None
    rule_content: typing_extensions.Annotated[
        typing.Optional[RuleObject], FieldMetadata(alias="ruleContent"), pydantic.Field(alias="ruleContent")
    ] = None
    rule_review: typing_extensions.Annotated[
        typing.Optional[BookSourceRuleReview], FieldMetadata(alias="ruleReview"), pydantic.Field(alias="ruleReview")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
