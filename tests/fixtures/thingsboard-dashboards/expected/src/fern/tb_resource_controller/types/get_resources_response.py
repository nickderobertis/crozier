

import typing

from ...types.page_data_tb_resource_info import PageDataTbResourceInfo
from ...types.tb_resource_info import TbResourceInfo

GetResourcesResponse = typing.Union[typing.List[TbResourceInfo], PageDataTbResourceInfo]
