# PiBoard Quick Start Guide

## Запуск GUI

```bash
uv sync
uv run piboard
```

## Програмне використання

### Моно режим (один вхід/вихід)

```python
from src.piboard.pedalboard_generator import PedalboardGenerator

gen = PedalboardGenerator()
gen.set_input("system:capture_1")
gen.set_output("system:playback_1")

# Додати ефекти
gen.set_slot(0, "GxOverdrive")
gen.set_slot(1, "GxEcho")
gen.set_slot(2, "GxReverb")

# Генерувати JSON
print(gen.get_json_string())

# Зберегти
gen.save_to_file("my_pedalboard.json")

# Отримати mod-host команди
commands = gen.get_mod_host_commands()
```

### Стерео режим (L/R канали)

```python
from src.piboard.pedalboard_generator import PedalboardGenerator

gen = PedalboardGenerator()

# Налаштувати стерео входи/виходи
gen.set_inputs(["system:capture_1", "system:capture_2"])
gen.set_outputs(["system:playback_1", "system:playback_2"])

# Додати ефекти (працюють у моно)
gen.set_slot(0, "GxCompressor")
gen.set_slot(1, "GxOverdrive")
gen.set_slot(2, "GxReverb")

# L+R входи → моно ефекти → L+R виходи
gen.save_to_file("stereo_pedalboard.json")
```

## Інтеграція з mod-host

Для відправки команд до mod-host через TCP (порт 5555):

```python
import socket

def send_to_mod_host(command, host='localhost', port=5555):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((host, port))
        s.sendall(f"{command}\n".encode())
        response = s.recv(1024).decode()
        return response

# Застосувати pedalboard
gen = PedalboardGenerator()
# ... налаштування ...

for cmd in gen.get_mod_host_commands():
    response = send_to_mod_host(cmd)
    print(f"{cmd} -> {response}")
```

## Доступні плагіни

Див. `plugins_config.py` - всі Guitarix LV2 плагіни з захардкодженими портами.

Формат:
- `uri` - LV2 URI плагіна
- `in_ports` - список вхідних аудіо портів
- `out_ports` - список вихідних аудіо портів

## Формат MOD-UI JSON

Генерований JSON сумісний з MOD-UI та містить:
- `plugins[]` - список активних плагінів з позиціями
- `connections[]` - лінійний ланцюг з'єднань
- `hardware` - конфігурація апаратних портів

Порожні слоти автоматично пропускаються в з'єднаннях.
