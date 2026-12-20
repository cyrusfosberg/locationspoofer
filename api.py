#!/usr/bin/env python3
import asyncio

from pymobiledevice3.remote.rsd_tunnel import PreferredRsdTunnel
from pymobiledevice3.services.dvt.instruments.dvt_provider import DvtProvider
from pymobiledevice3.services.dvt.instruments.location_simulation import LocationSimulation 


async def main():
    async with PreferredRsdTunnel(serial=None) as rsd:
        async with DvtProvider(rsd) as dvt:
            location_simulator = LocationSimulation(dvt)
            await location_simulator.set(-33.41356614076812, 151.46136333497572)
            await asyncio.sleep(60)


asyncio.run(main())
