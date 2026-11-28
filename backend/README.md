## 터미널 명령어
``` bash
PROMPT='%1~ %# '
```
경로의 제일 안쪽 폴더만 이름에 뜨도록 하는 명령어

## 코드 작성 중 사용할 명령어
```bash
poetry run ruff check . --fix
```
ruff 전체 자동 fix

## alembic 명령어
``` bash
docker compose exec backend alembic revision --autogenerate -m "message"
```
새 마이그레이션 파일 생성

``` bash
docker compose exec backend alembic upgrade head
docker compose exec backend alembic current
```
DB 에 적용하고 현재 (head) 파일 확인


## 코드 작성 후 실행 명령어
``` bash
docker compose up -d --build mysql redis backend
docker compose ps -a
```


------------------------------------------------- (in 컨테이너 명령어)
## alembic 명령어
``` bash
alembic revision --autogenerate -m "message"
```
새 마이그레이션 파일 생성

``` bash
alembic upgrade head
alembic current
```
DB 에 적용하고 현재 (head) 파일 확인