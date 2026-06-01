# Домашнее задание 3

Тема: построение пайплайна получения генетических вариантов и оценки качества картирования.

Фреймворк пайплайнов: **Mage AI**.

## Что лежит в репозитории

- `data/sra_reads.md` - ссылка на выбранные прочтения NCBI SRA и референс E. coli.
- `data/reference/ecoli_k12_mg1655.fna` - сам FASTA-файл референсного генома E. coli K-12 MG1655.
- `scripts/download_data.sh` - загрузка FASTQ из SRA и референсного генома.
- `scripts/run_mapping_quality.sh` - Bash-реализация алгоритма из задания.
- `scripts/parse_flagstat.py` - парсер `samtools flagstat`, извлекающий `% mapped`.
- `mage_project/` - Mage-проект с пайплайнами `hello_world` и `mapping_quality`.
- `results/` - демонстрационные результаты запуска.
- `logs/` - лог-файлы демонстрационного запуска.
- `visualizations/mage_ui_mapping_quality_dag.jpg` - визуализация DAG, сохраненная из интерфейса Mage.
- `visualizations/mapping_quality_pipeline.svg` - дополнительная SVG-копия DAG, построенная из `metadata.yaml`.
- `docs/framework_install.md` - инструкция по установке Mage и биоинформатических инструментов.
- `docs/visualization.md` - описание способа визуализации и отличий DAG от блок-схемы.

Большие FASTQ/SAM/BAM/VCF не добавляются в git. Они генерируются локально командами ниже. Референсный геном E. coli добавлен в репозиторий, потому что он небольшой.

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

Проверка референса:

```bash
shasum -a 256 data/reference/ecoli_k12_mg1655.fna
```

Ожидаемый SHA-256:

```text
53bb6a51b6e92139ced1e38f74b7938781027c52200922ff03718c2237d23bb4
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

Если `data/reference/ecoli_k12_mg1655.fna` уже есть в репозитории, этот шаг нужен только для FASTQ.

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
Если Mage попросит вход, стандартный локальный пользователь Docker-образа: `admin@admin.com` / `admin`.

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
