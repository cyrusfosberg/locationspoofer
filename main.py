# ToDo:
# Implement a service loop with DiagnosticsService.action in order to properly handle cable disconnection errors.

#!/usr/bin/env python3
import asyncio
import failsafe

from pymobiledevice3.remote.rsd_tunnel import PreferredRsdTunnel
from pymobiledevice3.services.dvt.instruments.dvt_provider import DvtProvider
from pymobiledevice3.services.dvt.instruments.location_simulation import LocationSimulation
from pymobiledevice3.services.diagnostics import DiagnosticsService

async def main():
    try:
        async with PreferredRsdTunnel(serial=None) as rsd:
            async with DvtProvider(rsd) as dvt:
                async with LocationSimulation(dvt) as location_simulator:
                    await location_simulator.set(-33.41356614076812, 151.46136333497572)
                    await asyncio.Event().wait()
    except asyncio.exceptions.CancelledError:
        print("Cable Disconnected")
        failsafe.email()

asyncio.run(main())
