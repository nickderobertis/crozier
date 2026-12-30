

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .social_graph_api_app_contact_data_mimetype import SocialGraphApiAppContactDataMimetype
from .social_graph_api_data_column import SocialGraphApiDataColumn


class SocialGraphApiAppContactData(UniversalBaseModel):
    """
    Contains a mimetype supported by a third-party app together with additional ids and other data that the apps use to complete the action for the given mimetype. For example, an app_specific_endpoint_id that corresponds to a WhatsApp Profile. Full Design: go/3p-contact-upload LINT.IfChange
    """

    data: typing.Optional[typing.List[SocialGraphApiDataColumn]] = pydantic.Field(default=None)
    """
    Set of column-name and value for the given mimetype. The semantic meaning of the column values is mime-type specific. For example they may contain app_specific_endpoint_ids for WhatsApp. This is uploaded from CP2 http://go/cp2-data1 through http://go/cp2-data14.
    """

    mimetype: typing.Optional[SocialGraphApiAppContactDataMimetype] = pydantic.Field(default=None)
    """
    The mimetype of the action defined by the third-party app.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
