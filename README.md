# Домашнее задание 3

Тема: построение пайплайна получения генетических вариантов и оценки качества картирования.

Фреймворк пайплайнов: **Mage AI**. Данные: `SRR001666`, paired-end reads для *Escherichia coli*.

## Результаты по пунктам задания

1. **Ссылка на загруженные прочтения из NCBI SRA**

   Выбран run `SRR001666`; в файле указаны SRA accession, ссылки на полные FASTQ через ENA mirror и MD5.

   Файл: [data/sra_reads.md](data/sra_reads.md)

2. **Скрипт на bash с реализованным алгоритмом**

   Bash-скрипт запускает FastQC, `bwa index`, `bwa mem`, `samtools view`, `samtools flagstat`, разбор процента mapped reads, `samtools sort` и `freebayes`.

   Файл: [scripts/run_mapping_quality.sh](scripts/run_mapping_quality.sh)

3. **Результат команды `samtools flagstat`**

   Результат получен на загруженных чтениях `SRR001666`: `13816710` mapped reads из `14095336`, то есть `98.02%`.

   Файл: [results/samtools_flagstat.txt](results/samtools_flagstat.txt)

4. **Скрипт разбора файлов с результатами `samtools flagstat`**

   Python-скрипт извлекает процент картированных чтений и может выводить статус `OK/not OK`.

   Файл: [scripts/parse_flagstat.py](scripts/parse_flagstat.py)

5. **FASTQ, SAM/BAM, VCF**

   Полные FASTQ скачиваются скриптом загрузки, SAM/BAM/VCF генерируются пайплайном. Из-за размера эти файлы не добавляются в git, но после запуска лежат локально по указанным путям.

   - Скрипт загрузки: [scripts/download_data.sh](scripts/download_data.sh)
   - FASTQ: [data/raw](data/raw)
   - SAM/BAM: [data/work](data/work)
   - VCF: [results/SRR001666.vcf](results/SRR001666.vcf)
   - Референсный геном FASTA: [data/reference/ecoli_k12_mg1655.fna](data/reference/ecoli_k12_mg1655.fna)

6. **Инструкция по развертыванию и установке фреймворка**

   Описана установка Python-зависимостей, Mage через Docker, а также внешних биоинформатических инструментов.

   Файл: [docs/framework_install.md](docs/framework_install.md)

7. **Код тестового пайплайна “Hello world” на фреймворке**

   Минимальный Mage pipeline для проверки, что фреймворк запускается и блоки выполняются.

   - Pipeline: [mage_project/pipelines/hello_world](mage_project/pipelines/hello_world)
   - Блок: [mage_project/data_exporters/hello_world_block.py](mage_project/data_exporters/hello_world_block.py)

8. **Результаты работы тестового пайплайна на фреймворке и лог-файлы**

   Результат Hello world сохранен в отдельный файл. Основные логи Mage лежат в каталоге `logs`.

   - Результат: [results/hello_world.txt](results/hello_world.txt)
   - Логи: [logs](logs)

9. **Описание использованных инструментов для визуального создания пайплайнов**

   Описано, как использовался автоматический DAG-view в Mage UI; приложен скриншот визуализации.

   - Описание: [docs/visualization.md](docs/visualization.md)
   - Скриншот: [visualizations/mage_ui_mapping_quality_dag.jpg](visualizations/mage_ui_mapping_quality_dag.jpg)

10. **Код пайплайна “оценки качества картирования” на фреймворке**

    Mage pipeline `mapping_quality` повторяет алгоритм из задания блоками: загрузка входов, FastQC, выравнивание, разбор `flagstat`, сортировка BAM и variant calling.

    - Pipeline: [mage_project/pipelines/mapping_quality](mage_project/pipelines/mapping_quality)
    - Загрузка входов: [mage_project/data_loaders/load_mapping_inputs.py](mage_project/data_loaders/load_mapping_inputs.py)
    - FastQC: [mage_project/custom/run_fastqc.py](mage_project/custom/run_fastqc.py)
    - Выравнивание и `flagstat`: [mage_project/custom/align_reads.py](mage_project/custom/align_reads.py)
    - Разбор качества: [mage_project/transformers/parse_mapping_quality.py](mage_project/transformers/parse_mapping_quality.py)
    - Сортировка и FreeBayes: [mage_project/custom/sort_and_call_variants.py](mage_project/custom/sort_and_call_variants.py)
    - Финальный отчет: [mage_project/data_exporters/write_final_report.py](mage_project/data_exporters/write_final_report.py)

11. **Выведенные результаты работы пайплайна на загруженных данных в отдельном файле**

    Итог: `Mapped reads: 98.02%`, порог `> 90%`, статус `OK`, variant calling завершен.

    - Bash-результат: [results/mapping_quality_result.txt](results/mapping_quality_result.txt)
    - Mage-результат: [results/mage_pipeline_result.txt](results/mage_pipeline_result.txt)

12. **Лог-файлы работы пайплайна на загруженных данных**

    Логи сохранены отдельно для bash-запуска и блоков Mage.

    - Bash log: [logs/bash_algorithm_SRR001666.log](logs/bash_algorithm_SRR001666.log)
    - Mage FastQC log: [logs/mage_fastqc.log](logs/mage_fastqc.log)
    - Mage alignment log: [logs/mage_alignment.log](logs/mage_alignment.log)
    - Mage variant calling log: [logs/mage_variant_calling.log](logs/mage_variant_calling.log)

13. **Визуализация пайплайна в виде графического файла**

    Основная визуализация сохранена из интерфейса Mage. Дополнительно есть SVG-копия DAG.

    - Mage UI DAG: [visualizations/mage_ui_mapping_quality_dag.jpg](visualizations/mage_ui_mapping_quality_dag.jpg)
    - SVG DAG: [visualizations/mapping_quality_pipeline.svg](visualizations/mapping_quality_pipeline.svg)

14. **Описание способа визуализации и отличия DAG от блок-схемы алгоритма**

    В свободной форме описано, что визуализация Mage показывает DAG зависимостей блоков, а блок-схема из задания показывает логическую последовательность алгоритма с условным ветвлением.

    Файл: [docs/visualization.md](docs/visualization.md)

## Короткая проверка

```bash
python -m pytest
python scripts/parse_flagstat.py results/samtools_flagstat.txt --json
```

Ожидаемый результат:

```text
{"mapped_percent": 98.02, "threshold": 90.0, "status": "OK"}
```
