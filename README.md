# Домашнее задание 5. Обеспечение воспроизводимости эксперимента

## Цель проекта

Построить воспроизводимый ML-пайплайн с использованием Git, DVC и MLflow, обеспечивающий контроль версий данных, автоматический запуск этапов подготовки данных и обучения модели, а также логирование параметров, метрик и артефактов эксперимента.

## Структура проекта

```text
hw5_mlops_Danilova_Daria/
├── data/
│   ├── raw/
│   │   ├── data.csv          # исходный датасет (под управлением DVC)
│   │   ├── data.csv.dvc      # метафайл DVC
│   │   └── .gitignore        # исключает data.csv из Git
│   │
│   ├── processed/            # train/test после подготовки данных
|   └── .gitignore            # исключает processed/ из Git
│
├── src/
│   ├── prepare.py            # подготовка данных
│   └── train.py              # обучение модели + MLflow logging
│
├── .dvc/                     # служебные файлы DVC
├── .dvcignore                # исключения для DVC
├── .gitignore                # исключения для Git
├── dvc.yaml                  # описание стадий pipeline
├── dvc.lock                  # зафиксированные версии пайплайна
├── params.yaml               # параметры эксперимента
├── requirements.txt          # зависимости проекта
└── README.md                 # документация
```

---

## Установка

### 1. Клонирование репозитория

```bash
git clone https://github.com/Dasha7685/hw5_mlops_Danilova_Daria
cd hw5_mlops_Danilova_Daria
```

### 2. Создание виртуального окружения

#### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

#### Linux / MacOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Установка зависимостей

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

## Инициализация DVC

```bash
git init
dvc init
```

---

## Добавление датасета

```bash
dvc add data/raw/data.csv
git add data/raw/data.csv.dvc data/raw/.gitignore
git commit -m "Add dataset via DVC"
```

CSV-файл не хранится в Git напрямую — только через DVC.

---

## Описание DVC пайплайна

Проект содержит две стадии:

### 1. prepare

Подготовка данных:

* чтение CSV
* удаление пропусков
* train/test split
* сохранение train.csv и test.csv

### 2. train

Обучение модели:

* загрузка train/test
* обучение Logistic Regression
* вычисление accuracy
* сохранение модели `model.pkl`
* логирование эксперимента в MLflow

---

## Создание стадий DVC

### prepare

```bash
dvc stage add -n prepare -d src/prepare.py -d data/raw/data.csv -p prepare.test_size,prepare.random_state -o data/processed python src/prepare.py
```

### train

```bash
dvc stage add -n train -d src/train.py -d data/processed -p train.model,train.max_iter,train.random_state -o model.pkl python src/train.py
```

---

## Запуск пайплайна

```bash
dvc repro
```

Команда `dvc repro` автоматически проверяет изменения в данных, коде и параметрах и запускает только необходимые стадии.

---

## MLflow Tracking

### Запуск сервера

```bash
mlflow ui --backend-store-uri sqlite:///mlflow.db
```

После запуска интерфейс доступен по адресу:

```text
http://127.0.0.1:5000
```

---

## Проверка воспроизводимости

```bash
git clone https://github.com/Dasha7685/hw5_mlops_Danilova_Daria
cd hw5_mlops_Danilova_Daria
pip install -r requirements.txt
dvc pull
dvc repro
```

При фиксированных seed и версиях библиотек модель будет выдавать одинаковый результат.

---
