# Project Summary - PiBoard

## Що створено

Повнофункціональний конструктор лінійних педалбордів для mod-host з графічним інтерфейсом на PySide6 та підтримкою стерео (L/R) входів/виходів.

## Архітектура

### 1. Core Components

#### plugins_config.py
- Захардкоджена конфігурація Guitarix LV2 плагінів
- Кожен плагін має:
  - URI (LV2 ідентифікатор)
  - Назву (для відображення)
  - in_ports (вхідні аудіо порти)
  - out_ports (вихідні аудіо порти)
- Список JACK портів (inputs/outputs)

#### pedalboard_generator.py
- Клас PedalboardGenerator
- Методи:
  - `set_slot(slot_num, plugin_key)` - встановити плагін в слот
  - `set_input(port)` - вибрати один вхідний порт (моно)
  - `set_output(port)` - вибрати один вихідний порт (моно)
  - `set_inputs(ports)` - вибрати кілька вхідних портів (стерео L/R)
  - `set_outputs(ports)` - вибрати кілька вихідних портів (стерео L/R)
  - `generate_pedalboard_json()` - згенерувати MOD-UI JSON
  - `get_json_string()` - отримати форматований JSON
  - `save_to_file(filepath)` - зберегти у файл
  - `get_mod_host_commands()` - згенерувати mod-host команди

#### pedalboard_gui.py
- PySide6 GUI
- Компоненти:
  - Input L/R selectors з чекбоксами для стерео
  - Output L/R selectors з чекбоксами для стерео
  - 6 plugin slot комбобоксів
  - JSON preview (QTextEdit)
  - Save button
- Автоматичне оновлення JSON при будь-якій зміні
- Підтримка моно та стерео режимів

### 2. Integration Scripts

#### example_usage.py
- Демонстрація програмного використання
- Створення педалборду без GUI
- Приклади моно та стерео режимів
- Генерація JSON та mod-host команд

#### mod_host_integration.py
- TCP клієнт для mod-host (порт 5555)
- Клас ModHostClient
- Автоматична відправка команд
- Обробка помилок та таймаутів
- Приклад зі стерео конфігурацією

#### test_stereo.py
- Тести для стерео функціональності
- Перевірка моно/стерео режимів
- Валідація з'єднань

## Формат даних

### MOD-UI JSON Structure
```json
{
  "title": "Linear Pedalboard",
  "width": 1400,
  "height": 600,
  "plugins": [
    {
      "instance": "effect_N",
      "uri": "http://guitarix.../plugin",
      "x": 100,
      "y": 200,
      "bypassed": false,
      "ports": {}
    }
  ],
  "connections": [
    {
      "source": "effect_0:out_0",
      "target": "effect_1:in_0"
    }
  ],
  "hardware": {
    "audio_ins": 1,
    "audio_outs": 1,
    "cv_ins": 0,
    "cv_outs": 0,
    "midi_ins": 1,
    "midi_outs": 1
  }
}
```

### mod-host Commands
```
remove effect_0
remove effect_1
...
add <LV2_URI> effect_N
connect <source> <target>
```

## Особливості реалізації

### 1. Лінійна схема
- Суворо лінійний ланцюг: Input → Slot1 → ... → Slot6 → Output
- Порожні слоти автоматично пропускаються
- Сигнал завжди йде від першого активного до останнього активного плагіна

### 2. Стерео роутинг (L/R)
- Підтримка множинних входів та виходів
- У стерео режимі: всі входи → моно ланцюг ефектів → всі виходи
- Плагіни працюють у моно, але підтримується стерео зв'язок
- Гнучка конфігурація через чекбокси в GUI

### 3. Захардкоджені порти
- Кожен плагін має фіксовані in_ports та out_ports
- Уникнення плутанини з моно/стерео
- Всі плагіни використовують `in_0` та `out_0`

### 4. Автоматична перебудова
- При зміні слоту → `on_slot_changed()` → `update_json_preview()`
- При зміні входу/виходу → `on_io_changed()` → `update_json_preview()`
- JSON завжди актуальний
- Hardware секція відображає правильну кількість входів/виходів

### 5. Сумісність
- JSON сумісний з MOD-UI
- Команди сумісні з mod-host TCP API
- Використання стандартних JACK портів
- Зворотна сумісність з моно режимом

## Структура файлів

```
piboard/
├── src/piboard/                   # Основний пакет
│   ├── __init__.py
│   ├── plugins_config.py          # 14 Guitarix плагінів
│   ├── pedalboard_generator.py    # Генератор JSON/команд з стерео підтримкою
│   └── pedalboard_gui.py          # PySide6 GUI з L/R чекбоксами
├── example_usage.py               # Приклад без GUI (моно/стерео)
├── mod_host_integration.py        # TCP інтеграція зі стерео
├── test_stereo.py                 # Тести стерео функціональності
├── pyproject.toml                 # uv конфігурація
├── Makefile                       # Зручні команди
├── README.md                      # Документація (EN)
├── README.uk.md                   # Документація (UK)
├── QUICKSTART.md                  # Швидкий старт
├── GUI_FEATURES.md                # Опис GUI
├── PROJECT_SUMMARY.md             # Цей файл
└── uv.lock                        # Залежності
```

## Залежності

- PySide6 >= 6.6.0 (Qt for Python)
- Python >= 3.10

## Команди

```bash
make install        # uv sync
make gui            # Запустити GUI
make example        # Приклад використання
make test-mod-host  # Тест інтеграції
make clean          # Очистити
```

## Entry Points

- `piboard` - команда для запуску GUI після `uv sync`

## Що працює

✅ GUI з 6 слотами
✅ Вибір input/output портів з підтримкою L/R
✅ Чекбокси для увімкнення стерео режиму
✅ Автоматична генерація JSON
✅ Real-time JSON preview
✅ Збереження у файл
✅ Генерація mod-host команд
✅ TCP інтеграція з mod-host
✅ Стерео роутинг (множинні входи/виходи)
✅ Hardware секція з правильною кількістю портів
✅ Тести стерео функціональності
✅ uv package management
✅ Entry points для команд
✅ Приклади використання (моно та стерео)
✅ Документація

## Що можна додати в майбутньому

- Візуальна схема з'єднань (діаграма)
- Редагування параметрів плагінів (knobs/sliders)
- Drag-and-drop для перестановки
- Імпорт існуючих педалбордів
- Пресети (збережені конфігурації)
- Справжні стерео плагіни (якщо з'являться)
- Bypass кнопки для кожного слоту
- Real-time monitoring (якщо mod-host підтримує)

## Як використовувати

### 1. Запуск GUI
```bash
uv sync
uv run piboard
```

### 2. Програмно (моно)
```python
from src.piboard.pedalboard_generator import PedalboardGenerator

gen = PedalboardGenerator()
gen.set_input("system:capture_1")
gen.set_output("system:playback_1")
gen.set_slot(0, "GxOverdrive")
gen.set_slot(1, "GxEcho")
gen.save_to_file("my_pedalboard.json")
```

### 3. Програмно (стерео L/R)
```python
from src.piboard.pedalboard_generator import PedalboardGenerator

gen = PedalboardGenerator()
gen.set_inputs(["system:capture_1", "system:capture_2"])
gen.set_outputs(["system:playback_1", "system:playback_2"])
gen.set_slot(0, "GxOverdrive")
gen.set_slot(1, "GxReverb")
gen.save_to_file("stereo_pedalboard.json")
```

### 4. З mod-host
```python
from mod_host_integration import ModHostClient

client = ModHostClient()
results = client.apply_pedalboard(generator)
```

## Висновок

Проект повністю готовий до використання. Всі компоненти працюють разом:
- GUI для інтерактивного конструювання
- Генератор для програмного використання
- Інтеграція з mod-host для реального застосування
- Документація та приклади для швидкого старту
