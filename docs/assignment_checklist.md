# Чек-лист результатов

1. Ссылка на прочтения NCBI SRA: `data/sra_reads.md`.
2. Bash-скрипт алгоритма: `scripts/run_mapping_quality.sh`.
3. Результат `samtools flagstat`: `results/samtools_flagstat.txt`.
4. Скрипт разбора `flagstat`: `scripts/parse_flagstat.py`.
5. FASTQ/SAM/BAM/VCF: не хранятся в git; полные FASTQ скачиваются через `scripts/download_data.sh`, SAM/BAM/VCF генерируются через `scripts/run_mapping_quality.sh`. Референсный FASTA добавлен в `data/reference/ecoli_k12_mg1655.fna`.
6. Инструкция по установке Mage: `docs/framework_install.md`.
7. Hello world Mage pipeline: `mage_project/pipelines/hello_world`, блок `mage_project/data_exporters/hello_world_block.py`.
8. Результаты и логи pipeline: `results/mage_pipeline_result.txt`, `logs/`.
9. Визуальные инструменты: `docs/visualization.md`.
10. Код Mage-пайплайна оценки качества: `mage_project/pipelines/mapping_quality` и блоки в `mage_project/`.
11. Выведенные результаты работы: `results/mapping_quality_result.txt`.
12. Логи: `logs/mage_*.log`.
13. Визуализация пайплайна автоматическим инструментом Mage: `visualizations/mage_ui_mapping_quality_dag.jpg`. Дополнительно сохранена SVG-копия `visualizations/mapping_quality_pipeline.svg`.
14. Описание визуализации и отличий DAG: `docs/visualization.md`.
