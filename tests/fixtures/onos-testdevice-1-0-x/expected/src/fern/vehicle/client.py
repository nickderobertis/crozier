

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.vehicle import Vehicle
from ..types.vehicle_battery import VehicleBattery
from ..types.vehicle_battery_material import VehicleBatteryMaterial
from ..types.vehicle_list import VehicleList
from ..types.vehicle_under_carriage import VehicleUnderCarriage
from .raw_client import AsyncRawVehicleClient, RawVehicleClient


OMIT = typing.cast(typing.Any, ...)


class VehicleClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawVehicleClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawVehicleClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawVehicleClient
        """
        return self._raw_client

    def get_vehicle_list(self, target: str, *, request_options: typing.Optional[RequestOptions] = None) -> VehicleList:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VehicleList
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.vehicle.get_vehicle_list(
            target="target",
        )
        """
        _response = self._raw_client.get_vehicle_list(target, request_options=request_options)
        return _response.data

    def get_vehicle(self, target: str, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Vehicle:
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
        Vehicle
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.vehicle.get_vehicle(
            target="target",
            id="id",
        )
        """
        _response = self._raw_client.get_vehicle(target, id, request_options=request_options)
        return _response.data

    def post_vehicle(
        self, target: str, id: str, *, request: Vehicle, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        request : Vehicle

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, VehiclePowerChoiceElectricCase

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.vehicle.post_vehicle(
            target="target",
            id="id",
            request=VehiclePowerChoiceElectricCase(),
        )
        """
        _response = self._raw_client.post_vehicle(target, id, request=request, request_options=request_options)
        return _response.data

    def delete_vehicle(self, target: str, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.vehicle.delete_vehicle(
            target="target",
            id="id",
        )
        """
        _response = self._raw_client.delete_vehicle(target, id, request_options=request_options)
        return _response.data

    def get_vehicle_battery(
        self, target: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VehicleBattery:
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
        VehicleBattery
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.vehicle.get_vehicle_battery(
            target="target",
            id="id",
        )
        """
        _response = self._raw_client.get_vehicle_battery(target, id, request_options=request_options)
        return _response.data

    def post_vehicle_battery(
        self,
        target: str,
        id: str,
        *,
        capacity: int,
        material: typing.Optional[VehicleBatteryMaterial] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        capacity : int
            the battery capacity

        material : typing.Optional[VehicleBatteryMaterial]
            Battery material - here we choose to use an enumeration instead
            of a choice with cases as the choice is very simple with no qualifiers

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
        client.vehicle.post_vehicle_battery(
            target="target",
            id="id",
            capacity=1,
        )
        """
        _response = self._raw_client.post_vehicle_battery(
            target, id, capacity=capacity, material=material, request_options=request_options
        )
        return _response.data

    def delete_vehicle_battery(
        self, target: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.vehicle.delete_vehicle_battery(
            target="target",
            id="id",
        )
        """
        _response = self._raw_client.delete_vehicle_battery(target, id, request_options=request_options)
        return _response.data

    def get_vehicle_under_carriage(
        self, target: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VehicleUnderCarriage:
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
        VehicleUnderCarriage
            GET OK 200

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.vehicle.get_vehicle_under_carriage(
            target="target",
            id="id",
        )
        """
        _response = self._raw_client.get_vehicle_under_carriage(target, id, request_options=request_options)
        return _response.data

    def post_vehicle_under_carriage(
        self,
        target: str,
        id: str,
        *,
        request: VehicleUnderCarriage,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        request : VehicleUnderCarriage

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, VehicleUnderCarriageTractionChoiceTracksCase

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.vehicle.post_vehicle_under_carriage(
            target="target",
            id="id",
            request=VehicleUnderCarriageTractionChoiceTracksCase(),
        )
        """
        _response = self._raw_client.post_vehicle_under_carriage(
            target, id, request=request, request_options=request_options
        )
        return _response.data

    def delete_vehicle_under_carriage(
        self, target: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.vehicle.delete_vehicle_under_carriage(
            target="target",
            id="id",
        )
        """
        _response = self._raw_client.delete_vehicle_under_carriage(target, id, request_options=request_options)
        return _response.data


class AsyncVehicleClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawVehicleClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawVehicleClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawVehicleClient
        """
        return self._raw_client

    async def get_vehicle_list(
        self, target: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VehicleList:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VehicleList
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.vehicle.get_vehicle_list(
                target="target",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_vehicle_list(target, request_options=request_options)
        return _response.data

    async def get_vehicle(
        self, target: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Vehicle:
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
        Vehicle
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.vehicle.get_vehicle(
                target="target",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_vehicle(target, id, request_options=request_options)
        return _response.data

    async def post_vehicle(
        self, target: str, id: str, *, request: Vehicle, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        request : Vehicle

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, VehiclePowerChoiceElectricCase

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.vehicle.post_vehicle(
                target="target",
                id="id",
                request=VehiclePowerChoiceElectricCase(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_vehicle(target, id, request=request, request_options=request_options)
        return _response.data

    async def delete_vehicle(
        self, target: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.vehicle.delete_vehicle(
                target="target",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_vehicle(target, id, request_options=request_options)
        return _response.data

    async def get_vehicle_battery(
        self, target: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VehicleBattery:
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
        VehicleBattery
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.vehicle.get_vehicle_battery(
                target="target",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_vehicle_battery(target, id, request_options=request_options)
        return _response.data

    async def post_vehicle_battery(
        self,
        target: str,
        id: str,
        *,
        capacity: int,
        material: typing.Optional[VehicleBatteryMaterial] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        capacity : int
            the battery capacity

        material : typing.Optional[VehicleBatteryMaterial]
            Battery material - here we choose to use an enumeration instead
            of a choice with cases as the choice is very simple with no qualifiers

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
            await client.vehicle.post_vehicle_battery(
                target="target",
                id="id",
                capacity=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_vehicle_battery(
            target, id, capacity=capacity, material=material, request_options=request_options
        )
        return _response.data

    async def delete_vehicle_battery(
        self, target: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.vehicle.delete_vehicle_battery(
                target="target",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_vehicle_battery(target, id, request_options=request_options)
        return _response.data

    async def get_vehicle_under_carriage(
        self, target: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VehicleUnderCarriage:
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
        VehicleUnderCarriage
            GET OK 200

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.vehicle.get_vehicle_under_carriage(
                target="target",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_vehicle_under_carriage(target, id, request_options=request_options)
        return _response.data

    async def post_vehicle_under_carriage(
        self,
        target: str,
        id: str,
        *,
        request: VehicleUnderCarriage,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        target : str
            target (target in onos-config)

        id : str
            key {id}

        request : VehicleUnderCarriage

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, VehicleUnderCarriageTractionChoiceTracksCase

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.vehicle.post_vehicle_under_carriage(
                target="target",
                id="id",
                request=VehicleUnderCarriageTractionChoiceTracksCase(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_vehicle_under_carriage(
            target, id, request=request, request_options=request_options
        )
        return _response.data

    async def delete_vehicle_under_carriage(
        self, target: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.vehicle.delete_vehicle_under_carriage(
                target="target",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_vehicle_under_carriage(target, id, request_options=request_options)
        return _response.data
