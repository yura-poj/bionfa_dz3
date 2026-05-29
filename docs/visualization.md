# Визуализация пайплайна

В Mage зависимости между блоками задаются в `mage_project/pipelines/mapping_quality/metadata.yaml` через поля `upstream_blocks` и `downstream_blocks`. Этот файл является машинным описанием DAG пайплайна.

Для получения графического файла используется скрипт:

```bash
python scripts/render_pipeline_graph.py
```

Он читает metadata Mage-пайплайна и генерирует SVG:

```text
visualizations/mapping_quality_pipeline.svg
```

## Отличия DAG от блок-схемы алгоритма

Блок-схема в задании описывает логический алгоритм с условием `% mapped > 90%`: после проверки есть две ветки, `OK` и `not OK`.

DAG Mage описывает порядок выполнения блоков и зависимости между ними. Поэтому условие не рисуется как отдельный ромб, а находится внутри блока `sort_and_call_variants`: если статус `not OK`, блок завершает работу без сортировки и variant calling. Визуализация Mage показывает техническую структуру пайплайна, а не все внутренние `if/else` переходы каждого блока.

Итоговый DAG:

```text
load_mapping_inputs -> run_fastqc -> align_reads -> parse_mapping_quality -> sort_and_call_variants -> write_final_report
```
