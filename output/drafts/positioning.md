# AR60 positioning and messaging

Source: DS-AR60 Revision 1.2. Every product claim cites a fact ID from `work/facts.json`.

## Target segments

1. **Building automation integrators** who control lighting and HVAC by occupancy.
2. **Smart office and workplace platforms** that report meeting room and desk use.
3. **Hotels** that cut energy use in empty rooms and plan housekeeping [F12].

## The problem

PIR sensors only see motion. A person reading or typing at a desk barely moves, so the PIR times out and the lights switch off. Cameras can count people, but many offices, hotel rooms, and washrooms can't use them for privacy reasons.

## Positioning statement

For building automation and workplace teams who need reliable occupancy data, the AR60 is a 60 GHz radar sensor that detects people even when they sit still [F01, F02]. Unlike PIR sensors, it picks up movement as small as breathing [F03]. Unlike cameras, it creates no images [F05].

## Message pillars

### 1. It sees people who sit still

- Detects a seated person from breathing alone, up to 5 m away [F07].
- Detects a walking person up to 8 m away [F07].
- Confirms a person entering the zone in under 1 s [F30].

### 2. Privacy by design

- No camera and no images [F05].
- All radar data is processed on the sensor. Only presence, count, and positions leave it [F04].
- It does not identify individuals [F36].

### 3. Counts people, not just presence

- Counts up to 8 people in a 6 × 6 m zone [F06].
- 95 % counting accuracy with up to 5 people in the zone, in internal tests [F28].
- Up to 4 detection zones and exclusion zones per sensor [F09].

### 4. Easy to integrate

- RS-485 with Modbus RTU, up to 32 devices per bus [F21].
- A presence output for simple relay-style wiring [F23].
- Setup and firmware updates over Bluetooth Low Energy 5.2 [F22].
- 9 to 30 V DC supply [F19] and 0.9 W typical power consumption [F11].

## Proof points by persona

| Persona | What they care about | Lead with |
|---|---|---|
| Building automation integrator | Wiring, protocols, false switching | Modbus RTU [F21], stationary detection [F07], exclusion zones [F35] |
| Workplace or facility manager | Accurate room data, employee privacy | People counting [F06], no images [F05] |
| Hotel operations | Energy saving, guest privacy | Room occupancy [F12], no camera [F05] |

## Objections and answers

- **"Will fans or curtains trigger it?"** They can. Mask them with exclusion zones [F35].
- **"Can it go behind a ceiling panel?"** Not behind metal. Plastic or plasterboard covers up to 10 mm thick can work after testing [F34].
- **"Can I sell it in the US?"** FCC Part 15 certification is pending and expected in Q2 2027 [F39]. It is CE and RoHS compliant [F38].
- **"Can it go outdoors?"** No. It is designed for indoor use [F26].

## Call to action

Order the AR60-EVK evaluation kit. It includes a ceiling sensor, a USB-to-RS-485 adapter, a power supply, and the AR60 Studio software [F13].
