# Окружение

Venv лежит в `.venv/` (Python 3.12). Пакеты ставятся **внутрь него**, не в систему.

## Активировать venv

```bash
cd "/home/yergali/study/python(for data analisys)"
source .venv/bin/activate
```

После активации в начале строки терминала появится `(.venv)`. Теперь `python` и
`pip` — это версии из venv. Выйти: `deactivate`.

> В zsh путь с пробелами и скобками — оборачивай в кавычки, как выше.

## Поставить все пакеты курса

```bash
pip install -r requirements.txt
```

## Доставить пакет, когда понадобится

```bash
pip install seaborn            # пример
pip freeze > requirements-lock.txt   # обновить полный список версий
```

И допиши имя пакета в `requirements.txt` (можно с версией: `seaborn==0.13.2`),
чтобы потом можно было развернуть окружение заново одной командой.

## Файлы

| Файл | Что это |
|---|---|
| `requirements.txt` | список основных пакетов, который ведёшь руками |
| `requirements-lock.txt` | полный `pip freeze` — все версии, генерируется автоматически |

Пересоздать окружение с нуля:
```bash
rm -rf .venv
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -r requirements-lock.txt   # точные версии
```

## Jupyter

Запуск: `jupyter lab` (из активированного venv).
Зарегистрирован kernel **"Python (data analysis venv)"** — выбери его в ноутбуке
(Kernel → Change Kernel), чтобы ноутбук видел numpy/pandas из venv.

## Проверка

```bash
python -c "import numpy, pandas, matplotlib; print(numpy.__version__, pandas.__version__, matplotlib.__version__)"
```
