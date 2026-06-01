# Инструкция по установке Mage

Официальная документация Mage AI описывает два основных варианта локального запуска: Docker и `pip`.

## Вариант 1. Docker

Это предпочтительный вариант, потому что Mage запускается в готовом контейнере со всеми Python-зависимостями.

```bash
docker run -it -p 6789:6789 \
  -v "$(pwd)":/home/src \
  mageai/mageai \
  /app/run_app.sh mage start /home/src/mage_project
```

После запуска открыть:

```text
http://localhost:6789
```

Если Mage откроет страницу входа, для локального Docker-запуска используется стандартный пользователь:

```text
admin@admin.com / admin
```

Для CLI-запуска пайплайна:

```bash
docker run --rm -v "$(pwd)":/home/src mageai/mageai \
  mage run /home/src/mage_project mapping_quality
```

## Вариант 2. pip

На Python 3.10-3.12:

```bash
python3 -m venv .venv-mage
. .venv-mage/bin/activate
python -m pip install mage-ai
mage start mage_project
```

На текущей машине Python 3.13, а `mage-ai==0.9.79` тянет зависимость `Pillow==10.3.0`, которая здесь не собирается. Поэтому для воспроизводимого запуска в этой работе выбран Docker.

## Установка биоинформатических инструментов

Для macOS через Homebrew:

```bash
brew install fastqc bwa samtools freebayes sratoolkit
```

Для Linux удобно использовать `conda/mamba`:

```bash
mamba create -n bioinfa-dz3 -c bioconda -c conda-forge \
  fastqc bwa samtools freebayes sra-tools python=3.11
mamba activate bioinfa-dz3
python -m pip install mage-ai
```

## Hello world на Mage

В репозитории есть тестовый пайплайн `hello_world`.

Через Mage CLI:

```bash
docker run --rm -v "$(pwd)":/home/src mageai/mageai \
  mage run /home/src/mage_project hello_world
```

Локально без Mage, только для демонстрации результата блока:

```bash
python - <<'PY'
from mage_project.data_exporters.hello_world_block import hello_world_block
hello_world_block()
PY
```
