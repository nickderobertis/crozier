

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.vehicle_electric_motor import VehicleElectricMotor
from ..types.vehicle_electric_motor_list import VehicleElectricMotorList
from .raw_client import AsyncRawVehicleElectricMotorClient, RawVehicleElectricMotorClient


OMIT = typing.cast(typing.Any, ...)


class VehicleElectricMotorClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawVehicleElectricMotorClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawVehicleElectricMotorClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawVehicleElectricMotorClient
        """
        return self._raw_client

    def get_vehicle_electric_motor_list(
        self, target: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VehicleElectricMotorList:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VehicleElectricMotorList
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.vehicle_electric_motor.get_vehicle_electric_motor_list(
            target="target",
            id="id",
        )
        """
        _response = self._raw_client.get_vehicle_electric_motor_list(target, id, request_options=request_options)
        return _response.data

    def get_vehicle_electric_motor(
        self, target: str, id: str, motor_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VehicleElectricMotor:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        motor_name : str
            key {motor-name}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VehicleElectricMotor
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.vehicle_electric_motor.get_vehicle_electric_motor(
            target="target",
            id="id",
            motor_name="motor-name",
        )
        """
        _response = self._raw_client.get_vehicle_electric_motor(target, id, motor_name, request_options=request_options)
        return _response.data

    def post_vehicle_electric_motor(
        self,
        target: str,
        id: str,
        motor_name_: str,
        *,
        motor_name: str,
        motor_power: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        motor_name_ : str
            key {motor-name}

        motor_name : str
            The name of the motor. Examples are 'main-motor' or 'front' etc.

        motor_power : typing.Optional[int]
            motor power

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.vehicle_electric_motor.post_vehicle_electric_motor(
            target="target",
            id="id",
            motor_name_="motor-name",
            motor_name="motor-name",
        )
        """
        _response = self._raw_client.post_vehicle_electric_motor(
            target, id, motor_name_, motor_name=motor_name, motor_power=motor_power, request_options=request_options
        )
        return _response.data

    def delete_vehicle_electric_motor(
        self, target: str, id: str, motor_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        motor_name : str
            key {motor-name}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.vehicle_electric_motor.delete_vehicle_electric_motor(
            target="target",
            id="id",
            motor_name="motor-name",
        )
        """
        _response = self._raw_client.delete_vehicle_electric_motor(
            target, id, motor_name, request_options=request_options
        )
        return _response.data


class AsyncVehicleElectricMotorClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawVehicleElectricMotorClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawVehicleElectricMotorClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawVehicleElectricMotorClient
        """
        return self._raw_client

    async def get_vehicle_electric_motor_list(
        self, target: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VehicleElectricMotorList:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VehicleElectricMotorList
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.vehicle_electric_motor.get_vehicle_electric_motor_list(
                target="target",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_vehicle_electric_motor_list(target, id, request_options=request_options)
        return _response.data

    async def get_vehicle_electric_motor(
        self, target: str, id: str, motor_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VehicleElectricMotor:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        motor_name : str
            key {motor-name}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VehicleElectricMotor
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.vehicle_electric_motor.get_vehicle_electric_motor(
                target="target",
                id="id",
                motor_name="motor-name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_vehicle_electric_motor(
            target, id, motor_name, request_options=request_options
        )
        return _response.data

    async def post_vehicle_electric_motor(
        self,
        target: str,
        id: str,
        motor_name_: str,
        *,
        motor_name: str,
        motor_power: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        motor_name_ : str
            key {motor-name}

        motor_name : str
            The name of the motor. Examples are 'main-motor' or 'front' etc.

        motor_power : typing.Optional[int]
            motor power

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.vehicle_electric_motor.post_vehicle_electric_motor(
                target="target",
                id="id",
                motor_name_="motor-name",
                motor_name="motor-name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_vehicle_electric_motor(
            target, id, motor_name_, motor_name=motor_name, motor_power=motor_power, request_options=request_options
        )
        return _response.data

    async def delete_vehicle_electric_motor(
        self, target: str, id: str, motor_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        motor_name : str
            key {motor-name}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.vehicle_electric_motor.delete_vehicle_electric_motor(
                target="target",
                id="id",
                motor_name="motor-name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_vehicle_electric_motor(
            target, id, motor_name, request_options=request_options
        )
        return _response.data
