# Turnkey assembly brief · review version

Request a price for matched analog and digital PCBAs, a factory-crimped harness, antenna fitted, firmware loaded and electrical test results for each pair. Confirm procurement of the exact SiPM and standard XIAO. Supply quantities separately for populated sets, bare-board minimum, setup, programming and testing. Procurement may require consigned cut-tape parts. Enclosure and sealed crystal sourcing are separate line items.

### Work at the assembler

1. Review the two-sided analog process, SiPM orientation, stencil apertures, paste, reflow profile and optical-face cleaning restrictions against the sensor manufacturer's guidance. Solder all four corner contacts; keep the center paddle floating with no paste. Protect the optical surface during shipping.
2. Fit all BOM parts, solder the XIAO perimeter pads, seat the antenna and perform optical inspection. Supply two PHR-5 ends with contacts selected for wire gauge. Proposed harness length 100 mm. Verify continuity at 1→1, 2→2, 3→3 and 5→5, with cavity 4 vacant.
3. On a current-limited engineering fixture verify polarity and short response, quiet 3.3 V supply and SiPM bias over startup and temperature. Qualify the boost before powering populated heads. Test in a light-tight fixture. Inject pulses and retain the paired count totals.
4. Set and record threshold using a representative optical fixture. Flash and verify the eventual firmware, including live counts over USB and basic wireless operation. The finished owner's crystal may need a sensitivity check because optical coupling varies. Deliver an assembled opaque cradle and removable cover if the quote includes mechanics.

### Owner setup after the design is released

With USB unplugged, seat the sealed crystal in the cradle. Put a thin film of optical grease between the glass window and the SiPM; keep air bubbles out. For a factory-reflected, sealed NaI crystal, keep the can closed. White reflector belongs around exposed scintillator sides if specified by the optical supplier. Keep the window-to-sensor contact clear. A white wrap alone admits room light; close the opaque cover around the optical joint before power-up. Plug in the keyed cable, then USB-C. The planned workflow requires no soldering, crimping, flashing or analog adjustment at home.

### Outstanding before a production order

Route copper, ground and decoupling; confirm component land patterns and the as-purchased crystal can; check connector mating and enclosure clearances; validate BOM availability; generate manufacturing data and actual firmware; perform electrical, optical, temperature and rate tests on first articles. Keep fabrication ZIPs out of this draft.
