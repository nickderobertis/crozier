

from __future__ import annotations

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ...types.webhooks import Webhooks
from ...types.x_metadata import XMetadata


class UpdateWebhooksResponse(UniversalBaseModel):
    data: typing.Optional[typing.List[Webhooks]] = None
    meta: typing.Optional[XMetadata] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(UpdateWebhooksResponse)
