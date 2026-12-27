# Wiring

Disconnect all supplies first. Check the exact board revision, connector orientation, voltage and polarity with a meter. Use a regulated 5 V 2 A charger. Never work on the mains side.

```text
USB-A pin 1 VBUS ──┬── pan red
                   ├── tilt red
                   ├── C3 5V
                   └── + 680 µF 25 V
USB-A pin 4 GND  ──┬── capacitor negative (stripe)
                   ├── both servo grounds (brown)
                   ├── C3 GND
                   └── both RCWL grounds
C3 3V3 ─────────────── both RCWL VCC
```

Leave USB-A data pins insulated. Make short parallel branches at the supply with the capacitor near the servos. Servo current bypasses the board and its BAT60J diode. Never feed servos from 3V3. Avoid stalls. Stop if the supply sags, wiring warms or the board resets.

**Before USB-C flashing or serial use**, unplug external 5 V and isolate the servo power and signal leads so the PC cannot power them through the board. Disconnect USB-C before restoring external power.

| GPIO | Connection |
|---:|---|
| 0 | Pan SG90 signal, orange |
| 1 | Tilt SG90 signal, orange |
| 3 | Left RCWL TRIG |
| 4 | Left RCWL ECHO |
| 5 | Right RCWL ECHO |
| 6 | Unconnected, input with pull-down |
| 7 | Right RCWL TRIG |
| 8 | Onboard addressable RGB, leave boot strap alone |

Power each RCWL-1604 from 3V3 for 3.3 V echo logic. Never apply 5 V to a GPIO. Keep TRIG lines separate. Reading alternating ECHO pins cannot prevent simultaneous transmission on a shared TRIG.

Keep the laser, transistor and resistor pack unused. Never aim a laser at eyes or reflective surfaces. No echo measurement can certify a clear optical path.
