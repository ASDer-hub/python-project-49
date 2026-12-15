# Игры разума (Python)

[![hexlet-check](https://github.com/ASDer-hub/python-project-49/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/ASDer-hub/python-project-49/actions)

Погрузитесь в экосистему Python и научитесь настраивать рабочее окружение. Подружитесь с менеджером зависимостей и линтером. Поймете, чем git отличается от GitHub, поработаете с внешними репозиториями. Получите опыт построения архитектуры полноценного приложения и написания чистого кода.

Учебный проект Хекслета: https://ru.hexlet.io/programs/python


## Стек

- Python

## Установка

клонирование с GitHub идёт по команде git clone, затем перемещаемся в папку командой cd:
```bash
git clone https://github.com/ASDer-hub/python-project-49.git
cd python-project-49
```
Зависимости:
python - не ниже 3.14 версии
prompt - не ниже 0.4.1 версии
uv_build - любая версия с 0.13.13 до 0.14.0 (для разработчиков для создания пакета)
ruff - не ниже 0.17.6 версии (для разработчиков для коррекции кода)

Переменные окружения:
Чтобы работала команда make (для обработки Makefile-ов) в Windows нужно установить MinGW (https://sourceforge.net/projects/mingw/), в переменных средах в path занести каталог, где хранится файл mingw32-make.exe (по умолчанию - C:\MinGW\bin).
Тем не менее, в этом случае запускать чисто с make не выйдет, вместо него нужно будет вводить mingw32-make.exe.
Чтобы запускать с make, нужно скопировать mingw32-make.ex под новым именем make в эту же папку.
Далее с помощью make build и make package-install собираем пакеты, устанавливаем их в систему.

## Использование

Установка пакетов и проверка на чётность
[![asciicast](https://asciinema.org/a/1276499.svg)](https://asciinema.org/a/1276499)

Калькулятор
[![asciicast](https://asciinema.org/a/1276442.svg)](https://asciinema.org/a/1276442)

НОД
[![asciicast](https://asciinema.org/a/1276443.svg)](https://asciinema.org/a/1276443)

Прогрессия
[![asciicast](https://asciinema.org/a/1276444.svg)](https://asciinema.org/a/1276444)

Простые числа
[![asciicast](https://asciinema.org/a/1276441.svg)](https://asciinema.org/a/1276441)

---

<details>
<summary>Автоматические тесты Хекслета</summary>

Тесты запускаются на каждый коммит. За запуск отвечает файл `.github/workflows/hexlet-check.yml` — не удаляйте и не переименовывайте ни его, ни репозиторий.

</details>

## О Хекслете

[Хекслет](https://ru.hexlet.io/) — школа программирования: авторские программы обучения с практикой, поддержкой наставников и реальными проектами, которые остаются в резюме. Этот репозиторий — один из таких проектов.
