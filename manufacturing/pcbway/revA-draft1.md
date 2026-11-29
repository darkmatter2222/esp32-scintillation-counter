> Historical Rev A/A1 snapshot. Superseded for current work by Rev B; see the root README.

# Turnkey assembly brief · review version

Request a price for matched analog and digital PCBAs, a factory-crimped harness, antenna fitted, firmware loaded and electrical test results for each pair. Confirm procurement of the exact SiPM and standard XIAO. Supply quantities separately for populated sets, bare-board minimum, setup, programming and testing. Procurement may require consigned cut-tape parts. Enclosure and sealed crystal sourcing are separate line items.

### Work at the assembler

1. Review the two-sided analog process, SiPM orientation, stencil apertures, paste, reflow profile and optical-face cleaning restrictions against the sensor manufacturer's guidance. Solder all four corner contacts; keep the center paddle floating with no paste. Protect the optical surface during shipping.
2. Fit all BOM parts, solder the XIAO perimeter pads, seat the antenna and perform optical inspection. Supply two PHR-5 ends with contacts selected for wire gauge. Proposed harness length 100 mm. Verify continuity at 1→1, 2→2, 3→3 and 5→5, with cavity 4 vacant.
3. On a current-limited engineering fixture verify polarity and short response, quiet 3.3 V supply and SiPM bias over startup and temperature. Qualify the boost before powering populated heads. Test in a light-tight fixture. Inject pulses and retain the paired count totals.
4. Set and record threshold using a representative optical fixture. Flash and verify the eventual firmware, including local OLED CPS/CPM and USB diagnostics; radios remain disabled. The finished owner's crystal may need a sensitivity check because optical coupling varies. Deliver an assembled opaque cradle and removable cover if the quote includes mechanics.

### Owner setup after the design is released

For the A1 fit study, use the [mechanical assembly guide](../../hardware/mechanical/revA1/README.md#final-owner-assembly-after-fitting). The optical disk bridges the window to the factory-mounted SiPM, and the metal rim carries the retention load. Supply the hood, pad, seals and disk together if mechanical assembly is included in the quote.

### Outstanding before a production order

Route copper, ground and decoupling; confirm component land patterns and the as-purchased crystal can; check connector mating and enclosure clearances; validate BOM availability; generate manufacturing data and build/qualify the new prototype firmware; perform electrical, optical, temperature and rate tests on first articles. Keep fabrication ZIPs out of this draft.

Current owner scope: board assembly and precrimped harness only; owner supplies crystal, OLED and printed mechanics and installs final firmware. Populate J2 female OLED socket and C1. [Current audit and required acceptance](../../docs/audit-2026-11-29.md) override the older scope. No fabrication release.
