
# 🚀 CI/CD Demo App (Python)

![CI](https://github.com/ThisIsMikeyS/cicd-demo-app/actions/workflows/python-app.yml/badge.svg)
![Coverage](https://img.shields.io/badge/coverage-100%25-brightgreen.svg)
![Lint](https://img.shields.io/badge/lint-passing-brightgreen.svg)
![Last Commit](https://img.shields.io/github/last-commit/ThisIsMikeyS/cicd-demo-app)
[![codecov](https://codecov.io/gh/ThisIsMikeyS/cicd-demo-app/branch/main/graph/badge.svg)](https://codecov.io/gh/ThisIsMikeyS/cicd-demo-app)


A minimal Python project to demonstrate continuous integration (CI) and code quality enforcement using GitHub Actions, `unittest`, `coverage.py`, and `flake8`.

---

## ✨ Features

- ✅ Basic Python calculator module (`add`, `subtract`, `multiply`, `divide`)
- 🧪 Unit-tested with `unittest`
- 📊 Coverage reporting via `coverage.py`
- 🧼 Linting enforced using `flake8` for code quality
- 🔁 CI pipeline with GitHub Actions
- 🛠 Compatible with Visual Studio 2022 on Windows 11

---

## 📁 Project Structure

```
CICDDemoApp/
├── src/
│   └── calculator.py            # Application logic
├── tests/
│   └── test_calculator.py       # Unit tests
├── .github/
│   └── workflows/
│       └── python-app.yml       # CI/CD pipeline config
├── .coveragerc                  # Coverage config
├── .flake8                      # Flake8 linting config
├── requirements.txt             # Project dependencies
├── README.md                    # Project documentation
├── LICENSE                      # MIT License
```

---

## 🧪 Running the Tests Locally

```bash
# Run unit tests
python -m unittest discover -s tests

# Run tests with coverage
coverage run -m unittest discover -s tests
coverage report
```

---

## 🧼 Lint Check (flake8)

```bash
flake8 src tests
```

---

## ⚙️ CI/CD Pipeline (GitHub Actions)

This repo includes a GitHub Actions workflow that:

- Runs on `push` and `pull_request` to `main`
- Installs Python 3.10
- Installs dependencies from `requirements.txt`
- Runs `flake8` for code linting
- Runs `unittest` with coverage tracking
- Fails the build if linting or tests fail

Workflow location:

```
.github/workflows/python-app.yml
```

---

## 🚀 Getting Started (Development)

### Prerequisites

- Python 3.10+
- GitHub account
- (Optional) Visual Studio 2022 with Python development tools

### Clone and Run

```bash
git clone https://github.com/ThisIsMikeyS/cicd-demo-app.git
cd cicd-demo-app
python src/calculator.py
```

---

## 🧑‍💻 Author

**Michael Saunders**  
Freelance Software & Systems Developer | Technical Writer  
[LinkedIn](https://www.linkedin.com/in/michael-saunders-805785128/) · [GitHub](https://github.com/ThisIsMikeyS)

---

## 📚 License

This project is licensed under the MIT License – see the `LICENSE` file for details.

## Запуск проекта (лабораторная работа CI/CD)

### Unit-тесты
```bash
python3 -m unittest discover -s tests -v

### Проверка кода (Lint)
flake8 src tests

###Сборка и запуск через Docker
docker build -t student-app:local .
docker run -d --name student-app -p 127.0.0.1:18080:8080 student-app:local

###Локальный деплой через Ansible
ansible-playbook ansible/deploy.yml --extra-vars "image=student-app:local port=18080"

###Проверка сервиса

После запуска сервис доступен по адресу:

    GET http://127.0.0.1:18080/health — проверка состояния ({"status":"ok"})

    GET http://127.0.0.1:18080/add?a=2&b=3 — сложение двух чисел (возвращает {"result": 5})

Остановить и удалить учебный контейнер:

docker rm -f student-app

## Проект: версионирование и продвижение артефактов (Вариант 9)

### Запуск локального Docker Registry
```bash
docker run -d -p 5000:5000 --restart=always --name registry registry:2

### Jenkins Job: lab9-artifact-promotion

Параметры: REPO_URL, GIT_BRANCH, APP_VERSION, ACTION, TARGET_VERSION.

### Действия (ACTION)
build_and_push — сборка образа и публикация в Registry.
deploy_staging — развёртывание версии в staging (порт 18081).
promote_to_prod — продвижение той же версии в prod (порт 18080), без пересборки.
redeploy_version — повторное развёртывание выбранной версии из Registry (откат).

### Проверка
curl http://127.0.0.1:18080/version
curl http://127.0.0.1:5000/v2/student-app/tags/list
