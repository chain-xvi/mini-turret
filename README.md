# Mini Turret

A desktop ultrasonic tracker made from two servos, two sensor boards and a scrap frame. Point a red paper sight at a slowly moving cardboard box. The onboard RGB LED marks a stable pair of returns. The laser and driver stay disconnected.

[Build guide](BUILD.md) · [Wiring](WIRING.md) · [Parts](BOM.md) · [Project site](https://mini-turret.chain-48a.workers.dev/)

<img src="cad/turret.png" width="620" alt="Concept render of the wooden two-axis platform with angled sonar modules">

## Standing budget

Every hardware and robotics project has a **€20.00 max total**, including 21% NL VAT and excluding shipping. Buy low-level DIY parts from TinyTronics, Bits & Parts or HobbyElectronica. Use scrap cardboard or wood, tape and zip ties. No 3D printing required. Count all newly purchased supplies, including full packs.

The supplied basket costs €19.90. The passive build uses €18.00 of it and assumes a charger, wire, connectors and scrap materials on hand. Stock and prices are a supplied snapshot. Verify before purchase.

## What it can measure

GPIO3 and GPIO7 send alternating pings every 65 ms. A shared trigger would fire both modules. After calibration, the controller compares each channel with its own background. It turns towards the closer side and probes tilt for a shorter return. A pair arrives about 7.7 times per second. Three consecutive foreground pairs within 4 cm of each other indicate lock.

Two ranges cannot resolve elevation uniquely or identify an object. Tilt is experimental. A flat wall, an angled surface or two separate objects can mislead it. The fixed background works best with a clear sweep and a broad backdrop. Hardware performance is unverified.

## Reproduce

Use Python 3.10+, a C++11 compiler, Node 20+ and PlatformIO Core 6.

```sh
sh tools/check.sh
pio run
```

Both the site and firmware builds run [the budget guard](site/budget.py). Test the controller on a host without hardware using the check script. To regenerate the illustration with Blender 4.3 and ImageMagick, run these from the root.

```sh
blender -b -P cad/render.py
convert cad/turret.png -resize 860 -quality 84 site/turret.webp
python3 site/build.py
```

The generated Worker includes the image and serves only documentation. The ESP32 hosts the separate control panel on its own access point.
