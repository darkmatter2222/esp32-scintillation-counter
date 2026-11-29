# Firmware scope

Planned ESP32-S3 firmware counts EVENT rising edges using PCNT, accumulates counter overflows and reports total counts and elapsed time. Derive one-second CPS and a rolling average. USB diagnostics, BLE live readings and a Wi-Fi trend view share the same count stream. Rev A assigns EVENT to D1/GPIO2. Firmware, packet formats and the factory programming image are pending.
