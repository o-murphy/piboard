# PiBoard

Конструктор лінійних педалбордів для mod-host з PySide6 GUI.

## Можливості

- 🎸 Лінійний ланцюг сигналу: Вхід → Слот 1 → Слот 2 → ... → Слот 6 → Вихід
- 🔌 6 слотів для плагінів з ефектами Guitarix LV2
- 🎛️ Вибір аудіо входів/виходів (JACK порти)
- 🎧 **Підтримка стерео L/R** - кілька входів і виходів з гнучким роутингом
- 🔄 Автоматична генерація JSON у форматі MOD-UI
- 📝 Перегляд JSON у реальному часі
- 💾 Збереження педалборду у файл
- 🎯 Порожні слоти працюють як патчкорди (сигнал проходить наскрізь)

## Встановлення

```bash
# Встановити залежності
uv sync

# Або через make
make install
```

## Запуск

### GUI

```bash
# Через uv
uv run piboard

# Або через make
make gui
```

### Використання

#### GUI режим

1. Виберіть вхідні та вихідні JACK порти
2. Увімкніть чекбокси **Input R** та **Output R** для стерео (L/R канали)
3. Оберіть плагіни для кожного слоту (або залиште порожнім)
4. JSON оновлюється автоматично
5. Збережіть у `pedalboard.json`

#### Програмне використання

```python
from src.piboard.pedalboard_generator import PedalboardGenerator

gen = PedalboardGenerator()

# Моно режим
gen.set_input("system:capture_1")
gen.set_output("system:playback_1")

# Або стерео режим (L/R)
gen.set_inputs(["system:capture_1", "system:capture_2"])
gen.set_outputs(["system:playback_1", "system:playback_2"])

# Додати ефекти
gen.set_slot(0, "GxOverdrive")
gen.set_slot(1, "GxReverb")

# Згенерувати JSON
gen.save_to_file("my_pedalboard.json")
```

## Швидкий старт

```bash
# 1. Встановити залежності
uv sync

# 2. Запустити GUI
make gui
```

## Стерео роутинг

PiBoard підтримує гнучкий стерео (L/R) роутинг:

- **Моно режим**: Один вхід → ланцюг ефектів → один вихід
- **Стерео режим**: Кілька входів (L+R) → ланцюг ефектів (моно) → кілька виходів (L+R)

У стерео режимі:
- Обидва входи L і R з'єднуються з моно входом першого ефекту
- Ланцюг ефектів обробляє сигнал у моно
- Моно вихід останнього ефекту з'єднується з обома виходами L і R

Це дозволяє використовувати моно ефекти зберігаючи стерео підключення входів/виходів.

## Що далі?

Проект готовий до використання! Ви можете:

1. **Запустити GUI**: `make gui` або `uv run piboard`
2. **Подивитися приклад**: `make example`
3. **Тестувати з mod-host**: `make test-mod-host` (потрібен запущений mod-host)

## Структура проекту

- [src/piboard/](src/piboard/) - Основний пакет
  - [pedalboard_gui.py](src/piboard/pedalboard_gui.py) - GUI з PySide6
  - [pedalboard_generator.py](src/piboard/pedalboard_generator.py) - Генератор JSON
  - [plugins_config.py](src/piboard/plugins_config.py) - Конфігурація Guitarix плагінів

- [example_usage.py](example_usage.py) - Приклад програмного використання
- [mod_host_integration.py](mod_host_integration.py) - Інтеграція з mod-host через TCP
- [test_stereo.py](test_stereo.py) - Тести стерео функціональності
- [Makefile](Makefile) - Зручні команди для роботи з проектом

## Можливості проекту

✅ **PiBoard з PySide6 GUI**
- Правильна структура пакету в `src/piboard/`
- `pyproject.toml` з PySide6 залежністю
- Entry point `piboard` для запуску GUI

✅ **Стерео підтримка (L/R)**
- Кілька входів і виходів
- Гнучкий роутинг сигналу
- Чекбокси в GUI для увімкнення стерео

✅ **Інтеграція**
- mod-host TCP API
- Генерація JSON для MOD-UI
- Програмне API

## Як використовувати:

```bash
# Встановити залежності
make install

# Запустити GUI
make gui

# Запустити приклад
make example

# Тестувати стерео
python3 test_stereo.py

# Тестувати mod-host інтеграцію
make test-mod-host
```

Або через uv:
```bash
uv sync
uv run piboard
```