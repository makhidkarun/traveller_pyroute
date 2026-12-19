TODO list for PyRoute:

- Add debug option to fix planet-based trade codes in flight
- Add debug option to fix extensions in flight
- Fully ruff-check codebase, production and tests
- Someone other than @CyberiaResurrection uses delta debugging to minimise actually-fault-causing input
- ~~Add by-trade-zone delta debugging pass~~
- Fix / verify runsuite.txt examples with the correct flags / files. Update the Readme to reference this file
- @tjoneslo had done some work to improve / add options for the maps.  Land this
- Add an installer package / download rather than install from source
- Run the whole imperium multiple times with different settings (route_reuse,  trade vs trade-mp, borders, max-jump) to better describe what changing these settings does to the maps and why to select one or another value
- Run PyRoute over the whole official sector set and upload that to the wiki

"Speed up pathfinding" will probably be a perennial TODO list item - @CyberiaResurrection has taken a few swings at it, and bounced hard each time.
