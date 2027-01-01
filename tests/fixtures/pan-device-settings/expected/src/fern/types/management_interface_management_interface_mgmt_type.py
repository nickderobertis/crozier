

import typing

from .management_interface_management_interface_mgmt_type_dhcp_client import (
    ManagementInterfaceManagementInterfaceMgmtTypeDhcpClient,
)
from .management_interface_management_interface_mgmt_type_static import (
    ManagementInterfaceManagementInterfaceMgmtTypeStatic,
)

ManagementInterfaceManagementInterfaceMgmtType = typing.Union[
    ManagementInterfaceManagementInterfaceMgmtTypeStatic, ManagementInterfaceManagementInterfaceMgmtTypeDhcpClient
]
