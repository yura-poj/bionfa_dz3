# Визуализация пайплайна

Основная визуализация для сдачи получена автоматическим инструментом самого Mage: в web-интерфейсе Mage открыт пайплайн `mapping_quality`, где фреймворк строит DAG по metadata пайплайна.

Файл:

```text
visualizations/mage_ui_mapping_quality_dag.jpg
```

Команда для запуска Mage UI:

```bash
docker run -it -p 6789:6789 \
  -v "$(pwd)":/home/src \
  mageai/mageai \
  /app/run_app.sh mage start /home/src/mage_project
```

После этого в браузере открыт `http://localhost:6789`, выполнен локальный вход `admin@admin.com` / `admin`, выбран пайплайн `mapping_quality`, и сохранен скриншот DAG из интерфейса Mage.

Дополнительно в репозитории есть SVG-копия того же DAG:

```text
visualizations/mapping_quality_pipeline.svg
```

Она создается скриптом `scripts/render_pipeline_graph.py`, который читает `mage_project/pipelines/mapping_quality/metadata.yaml`. Это дополнительный артефакт, а не замена Mage UI-визуализации.

## Отличия DAG от блок-схемы алгоритма

Блок-схема в задании описывает логический алгоритм с условием `% mapped > 90%`: после проверки есть две ветки, `OK` и `not OK`.

DAG Mage описывает порядок выполнения блоков и зависимости между ними. Поэтому условие не рисуется как отдельный ромб, а находится внутри блока `sort_and_call_variants`: если статус `not OK`, блок завершает работу без сортировки и variant calling. Визуализация Mage показывает техническую структуру пайплайна, а не все внутренние `if/else` переходы каждого блока.

Итоговый DAG:

```text
load_mapping_inputs -> run_fastqc -> align_reads -> parse_mapping_quality -> sort_and_call_variants -> write_final_report
```
