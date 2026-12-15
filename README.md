# DevOps Mini App

Egyszerű Python (Flask) alapú alkalmazás konténerizált csomagolással (`Dockerfile`), automatizált unit tesztekkel (`pytest`) és GitHub Actions CI/CD pipeline-nal.

## Technológiai stack
- **Nyelv és futtatókörnyezet:** Python (helyi környezetben Python 3.15.3, CI runneren Python 3.12)
- **Webkeretrendszer és szerver:** Flask, Gunicorn
- **Tesztelés:** pytest
- **Konténerizáció:** Docker (`Dockerfile`)
- **CI/CD:** GitHub Actions (`.github/workflows/ci-cd.yml`, `ubuntu-latest` runner)

## Projektstruktúra
- `app.py` – Flask alkalmazás (`/`, `/health`, `/items` végpontokkal)
- `tests/test_app.py` – `pytest` egységtesztek
- `requirements.txt` – Python függőségek
- `Dockerfile` – konténerépítési leírás
- `.github/workflows/ci-cd.yml` – automatizált build, teszt és sandbox deploy pipeline

## Helyi futtatás és tesztelés
```powershell
python -m pip install -r requirements.txt
python -m pytest -v