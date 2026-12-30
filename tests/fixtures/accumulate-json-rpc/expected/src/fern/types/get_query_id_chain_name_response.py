

import typing

from .chain_record import ChainRecord
from .get_query_id_chain_name_response_one import GetQueryIdChainNameResponseOne

GetQueryIdChainNameResponse = typing.Union[ChainRecord, GetQueryIdChainNameResponseOne]
