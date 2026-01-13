#!/usr/bin/env python3
"""
Test stereo input/output support
"""

from src.piboard.pedalboard_generator import PedalboardGenerator
import json

print("=" * 70)
print("STEREO L/R SUPPORT TEST")
print("=" * 70)

# Test 1: Mono mode (backwards compatibility)
print("\n1. Mono mode (backwards compatibility):")
gen_mono = PedalboardGenerator()
gen_mono.set_input("system:capture_1")
gen_mono.set_output("system:playback_1")
gen_mono.set_slot(0, "GxOverdrive")
gen_mono.set_slot(1, "GxReverb")

pb_mono = gen_mono.generate_pedalboard_json()
print(f"   Inputs: {gen_mono.input_ports}")
print(f"   Outputs: {gen_mono.output_ports}")
print(f"   Audio ins: {pb_mono['hardware']['audio_ins']}")
print(f"   Audio outs: {pb_mono['hardware']['audio_outs']}")
print(f"   Connections count: {len(pb_mono['connections'])}")

# Test 2: Stereo mode (L/R)
print("\n2. Stereo mode (L/R):")
gen_stereo = PedalboardGenerator()
gen_stereo.set_inputs(["system:capture_1", "system:capture_2"])
gen_stereo.set_outputs(["system:playback_1", "system:playback_2"])
gen_stereo.set_slot(0, "GxOverdrive")
gen_stereo.set_slot(1, "GxReverb")

pb_stereo = gen_stereo.generate_pedalboard_json()
print(f"   Inputs: {gen_stereo.input_ports}")
print(f"   Outputs: {gen_stereo.output_ports}")
print(f"   Audio ins: {pb_stereo['hardware']['audio_ins']}")
print(f"   Audio outs: {pb_stereo['hardware']['audio_outs']}")
print(f"   Connections count: {len(pb_stereo['connections'])}")

# Test 3: Empty pedalboard with stereo
print("\n3. Empty pedalboard (stereo patch cord):")
gen_empty = PedalboardGenerator()
gen_empty.set_inputs(["system:capture_1", "system:capture_2"])
gen_empty.set_outputs(["system:playback_1", "system:playback_2"])

pb_empty = gen_empty.generate_pedalboard_json()
print(f"   Inputs: {gen_empty.input_ports}")
print(f"   Outputs: {gen_empty.output_ports}")
print(f"   Connections count: {len(pb_empty['connections'])}")
print("\n   Connections:")
for conn in pb_empty['connections']:
    print(f"     {conn['source']} -> {conn['target']}")

# Test 4: Detailed view of stereo connections
print("\n4. Detailed connection view (stereo with effects):")
print("   Connections:")
for i, conn in enumerate(pb_stereo['connections'], 1):
    print(f"     {i}. {conn['source']} -> {conn['target']}")

print("\n" + "=" * 70)
print("✓ All tests completed")
print("=" * 70)
