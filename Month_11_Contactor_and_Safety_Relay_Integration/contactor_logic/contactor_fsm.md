# Contactor State Machine Design

The contactor logic controls the 12V coil relay that connects the 48V battery to the VESC motor driver.

```
       +-------------------+
       |    STATE_INIT     | (Everything OFF)
       +---------+---------+
                 |
                 | Boot Complete / No Fault
                 v
       +-------------------+
       |  STATE_PRECHARGE  | (Pre-charge Relay ON, Main Contactor OFF)
       +---------+---------+
                 |
                 | Timer Expired (1.5 seconds) AND V_capacitor > 90% V_battery
                 v
       +-------------------+
       |   STATE_RUNNING   | (Pre-charge Relay OFF, Main Contactor ON)
       +---------+---------+
                 |
                 | E-Stop Pressed OR BMS Fault OR Throttle Fault
                 v
       +-------------------+
       |    STATE_FAULT    | (All Relays OFF immediately)
       +-------------------+
```
