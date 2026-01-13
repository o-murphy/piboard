"""
Pedalboard generator in mod-ui format with mod-host API support.
"""

import json
from typing import List, Optional, Dict
from .plugins_config import GUITARIX_PLUGINS, AUDIO_PORTS


class PedalboardGenerator:
    def __init__(self):
        self.slots = [None] * 6  # 6 slots for plugins
        self.input_ports = ["system:capture_1"]  # Default mono input
        self.output_ports = ["system:playback_1"]  # Default mono output

    def set_slot(self, slot_num: int, plugin_key: str):
        """Set plugin in slot (0-5)"""
        if 0 <= slot_num < 6:
            if plugin_key == "Empty" or plugin_key is None:
                self.slots[slot_num] = None
            elif plugin_key in GUITARIX_PLUGINS:
                self.slots[slot_num] = plugin_key

    def set_inputs(self, ports: List[str]):
        """Set input JACK ports (mono or stereo L/R)"""
        self.input_ports = ports if isinstance(ports, list) else [ports]

    def set_outputs(self, ports: List[str]):
        """Set output JACK ports (mono or stereo L/R)"""
        self.output_ports = ports if isinstance(ports, list) else [ports]

    def set_input(self, port: str):
        """Set single input JACK port (for backwards compatibility)"""
        self.input_ports = [port]

    def set_output(self, port: str):
        """Set single output JACK port (for backwards compatibility)"""
        self.output_ports = [port]

    def generate_pedalboard_json(self) -> Dict:
        """
        Generates pedalboard JSON in mod-ui format.
        Automatically builds linear connection chain.
        Empty slots are skipped (sound passes through like a patch cord).
        """
        plugins = []
        connections = []

        # Collect all non-empty slots
        active_slots = []
        for slot_num, plugin_key in enumerate(self.slots):
            if plugin_key and plugin_key in GUITARIX_PLUGINS:
                plugin_info = GUITARIX_PLUGINS[plugin_key]
                if plugin_info["uri"]:  # Not Empty
                    active_slots.append({
                        "slot_num": slot_num,
                        "plugin_key": plugin_key,
                        "plugin_info": plugin_info
                    })

        # Add plugins to JSON
        for idx, slot_data in enumerate(active_slots):
            plugin_info = slot_data["plugin_info"]
            instance_id = slot_data["slot_num"]

            plugin_entry = {
                "instance": f"effect_{instance_id}",
                "uri": plugin_info["uri"],
                "x": 100 + (idx * 200),  # Visual position for mod-ui
                "y": 200,
                "bypassed": False,
                "ports": {}  # Can add default parameter values here
            }
            plugins.append(plugin_entry)

        # Build linear connection chain
        if len(active_slots) == 0:
            # No plugins - just straight patch cords
            for input_port in self.input_ports:
                for output_port in self.output_ports:
                    connections.append({
                        "source": input_port,
                        "target": output_port
                    })
        else:
            # All inputs → first plugin (mono plugin input)
            first_plugin = active_slots[0]
            first_instance = f"effect_{first_plugin['slot_num']}"
            first_in_port = first_plugin["plugin_info"]["in_ports"][0]

            for input_port in self.input_ports:
                connections.append({
                    "source": input_port,
                    "target": f"{first_instance}:{first_in_port}"
                })

            # Plugin → Plugin (linear chain, mono)
            for i in range(len(active_slots) - 1):
                current = active_slots[i]
                next_plugin = active_slots[i + 1]

                current_instance = f"effect_{current['slot_num']}"
                next_instance = f"effect_{next_plugin['slot_num']}"

                current_out_port = current["plugin_info"]["out_ports"][0]
                next_in_port = next_plugin["plugin_info"]["in_ports"][0]

                connections.append({
                    "source": f"{current_instance}:{current_out_port}",
                    "target": f"{next_instance}:{next_in_port}"
                })

            # Last plugin → all outputs
            last_plugin = active_slots[-1]
            last_instance = f"effect_{last_plugin['slot_num']}"
            last_out_port = last_plugin["plugin_info"]["out_ports"][0]

            for output_port in self.output_ports:
                connections.append({
                    "source": f"{last_instance}:{last_out_port}",
                    "target": output_port
                })

        # Form final pedalboard JSON
        pedalboard = {
            "title": "Linear Pedalboard",
            "width": 1400,
            "height": 600,
            "plugins": plugins,
            "connections": connections,
            "hardware": {
                "audio_ins": len(self.input_ports),
                "audio_outs": len(self.output_ports),
                "cv_ins": 0,
                "cv_outs": 0,
                "midi_ins": 1,
                "midi_outs": 1
            }
        }

        return pedalboard

    def get_json_string(self, indent=2) -> str:
        """Returns formatted JSON string"""
        return json.dumps(self.generate_pedalboard_json(), indent=indent, ensure_ascii=False)

    def save_to_file(self, filepath: str):
        """Save pedalboard to file"""
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.generate_pedalboard_json(), f, indent=2, ensure_ascii=False)

    def get_mod_host_commands(self) -> List[str]:
        """
        Generates list of mod-host commands to recreate this pedalboard.
        Useful for direct integration with mod-host TCP API.
        """
        commands = []

        # Remove all possible existing effects (cleanup)
        for i in range(6):
            commands.append(f"remove effect_{i}")

        # Add plugins
        for slot_num, plugin_key in enumerate(self.slots):
            if plugin_key and plugin_key in GUITARIX_PLUGINS:
                plugin_info = GUITARIX_PLUGINS[plugin_key]
                if plugin_info["uri"]:
                    commands.append(f"add {plugin_info['uri']} effect_{slot_num}")

        # Add connections
        pedalboard = self.generate_pedalboard_json()
        for conn in pedalboard["connections"]:
            commands.append(f"connect {conn['source']} {conn['target']}")

        return commands
