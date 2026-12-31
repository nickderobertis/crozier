

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .app import App
from .scrape_result_errors_item import ScrapeResultErrorsItem


class ScrapeResult(UniversalBaseModel):
    scraped: typing.List[App]
    errors: typing.List[ScrapeResultErrorsItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
