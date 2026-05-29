# Домашнее задание 3

Тема: построение пайплайна получения генетических вариантов и оценки качества картирования.

Фреймворк пайплайнов: **Mage AI**.

## Что лежит в репозитории

- `data/sra_reads.md` - ссылка на выбранные прочтения NCBI SRA и референс E. coli.
- `scripts/download_data.sh` - загрузка FASTQ из SRA и референсного генома.
- `scripts/run_mapping_quality.sh` - Bash-реализация алгоритма из задания.
- `scripts/parse_flagstat.py` - парсер `samtools flagstat`, извлекающий `% mapped`.
- `mage_project/` - Mage-проект с пайплайнами `hello_world` и `mapping_quality`.
- `results/` - демонстрационные результаты запуска.
- `logs/` - лог-файлы демонстрационного запуска.
- `visualizations/mapping_quality_pipeline.svg` - визуализация DAG пайплайна.
- `docs/framework_install.md` - инструкция по установке Mage и биоинформатических инструментов.
- `docs/visualization.md` - описание способа визуализации и отличий DAG от блок-схемы.

Большие FASTQ/SAM/BAM/VCF не добавляются в git. Они генерируются локально командами ниже.

## Быстрый демонстрационный запуск

Демонстрационный запуск не требует скачивать гигабайты данных: он использует пример `samtools flagstat` из условия задания.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest
python scripts/run_demo_pipeline.py
python scripts/render_pipeline_graph.py
```

Ожидаемый результат:

```text
Mapped reads: 99.83%
Status: OK
```

## Полный запуск на данных SRA

Установить внешние инструменты:

```bash
brew install fastqc bwa samtools freebayes sratoolkit
```

Скачать небольшую подвыборку paired-end прочтений и референс:

```bash
bash scripts/download_data.sh
```

Запустить Bash-алгоритм:

```bash
bash scripts/run_mapping_quality.sh
```

Запустить Mage UI через Docker:

```bash
docker run -it -p 6789:6789 \
  -v "$(pwd)":/home/src \
  mageai/mageai \
  /app/run_app.sh mage start /home/src/mage_project
```

После старта открыть `http://localhost:6789`, выбрать пайплайн `mapping_quality` и запустить блоки по DAG.

CLI-запуск Mage:

```bash
docker run --rm -v "$(pwd)":/home/src mageai/mageai \
  mage run /home/src/mage_project mapping_quality
```

Если FASTQ/BAM и инструменты недоступны, Mage-пайплайн работает в demo mode: берёт фикстуру `tests/fixtures/flagstat_ok.txt`, создаёт результат и логи, но честно помечает источник как `demo_fixture`.

## Алгоритм

1. Запустить `FastQC` для FASTQ.
2. Индексировать референс `bwa index`.
3. Картировать `bwa mem`.
4. Конвертировать `SAM -> BAM` через `samtools view`.
5. Получить отчёт `samtools flagstat`.
6. Извлечь `% mapped`.
7. Если `% mapped > 90`, вывести `OK`, отсортировать BAM и вызвать варианты через `freebayes`.
8. Если `% mapped <= 90`, вывести `not OK` и остановиться до variant calling.

## Проверка

```bash
python -m pytest
python scripts/parse_flagstat.py results/samtools_flagstat.txt --json
```
