# GUI Features

## Інтерфейс

### 1. Audio Input/Output Section
```
┌─ Audio Input/Output ────────────────────────┐
│ Input: [system:capture_1 ▼]                  │
│                                               │
│ Output: [system:playback_1 ▼]                │
└───────────────────────────────────────────────┘
```

**Можливості:**
- Вибір JACK вхідного порту (capture_1/capture_2)
- Вибір JACK вихідного порту (playback_1/playback_2)
- Зміни застосовуються миттєво

### 2. Plugin Slots Section
```
┌─ Plugin Slots (Linear Chain) ───────────────┐
│ Slot 1: [-- Empty Slot --    ▼]              │
│ Slot 2: [Overdrive            ▼]              │
│ Slot 3: [Echo/Delay           ▼]              │
│ Slot 4: [-- Empty Slot --    ▼]              │
│ Slot 5: [Reverb               ▼]              │
│ Slot 6: [-- Empty Slot --    ▼]              │
└───────────────────────────────────────────────┘
```

**Можливості:**
- 6 слотів для плагінів
- Кожен слот має випадаючий список з усіма доступними ефектами
- "Empty Slot" = сигнал проходить наскрізь (патчкорд)
- Зміни застосовуються автоматично

**Доступні ефекти:**
- Overdrive
- Distortion
- Fuzz
- Echo/Delay
- Reverb
- Chorus
- Flanger
- Phaser
- Compressor
- Auto Wah
- Tremolo
- Boss DS-1 Style
- Tube Screamer TS-9

### 3. JSON Preview Section
```
┌─ Generated Pedalboard JSON ──────────────────┐
│ {                                             │
│   "title": "Linear Pedalboard",               │
│   "plugins": [                                │
│     {                                         │
│       "instance": "effect_1",                 │
│       "uri": "http://guitarix...",            │
│       ...                                     │
│     }                                         │
│   ],                                          │
│   "connections": [                            │
│     {                                         │
│       "source": "system:capture_1",           │
│       "target": "effect_1:in_0"               │
│     },                                        │
│     ...                                       │
│   ]                                           │
│ }                                             │
└───────────────────────────────────────────────┘
```

**Можливості:**
- Форматований JSON з підсвічуванням (monospace шрифт)
- Автоматичне оновлення при зміні слотів/портів
- Сумісний формат з MOD-UI
- Можна скопіювати та використовувати безпосередньо

### 4. Save Button
```
┌───────────────────────────────────────────────┐
│            💾 Save Pedalboard to File         │
└───────────────────────────────────────────────┘
```

**Можливості:**
- Зберігає поточний педалборд у `pedalboard.json`
- Показує статус збереження у статус-барі
- Готовий для завантаження в MOD-UI або використання з mod-host

## Логіка роботи

### Лінійний ланцюг
```
Input → [Slot1] → [Slot2] → [Slot3] → [Slot4] → [Slot5] → [Slot6] → Output
```

### З порожніми слотами
```
Input → [Overdrive] → [empty] → [Delay] → [empty] → [empty] → [Reverb] → Output
         ↓                       ↓                              ↓
    effect_1                 effect_2                      effect_5

Фактичні з'єднання:
Input → effect_1 → effect_2 → effect_5 → Output
```

### Захардкоджені порти
Кожен плагін має фіксовані порти:
- `in_0` - вхідний моно-сигнал
- `out_0` - вихідний моно-сигнал

Це запобігає плутанині зі стерео/моно конфігураціями.

## Технічні деталі

- **Framework**: PySide6 (Qt for Python)
- **Format**: MOD-UI compatible JSON
- **Backend**: mod-host API compatible
- **Audio**: JACK audio connection kit
- **Plugins**: Guitarix LV2 (захардкоджена конфігурація)

## Клавіатурні скорочення

- `Ctrl+S` - Зберегти педалборд (TODO: додати)
- `Ctrl+Q` - Вийти (TODO: додати)
- `F5` - Оновити JSON (автоматично)

## Майбутні покращення (ідеї)

- [ ] Drag-and-drop для перестановки плагінів
- [ ] Візуалізація схеми з'єднань
- [ ] Редагування параметрів плагінів
- [ ] Імпорт існуючих педалбордів
- [ ] Експорт mod-host команд в окреме вікно
- [ ] Пресети для швидкого вибору конфігурацій
- [ ] Підтримка стерео-ланцюгів
