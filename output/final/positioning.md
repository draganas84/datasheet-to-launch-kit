# AR60 positioning and messaging

Source: DS-AR60 Revision 1.2. Every product claim cites a fact ID from `work/facts.json`.

## Target segments

1. **Building automation integrators** who control lighting and HVAC by occupancy.
2. **Smart office and workplace platforms** that report meeting room and desk use.
3. **Hotels** that cut energy use in empty rooms and plan housekeeping [p. 1].

## The problem

PIR sensors only see motion. A person reading or typing at a desk barely moves, so the PIR times out and the lights switch off. Cameras can count people, but many offices, hotel rooms, and washrooms can't use them for privacy reasons.

## Positioning statement

For building automation and workplace teams who need reliable occupancy data, the AR60 is a 60 GHz radar sensor that detects people even when they sit still [p. 1]. Unlike PIR sensors, it picks up movement as small as breathing [p. 1]. Unlike cameras, it creates no images [p. 1].

## Message pillars

### 1. It sees people who sit still

- Detects a seated person from breathing alone, up to 5 m away [p. 1].
- Detects a walking person up to 8 m away [p. 1].
- Confirms a person entering the zone in under 1 s [p. 3].

### 2. Privacy by design

- No camera and no images [p. 1].
- All radar data is processed on the sensor. Only presence, count, and positions leave it [p. 1].
- It does not identify individuals [p. 3].

### 3. Counts people, not just presence

- Counts up to 8 people in a 6 × 6 m zone [p. 1].
- 95 % counting accuracy with up to 5 people in the zone, in internal tests [p. 3].
- Up to 4 detection zones and exclusion zones per sensor [p. 1].

### 4. Easy to integrate

- RS-485 with Modbus RTU, up to 32 devices per bus [p. 2].
- A presence output for simple relay-style wiring [p. 2].
- Setup and firmware updates over Bluetooth Low Energy 5.2 [p. 2].
- 9 to 30 V DC supply [p. 2] and 0.9 W typical power consumption [p. 1].

## Proof points by persona

| Persona | What they care about | Lead with |
|---|---|---|
| Building automation integrator | Wiring, protocols, false switching | Modbus RTU [p. 2], stationary detection [p. 1], exclusion zones [p. 3] |
| Workplace or facility manager | Accurate room data, employee privacy | People counting [p. 1], no images [p. 1] |
| Hotel operations | Energy saving, guest privacy | Room occupancy [p. 1], no camera [p. 1] |

## Objections and answers

- **"Will fans or curtains trigger it?"** They can. Mask them with exclusion zones [p. 3].
- **"Can it go behind a ceiling panel?"** Not behind metal. Plastic or plasterboard covers up to 10 mm thick can work after testing [p. 3].
- **"Can I sell it in the US?"** FCC Part 15 certification is pending and expected in Q2 2027 [p. 4]. It is CE and RoHS compliant [p. 4].
- **"Can it go outdoors?"** No. It is designed for indoor use [p. 2].

## Call to action

Order the AR60-EVK evaluation kit. It includes a ceiling sensor, a USB-to-RS-485 adapter, a power supply, and the AR60 Studio software [p. 1].

---

Sources: DS-AR60 Revision 1.2

- F01, page 1: "60 GHz mmWave sensor for presence detection and people counting"
- F02, page 1: "detects people, including people who are sitting or standing still"
- F03, page 1: "measures movement as small as breathing, so it reports a person as present even when a PIR sensor would time out"
- F04, page 1: "processes all radar data on board and outputs only presence state, people count, and target positions"
- F05, page 1: "It has no camera and creates no images, so it can be used in spaces where cameras are not acceptable, such as meeting rooms, hotel rooms, and washrooms"
- F06, page 1: "Counts up to 8 people in a detection zone of up to 6 × 6 m"
- F07, page 1: "Presence range up to 8 m for a moving person and up to 5 m for a stationary person"
- F09, page 1: "Up to 4 configurable detection zones and exclusion zones"
- F11, page 1: "Typical power consumption of 0.9 W"
- F12, page 1: "Smart offices: meeting room and desk occupancy Building automation: occupancy-based lighting and HVAC control Hospitality: room occupancy for energy saving and housekeeping Retail: people counting and dwell zones Elderly care: presence monitoring without cameras"
- F13, page 1: "AR60-EVK Evaluation kit: AR60-C sensor, USB-to-RS-485 adapter, 12 V power supply, and AR60 Studio PC software"
- F19, page 2: "Supply voltage 9 12 30 V DC"
- F21, page 2: "RS-485 Modbus RTU, 9,600 to 115,200 baud, up to 32 devices per bus"
- F22, page 2: "Bluetooth Low Energy Version 5.2, for configuration and firmware updates with AR60 Studio"
- F23, page 2: "Digital output 1 open-drain presence output, maximum 30 V and 100 mA"
- F26, page 2: "The AR60 is designed for indoor use. It is not suitable for outdoor installation or for areas with condensation."
- F28, page 3: "People counting accuracy 95 % Up to 5 people in the zone, internal tests"
- F30, page 3: "Presence detection latency < 1 s Person entering the zone"
- F34, page 3: "Do not mount the sensor behind metal or metallized glass. Plastic and plasterboard covers up to 10 mm thick are possible after testing."
- F35, page 3: "Rotating fans, moving curtains, and vibrating machines can cause false presence. Use exclusion zones to mask them."
- F36, page 3: "The sensor does not identify individuals."
- F38, page 4: "CE (Radio Equipment Directive 2014/53/EU) Compliant RoHS 2011/65/EU Compliant"
- F39, page 4: "FCC Part 15 Certification pending; expected Q2 2027"
