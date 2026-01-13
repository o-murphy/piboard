#!/usr/bin/env python3
"""
Integration with mod-host via TCP API
"""

import socket
import sys
from src.piboard.pedalboard_generator import PedalboardGenerator


class ModHostClient:
    """Client for interaction with mod-host via TCP"""

    def __init__(self, host='localhost', port=5555):
        self.host = host
        self.port = port

    def send_command(self, command: str) -> str:
        """Send command to mod-host"""
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(2.0)
                s.connect((self.host, self.port))
                s.sendall(f"{command}\n".encode())
                response = s.recv(1024).decode().strip()
                return response
        except ConnectionRefusedError:
            return "ERROR: mod-host not running"
        except socket.timeout:
            return "ERROR: timeout"
        except Exception as e:
            return f"ERROR: {str(e)}"

    def apply_pedalboard(self, generator: PedalboardGenerator) -> list:
        """Apply pedalboard from generator"""
        results = []
        commands = generator.get_mod_host_commands()

        for cmd in commands:
            response = self.send_command(cmd)
            results.append({
                'command': cmd,
                'response': response,
                'success': not response.startswith('ERROR')
            })

        return results


def main():
    print("=" * 70)
    print("MOD-HOST INTEGRATION TEST")
    print("=" * 70)

    # Create simple pedalboard with stereo input/output
    gen = PedalboardGenerator()
    # Stereo L/R
    gen.set_inputs(["system:capture_1", "system:capture_2"])
    gen.set_outputs(["system:playback_1", "system:playback_2"])
    gen.set_slot(0, "GxOverdrive")
    gen.set_slot(1, "GxEcho")
    gen.set_slot(2, "GxReverb")

    print("\nPedalboard configuration:")
    print(f"  Inputs:  {', '.join(gen.input_ports)}")
    print(f"  Slot 1: Overdrive")
    print(f"  Slot 2: Echo/Delay")
    print(f"  Slot 3: Reverb")
    print(f"  Outputs: {', '.join(gen.output_ports)}")

    # Connect to mod-host
    client = ModHostClient()

    print("\n" + "=" * 70)
    print("Applying to mod-host...")
    print("=" * 70)

    results = client.apply_pedalboard(gen)

    # Print results
    success_count = 0
    for result in results:
        status = "✓" if result['success'] else "✗"
        print(f"{status} {result['command']}")
        if not result['success']:
            print(f"  Response: {result['response']}")
        else:
            success_count += 1

    print("\n" + "=" * 70)
    print(f"Results: {success_count}/{len(results)} commands successful")
    print("=" * 70)

    if success_count < len(results):
        print("\nNote: Make sure mod-host is running:")
        print("  mod-host -p 5555 -i")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
