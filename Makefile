DB=postgres-17.5

start:
	uvicorn core.asgi:application --host 0.0.0.0 --port 8000 --reload

stop-jupyter:
	source /W/venv/jupyter/venv/bin/activate ; jupyter notebook stop

start-db:
	docker start ${DB}

stop-db:
	docker stop ${DB}

build:
	docker build -t datapool-api:$(cat cicd/version.txt) .

git_push:
	git switch master ; git merge stage --ff-only ; git switch stage ;git push origin master:master stage:stage

create_local_db:
	docker exec postgres-17.5 bash -c 'createuser -U zamoosh gtt ; \
	createdb -U zamoosh gtt ; \
	psql -U zamoosh -d gtt -c "ALTER DATABASE gtt OWNER TO gtt; ALTER USER gtt WITH LOGIN ; ALTER USER gtt WITH CREATEDB" \
	'
