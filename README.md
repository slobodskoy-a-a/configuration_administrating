# Эмулятор командной строки ОС - Этап 3

## Виртуальная файловая система (VFS)

### Новая функциональность:
- ✅ Загрузка VFS из JSON-файлов
- ✅ Поддержка древовидной структуры (файлы и папки)
- ✅ Базовое кодирование base64 для бинарных данных
- ✅ Команда vfs-save для сохранения VFS
- ✅ Команда vfs-info для информации о VFS
- ✅ Обработка ошибок загрузки VFS

### Использование:
```bash
# Загрузка VFS из JSON файла
python3 emulator.py --vfs_path simple_vfs.json

# С стартовым скриптом
python3 emulator.py --vfs_path deep_vfs.json --startup_script init.txt

# Сохранение VFS (из эмулятора)
vfs-save backup.json