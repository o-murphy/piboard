#!/usr/bin/env python3
"""
Example of programmatic PedalboardGenerator usage without GUI
"""

from src.piboard.pedalboard_generator import PedalboardGenerator

# Create generator
gen = PedalboardGenerator()

# Configure input/output
# Option 1: Mono (single input, single output)
gen.set_input("system:capture_1")
gen.set_output("system:playback_1")

# Option 2: Stereo (L/R channels) - use this option for stereo
# gen.set_inputs(["system:capture_1", "system:capture_2"])
# gen.set_outputs(["system:playback_1", "system:playback_2"])

# Add effects to slots
gen.set_slot(0, "GxCompressor")    # Slot 1: Compressor
gen.set_slot(1, "GxOverdrive")     # Slot 2: Overdrive
gen.set_slot(2, "GxEcho")          # Slot 3: Echo/Delay
gen.set_slot(3, None)              # Slot 4: Empty (patch cord)
gen.set_slot(4, "GxReverb")        # Slot 5: Reverb
gen.set_slot(5, None)              # Slot 6: Empty

# Generate JSON
print("=" * 60)
print("PEDALBOARD JSON:")
print("=" * 60)
print(gen.get_json_string())

# Save to file
gen.save_to_file("example_pedalboard.json")
print("\n✓ Saved to example_pedalboard.json")

# Get mod-host commands
print("\n" + "=" * 60)
print("MOD-HOST COMMANDS:")
print("=" * 60)
commands = gen.get_mod_host_commands()
for cmd in commands:
    print(cmd)
