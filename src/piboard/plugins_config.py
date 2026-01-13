"""
Конфігурація Guitarix LV2 плагінів для mod-host педалборду.
Кожен плагін має захардкоджені порти для уникнення плутанини зі стерео/моно.
"""

GUITARIX_PLUGINS = {
    "Empty": {
        "uri": None,
        "name": "-- Empty Slot --",
        "in_ports": [],
        "out_ports": []
    },
    "GxOverdrive": {
        "uri": "http://guitarix.sourceforge.net/plugins/gx_overdrive#overdrive",
        "name": "Overdrive",
        "in_ports": ["in_0"],  # Моно вхід
        "out_ports": ["out_0"]  # Моно вихід
    },
    "GxDistortion": {
        "uri": "http://guitarix.sourceforge.net/plugins/gx_distortion#distortion",
        "name": "Distortion",
        "in_ports": ["in_0"],
        "out_ports": ["out_0"]
    },
    "GxFuzz": {
        "uri": "http://guitarix.sourceforge.net/plugins/gx_fuzz#fuzz",
        "name": "Fuzz",
        "in_ports": ["in_0"],
        "out_ports": ["out_0"]
    },
    "GxEcho": {
        "uri": "http://guitarix.sourceforge.net/plugins/gx_echo#echo",
        "name": "Echo/Delay",
        "in_ports": ["in_0"],
        "out_ports": ["out_0"]
    },
    "GxReverb": {
        "uri": "http://guitarix.sourceforge.net/plugins/gx_reverb#reverb",
        "name": "Reverb",
        "in_ports": ["in_0"],
        "out_ports": ["out_0"]
    },
    "GxChorus": {
        "uri": "http://guitarix.sourceforge.net/plugins/gx_chorus#chorus",
        "name": "Chorus",
        "in_ports": ["in_0"],
        "out_ports": ["out_0"]
    },
    "GxFlanger": {
        "uri": "http://guitarix.sourceforge.net/plugins/gx_flanger#flanger",
        "name": "Flanger",
        "in_ports": ["in_0"],
        "out_ports": ["out_0"]
    },
    "GxPhaser": {
        "uri": "http://guitarix.sourceforge.net/plugins/gx_phaser#phaser",
        "name": "Phaser",
        "in_ports": ["in_0"],
        "out_ports": ["out_0"]
    },
    "GxCompressor": {
        "uri": "http://guitarix.sourceforge.net/plugins/gx_compressor#compressor",
        "name": "Compressor",
        "in_ports": ["in_0"],
        "out_ports": ["out_0"]
    },
    "GxWah": {
        "uri": "http://guitarix.sourceforge.net/plugins/gx_autowah#autowah",
        "name": "Auto Wah",
        "in_ports": ["in_0"],
        "out_ports": ["out_0"]
    },
    "GxTremolo": {
        "uri": "http://guitarix.sourceforge.net/plugins/gx_tremolo#tremolo",
        "name": "Tremolo",
        "in_ports": ["in_0"],
        "out_ports": ["out_0"]
    },
    "GxBooster": {
        "uri": "http://guitarix.sourceforge.net/plugins/gx_bossds1#bossds1",
        "name": "Boss DS-1 Style",
        "in_ports": ["in_0"],
        "out_ports": ["out_0"]
    },
    "GxTubeScreamer": {
        "uri": "http://guitarix.sourceforge.net/plugins/gx_ts9#ts9sim",
        "name": "Tube Screamer TS-9",
        "in_ports": ["in_0"],
        "out_ports": ["out_0"]
    }
}

# Доступні JACK аудіо порти
AUDIO_PORTS = {
    "inputs": [
        "system:capture_1",
        "system:capture_2"
    ],
    "outputs": [
        "system:playback_1",
        "system:playback_2"
    ]
}
