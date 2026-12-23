# Данные и происхождение

Даты здесь — календарные подписи архивов. Приведение отдельных вахт к UTC потребовало бы сведений о принятой на борту системе времени. Совпадение имени судна служит для поиска и не доказывает идентичность рейса.

| Файл | Содержание |
|---|---|
| whoi.csv | 12 546 записей WHOI, включая дни с пропусками |
| icoads.csv | 8256 строк US Maury с широтой, сопоставленных по имени и диапазону дат |
| voyages.txt | 16 названий серий исходного поиска, включая заведомо слабые совпадения для контроля |
| chronology.csv | 38 заголовков Roscoe. Код заново считает календарь из последовательности, берёт только рукописные поля, комментарии и ссылки |
| aowl_20250916.csv | 39 строк CoML из рейса AV12570 |
| oscar_dates.csv | Вручную проверенные дни недели Oscar и сравнения с AOWL |
| logbooks-1864.csv | Записи разных судов о шторме и ссылки на страницы |
| SHA256SUMS | Контрольные суммы локальных исходных выборок |

## Формат для команды audit

Одна строка на наблюдение, UTF-8, разделитель запятая. Пустое значение обозначает пропуск. Названия столбцов чувствительны к регистру.

| Поле | Значение |
|---|---|
| voyage | Общий ключ рейса в двух таблицах. Разные рейсы одного корабля должны иметь разные ключи |
| date | Подпись дня YYYY-MM-DD |
| id | Текстовый ID записи, сохраняйте начальные нули |
| lat, lon | Десятичные градусы, север и восток положительны, долгота от −180 до +180 |
| wind | Откуда дует ветер, градусы от 0 до 360, север 0 или 360. Штиль оставить пустым |
| captain, port | Необязательны. Для поиска перерывов нужен одинаковый непустой captain по обе стороны. port хранит подпись исходного участка |
| attached_date | Необязательная дополнительная дата C99 в данной коллекции |

Шесть обязательных заголовков — voyage, date, id, lat, lon, wind. Строки с повтором пары рейс и день в одном источнике исключаются целиком. Не смешивайте часовые отчёты с суточными без предварительного выбора вахты. Координаты записываются без интерполяции со стороны этого проекта.

## Откуда взяты наблюдения

- Wimberly, Ummenhofer, Giacoppo и Walker. [Global wind data from nineteenth century New England whaling ship voyages](https://doi.org/10.26027/DATAWJBAVU), MBLWHOI Library Dataverse. [Tier 1](https://dataverse.whoi.edu/api/access/datafile/19276), [статья](https://www.nature.com/articles/s41597-026-07437-3). Использованы поля координат, даты и направления ветра. Условия соответствующего выпуска указаны в карточке Dataverse.
- NCAR, NOAA и соавторы. [ICOADS R3.0.0T](https://doi.org/10.5065/D6ZS2TR3), [архив за 1800–1849](https://data.gdex.ucar.edu/d548000/imma1_r3.0.0t/IMMA1_R3.0.0T_1800-1849.tar). Срез DCK 701, извлечены основные поля IMMA и часть приложения C99, долгота приведена к знаковой шкале. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- [American Offshore Whaling Logbook Data](https://whalinghistory.org/participate/download/), New Bedford Whaling Museum, Mystic Seaport Museum и Nantucket Historical Association. [ZIP](https://whalinghistory.org/aowl/AmericanOffshoreWhalingLogbookData.zip), выпуск 16 сентября 2025. Выборка нормализована и сокращена до периода вокруг шторма. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Оригиналы [Roscoe](https://archive.org/details/roscoebarkofnewb00rosc_2) и [Oscar](https://archive.org/details/logbookofoscarba1836osca). Ручные чтения можно перепроверить на страницах по ссылкам в таблицах и заметках. Сами сканы не включены.

## Повторное извлечение

Отдельно от обычной сборки, если нужны полные файлы. Команды запускаются из корня проекта. Для новой выборки используйте отдельный каталог и свой список названий.

```sh
mkdir -p .raw build/extract
cp data/voyages.txt build/extract/
curl -fL 'https://dataverse.whoi.edu/api/access/datafile/19276' -o .raw/wind.tsv
curl -fL 'https://data.gdex.ucar.edu/d548000/imma1_r3.0.0t/IMMA1_R3.0.0T_1800-1849.tar' -o .raw/early.tar
python3 scripts/prepare.py .raw/wind.tsv .raw/early.tar --out build/extract
cmp data/whoi.csv build/extract/whoi.csv
cmp data/icoads.csv build/extract/icoads.csv
```

SHA-256 полных файлов в этой версии исследования

```text
3f854c539086e8155ff24ae1c947c15e7a2e9283811a877f026563282c9ccc9a  wind.tsv
4cc8822373ac1f27cbf12df1047a8e4071d3fb91fadfe4a9ae91ea3621790f35  early.tar
```

Разбор C99 зависит от коллекции. Код для DCK 701 нельзя переносить без проверки на другую коллекцию. Происхождение остальной части исследования документировано в [архивном отчёте](../docs/logbook-dates.md).
